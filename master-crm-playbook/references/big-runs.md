# Big runs: 50 to 250 customers

The rep says "run 50" or "run the whole list" once. Work until the number is reached, the list is empty, or a safety stop trips. No "." between customers, no "should I continue".

## What counts

One customer counts when at least one channel was sent. Skips and holds do not count, so keep pulling people until the number is met. The most in one run is 250.

## Start

1. Check the tab is signed in and the store name matches my-setup.
2. Do the "." checks. New leads go to the front of the line.
3. Collect the list with the CRM file's collector.
4. Make the ledger. It keeps the run honest if the chat is cut off. Use the full path to this skill's script, and keep `run.json` in the working folder, named for the day and CRM. Never put it in the skill.

```bash
python3 scripts/run_ledger.py init run.json --goal 100 --crm mycrm
python3 scripts/run_ledger.py add run.json 671 670 660
```

5. Send the rep one line and begin: "Running 100 from Needs Contact: text and email first, then calls. Say stop any time."

On the first big run ever for this rep, show the first 3 messages before sending. After a yes, go. Later runs start right away.

## Pass 1: texts and emails

Work in blocks of 5:

1. **Read 5 records in one batch.** Reading is safe to batch.
2. **Decide each one** with the stop list. Record the skips and holds.
3. **Check for doubles:** `check run.json 671 --phone "..." --email "..."`. DUPLICATE means skip. The ledger stores a scrambled code, not the number.
4. **Write each message from that person's record.** Vary openers and sentence shape. If two people in the last 10 would get the same text apart from the name, rewrite it.
5. **Send one customer per batch.** Before each send click, run the guard from the CRM file. A guard that fails stops the batch before anything goes out.
6. **Mark before and after the click:**

```bash
python3 scripts/run_ledger.py mark run.json 671 text sending
python3 scripts/run_ledger.py mark run.json 671 text sent
```

The ledger refuses a second send on the same channel.

After every 10 customers:
- `health run.json`. If it says STOP, stop.
- Do the "." checks.
- Send the rep one line: "🟢 30 of 100. Held 4, skipped 6. Replies waiting: 1, name."

Do not post a full report for each customer in a big run. Use the final table.

## Pass 2: calls

Calls need the rep on the phone, so they are paced, never automatic in bulk.

1. Send: "Messages done. 42 calls in line. Pick up when your phone rings."
2. For each: brief line, one click, wait until the call ends, log it, mark it, go to the next.
3. Two calls in a row with no call entry means the rep is not picking up. Pause calls and say so.
4. Stop at the end of the rep's hours in my-setup. The rest stay in line for tomorrow.

Each call takes at least the 2-minute wait. That is 1 hour 40 minutes for 50 and over 8 hours for 250. Tell the rep the number before starting, and suggest who to call first: replies, missed appointments, new today, then the rest.

If the rep says "with calls as you go", call each person right after their email instead.

## Sending hours

Text and call only inside the rep's hours in my-setup, and never before 8 AM or after 9 PM where the customer is. An out-of-state area code may mean another time zone.

## Safety stops

`health` says STOP when:
- 3 customers in a row failed on every channel tried
- 10% or more of at least 20 emails bounced
- 3 customers opted out during this run

Also stop when the CRM shows a sending limit, a texting registration warning, or a login page. Report what happened. Do not look for a way around a limit.

## Pick up after a break

1. `status run.json`, then `next run.json --n 5`.
2. Anything marked "sending" was cut off mid-click. Open that timeline to see whether it went out, then mark it sent or failed. Never resend without looking.
3. No ledger? The CRM timeline is the truth. Skip anyone who already got a message from the rep today.

## Finish

`report run.json` prints the table. Add below it: replies waiting, bounced emails, wrong numbers, holds with the reason, and calls left.
