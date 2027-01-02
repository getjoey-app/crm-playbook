#!/usr/bin/env python3
"""Track a big run so no customer is messaged twice and a cut-off run can resume.

init FILE --goal N [--crm NAME]      start a run (1 to 250)
add FILE ID...                       add customers in order (--front for new leads)
next FILE [--n 5]                    who is next
check FILE ID --phone P --email E    DUPLICATE if someone in this run has the same contact
mark FILE ID text|email|call sending|sent|blocked|failed|bounced
skip FILE ID REASON                  skip or hold
optout FILE ID                       customer said STOP during the run
health | status | calls | report FILE
"""
import argparse
import hashlib
import json
import os
import re
import sys

CHANNELS = ("text", "email", "call")
STATES = ("sending", "sent", "blocked", "failed", "bounced")


def code(value):
    return hashlib.sha256(value.encode()).hexdigest()[:16]


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save(path, run):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(run, f, indent=1)
    os.replace(tmp, path)


def person(run, pid):
    if pid not in run["people"]:
        sys.exit(f"ERROR: {pid} is not in this run")
    return run["people"][pid]


def worked(p):
    return any(p.get(c) in ("sent", "bounced") for c in CHANNELS)


def pending(run):
    return [i for i in run["order"] if not run["people"][i].get("skip")
            and not any(run["people"][i].get(c) for c in CHANNELS)]


def cut_off(run):
    return [f"{i} {c}" for i in run["order"] for c in CHANNELS if run["people"][i].get(c) == "sending"]


def health(run):
    done = [run["people"][i] for i in run["done_order"]]
    last = done[-3:]
    tried = [[p[c] for c in CHANNELS if p.get(c) in ("sent", "failed", "bounced")] for p in last]
    if len(last) == 3 and all(t and all(s != "sent" for s in t) for t in tried):
        return "STOP: the last 3 customers failed on every channel"
    emails = [p["email"] for p in done if p.get("email") in ("sent", "bounced")]
    if len(emails) >= 20 and emails.count("bounced") / len(emails) >= 0.10:
        return f"STOP: {emails.count('bounced')} of {len(emails)} emails bounced"
    if run["optouts"] >= 3:
        return f"STOP: {run['optouts']} customers opted out in this run"
    return "OK"


def status(run):
    n = sum(worked(p) for p in run["people"].values())
    skipped = sum(bool(p.get("skip")) for p in run["people"].values())
    left = len(pending(run))
    out = f"{n} of {run['goal']} worked, {skipped} skipped or held, {left} left in line"
    if n >= run["goal"]:
        out += ". GOAL REACHED"
    elif not left:
        out += ". LIST EMPTY"
    if cut_off(run):
        out += ". CHECK TIMELINE: " + ", ".join(cut_off(run))
    return out


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["init", "add", "next", "check", "mark", "skip", "optout", "health",
                                    "status", "calls", "report"])
    ap.add_argument("file")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--goal", type=int, default=50)
    ap.add_argument("--crm", default="")
    ap.add_argument("--n", type=int, default=5)
    ap.add_argument("--phone", default="")
    ap.add_argument("--email", default="")
    ap.add_argument("--front", action="store_true")
    a = ap.parse_args(argv)

    if a.cmd == "init":
        if not 1 <= a.goal <= 250:
            sys.exit("ERROR: goal must be 1 to 250")
        if os.path.exists(a.file):
            sys.exit("ERROR: that run already exists. Use status to resume it.")
        save(a.file, {"goal": a.goal, "crm": a.crm, "order": [], "people": {}, "done_order": [],
                      "codes": {}, "optouts": 0})
        print(f"Run started, goal {a.goal}")
        return

    run = load(a.file)
    if a.cmd == "add":
        new = [i for i in dict.fromkeys(a.args) if i not in run["people"]]
        for i in new:
            run["people"][i] = {}
        run["order"] = new + run["order"] if a.front else run["order"] + new
        print(f"Added {len(new)}, already in run {len(a.args) - len(new)}")
    elif a.cmd == "next":
        n = sum(worked(p) for p in run["people"].values())
        ids = pending(run)[:max(0, min(a.n, run["goal"] - n))]
        print(" ".join(ids) if ids else status(run))
        return
    elif a.cmd == "check":
        pid = a.args[0]
        person(run, pid)
        keys = []
        digits = re.sub(r"\D", "", a.phone)[-10:]
        if len(digits) == 10:
            keys.append(code(digits))
        if a.email.strip():
            keys.append(code(a.email.strip().lower()))
        twin = next((run["codes"][k] for k in keys if run["codes"].get(k, pid) != pid), None)
        if twin:
            print(f"DUPLICATE of {twin}")
        else:
            for k in keys:
                run["codes"][k] = pid
            print("OK")
    elif a.cmd == "mark":
        pid, channel, state = a.args
        p = person(run, pid)
        if channel not in CHANNELS or state not in STATES:
            sys.exit("ERROR: use text, email or call, and " + ", ".join(STATES))
        if p.get("skip"):
            sys.exit(f"ERROR: {pid} is skipped: {p['skip']}")
        now = p.get(channel)
        if state == "sending" and now in ("sending", "sent", "bounced"):
            sys.exit(f"ERROR: {channel} for {pid} is already {now}. Look at the timeline. Do not send again.")
        if state == "sent" and now != "sending":
            sys.exit(f"ERROR: mark {channel} as sending before the click")
        p[channel] = state
        if pid in run["done_order"]:
            run["done_order"].remove(pid)
        run["done_order"].append(pid)
        print(f"{pid} {channel} {state}")
    elif a.cmd == "skip":
        person(run, a.args[0])["skip"] = " ".join(a.args[1:]) or "no reason given"
        print(f"{a.args[0]} skipped")
    elif a.cmd == "optout":
        p = person(run, a.args[0])
        if not p.get("optout"):
            p["optout"] = True
            p["skip"] = "opted out"
            run["optouts"] += 1
        print(f"{a.args[0]} opted out")
    elif a.cmd == "health":
        print(health(run))
        return
    elif a.cmd == "status":
        print(status(run))
        return
    elif a.cmd == "calls":
        ids = [i for i in run["order"] if worked(run["people"][i]) and not run["people"][i].get("call")
               and not run["people"][i].get("skip")]
        print(f"{len(ids)} calls in line, at least {len(ids) * 2} minutes: " + " ".join(ids))
        return
    elif a.cmd == "report":
        print("| | ID | Text | Email | Call | Note |\n|---|---|---|---|---|---|")
        for i in run["order"]:
            p = run["people"][i]
            got = [p.get(c) for c in CHANNELS]
            if not any(got) and not p.get("skip"):
                continue
            mark = ("⏭️" if p.get("skip") and not worked(p) else "🔴" if not worked(p)
                    else "🟡" if None in got or {"sending", "failed", "bounced"} & set(got) else "🟢")
            print(f"| {mark} | {i} | " + " | ".join(g or "" for g in got) + f" | {p.get('skip', '')} |")
        print("\n" + status(run))
        return
    save(a.file, run)


if __name__ == "__main__":
    main(sys.argv[1:])
