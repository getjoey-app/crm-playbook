#!/usr/bin/env python3
"""Check the playbook before packaging. Usage: check_playbook.py FOLDER [--share]"""
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

REQUIRED = ["Navigation", "New lead check", "Inbox check", "Read a record", "Send a text",
            "Send an email", "Call", "Log the call", "Big runs", "Traps"]
STOP_RULES = ["STOP", "Do Not Contact", "Unsubscribed", "opt-in marked false", "Bad number", "Wrong number|wrong number"]
PRIVATE = {"phone number": r"\(?\b\d{3}\)?[ .-]\d{3}[ .-]\d{4}\b",
           "email address": r"[\w.+-]+@[\w-]+\.\w+",
           "street address": r"\b\d{3,6} [\w ]{0,20}\b(?:Ave|Avenue|St|Street|Blvd|Road|Rd|Way|Dr)\b",
           "store link": r"https?://[\w.-]+/\S*"}


def check(root, share=False):
    errors = []
    skill = root / "SKILL.md"
    if not skill.exists():
        return ["SKILL.md is missing"]
    main = skill.read_text(encoding="utf-8")
    desc = re.search(r"^description: (.+)$", main, re.M)
    if not desc or len(desc.group(1)) > 1024 or re.search("[<>]", desc.group(1)):
        errors.append("description is missing, over 1024 characters, or has angle brackets")
    for rule in STOP_RULES:
        if not re.search(rule, main):
            errors.append(f"stop list lost a rule: {rule}")

    docs = sorted(root.rglob("*.md"))
    for f in docs:
        name, text = str(f.relative_to(root)), f.read_text(encoding="utf-8")
        for path in re.findall(r"((?:references|scripts|assets)/[\w-]+\.\w+)", text):
            if not (root / path).exists():
                errors.append(f"{name}: points to missing {path}")
        if "\u2014" in text or "\u2013" in text:
            errors.append(f"{name}: has a long dash")
        if re.search(r"password\s*[:=]\s*\S+", text, re.I):
            errors.append(f"{name}: looks like it holds a password")
        if re.search(PRIVATE["email address"], text):
            errors.append(f"{name}: has an email address")
        if share:
            for label, pattern in PRIVATE.items():
                if re.search(pattern, text):
                    errors.append(f"{name}: has a {label}")
        if shutil.which("node"):
            for n, js in enumerate(re.findall(r"```js\n(.*?)```", text, re.S), 1):
                with tempfile.TemporaryDirectory() as d:
                    p = pathlib.Path(d) / "s.mjs"
                    p.write_text(js, encoding="utf-8")
                    if subprocess.run(["node", "--check", str(p)], capture_output=True).returncode:
                        errors.append(f"{name}: script {n} has a syntax error")

    for f in sorted((root / "references").glob("crm-*.md")):
        if f.name not in main:
            errors.append(f"SKILL.md never mentions {f.name}")
        heads = re.findall(r"^## (.+)$", f.read_text(encoding="utf-8"), re.M)
        errors += [f"{f.name}: missing section '{h}'" for h in REQUIRED if h not in heads]
    if share and "NOT SET UP" not in (root / "references/my-setup.md").read_text(encoding="utf-8"):
        errors.append("share copy still has a filled-in setup")
    return errors


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--share"]
    problems = check(pathlib.Path(args[0] if args else "."), "--share" in sys.argv)
    print("\n".join("FAIL " + p for p in problems) if problems else "PASS: playbook is complete")
    sys.exit(bool(problems))
