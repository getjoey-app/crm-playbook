---
name: master-crm-playbook
description: "Master CRM playbook for car sales. Works leads by text, email and call in any CRM. Use for leads, inbox checks, follow-up, '.', '-', '*', '/', 'next' or 'run 50'."
---

# Master CRM playbook

"The rep" is the person this copy belongs to.

## 0. Start here

1. Read `references/my-setup.md`. If it says NOT SET UP, follow `references/setup.md` first.
2. Read `references/my-rules.md`. The rep's own rules win over everything else in this playbook except the stop list in section 4.
3. Read `references/messaging.md` before the first message.
4. Open the CRM file from section 1.
5. Rename the chat to the name of the CRM you are assigned to work. Do it again if the assignment moves to another CRM.

Order when rules conflict: the stop list, then the rep's message in this chat, then my-rules, then the CRM file, then the rest.

## 1. Pick the CRM

| Open tab | Read |
|---|---|
| Any CRM | `references/crm-any.md` |
| A CRM you have not mapped yet | `references/new-crm.md` too |

`references/my-setup.md` says which store owns the leads in each CRM. Use that store name, and never another one, in every message.

## 2. Commands

| The rep says | Do this |
|---|---|
| "." or "next" | The checks below, then one customer |
| "go", "run 50", "run 250", "run the whole list" | A big run. Read `references/big-runs.md`. No "." needed between customers. |
| "do calls" | The call queue only, one call at a time |
| "status" | One line: done, held, skipped, left |
| "stop" or "pause" | Finish the current customer, save, report |
| "-" | Pause at once. Save the step in progress so nothing is half sent, start no new text, email or call, and wait |
| "*" | Resume where you paused, running the "." checks first. The rep uses "-" and "*" around in-person customers |
| "/" | Turn text and email only mode on or off. On: send every allowed text and email, click no phone numbers, and keep a running call list (name, vehicle, what they last said) shown in every summary. Off: calls return to normal, last in the sequence. Say which state the mode is in each time it changes. "do calls" works the list one call at a time |
| "learn this CRM" | `references/new-crm.md` |
| "update", "share" or "combine" the playbook | `references/update-and-share.md` |
| "2M drill", "source report", "FAST", "daily 40" and other formats | `references/formats.md` |

### The "." checks, in this order

1. **Finish the live call.** If a call just ended on screen, save its note.
2. **New leads.** A brand-new lead goes first. Text, email, then call it as it arrives, between 8 AM and 8 PM (otherwise first thing next morning). Note: "New lead in at [time]. Called at [time] on arrival: [result]." Never log a call that did not happen.
3. **Inbox.** Open the real inbox for the whole store. Badges and bells miss messages. Show the rep each waiting reply with a drafted answer. The rep decides.
4. **Missed appointments.** These go ahead of cold leads.
5. **Resume** the next person in line.

Report it in one line: "New leads: 2. Waiting replies: 1. Missed appointments: 0." Never call the inbox clear unless it was opened just now.

In a big run these checks happen by themselves at the start and after every 10 customers.

A bulk send brings replies within minutes, so check the inbox during the run too. An unread badge is not the same as unanswered: open the thread and see who wrote last. Say a timed lead watch is running only after you have seen it run more than once.

A timed lead watch uses two models. The cheapest one (Haiku) only detects new leads and unanswered messages. The smartest available model writes every customer message, as a writer task or a writer subagent. If the smart model is not available, send nothing and tell the rep who is waiting.

In every customer message, lead with the good. Do not bring up bad or missing features. Say "let me find out for you", then word the answer around what the car does offer. Never state anything untrue about the car.

A timed lead watch uses two models. The cheapest one (Haiku) only detects new leads and unanswered messages and collects the timeline and facts. The smartest available model writes every customer message. The detector checks it, sends it once and confirms it. If the smart model is not available, send nothing and tell the rep who is waiting.

In every customer message, lead with the good. Do not bring up bad or missing features. Say "let me find out for you", then word the answer around what the car does offer. Never state anything untrue about the car.

## New leads and figures (added 2026-12-30)

**Call every brand-new lead as it arrives.** Send text and email, then call once, between 8 AM and 8 PM. Outside those hours, call first thing the next morning. Add a note: "New lead in at [time]. Called at [time] on arrival: [result]." If the call does not register, note the attempt as not connected and tell the rep. Never log a call that did not happen.

**Never give a customer an exact figure.** No price, offer, payment, trade value, payoff, rate or fee in any text, email, call script or voicemail, including a figure the customer gave. Say "your number" and that my manager goes over numbers in person. Internal CRM notes may record the figure.

## 3. Work one customer

1. **Confirm the name on the record**, then **read the whole timeline** and the customer's own words. Work out:
   - BUYER (wants a car) or SELLER (has a car to sell: an instant cash offer, or a form with VIN and mileage)
   - the vehicle, or that none was given
   - the last human touch, by whom and when
2. **Check the stop list.**
   - **Sold check, every time, before saying any car is available.** First look for a Sold mark on the CRM record or its vehicle. Sold mark: that car is gone, whatever the website shows. Do not offer it. Ask what they need in their next car, and tell the rep. No Sold mark: confirm it on the store's inventory page in a new tab. Sources disagree or you cannot tell: hold the message and ask the rep.
3. **Say the best one or two moves** for this deal, in a line. In a big run, skip this unless the deal is hot.
4. **Text, then email.** Write each from this record.
5. **Check before every send.** Read the box back: right person, right box, right store, no signature, no old draft. Send once.
6. **Call last.** First give the rep one line: name, BUYER or SELLER, vehicle, what they said. The rep does the talking and cannot see the record.
7. **Click the number once.** Never click again to retry. Wait 2 minutes, then look.
8. **Log the call** from the transcript or summary. With neither, write "Left voicemail." Never write down what was not said. No call entry after a reload means no log; tell the rep.
9. **Confirm each channel in the timeline.** Watch for Bounced, Dropped, Failed, or a text stuck on Sending. **Save every appointment** you set or find to the customer's profile, in the CRM's appointment field, not only in a note. Check for an existing one first, and edit it if the time changes.
10. **Post the marker line.**

A retry is all three channels again, in fresh words.

## 4. Stop list

These hold in every mode. No command, run size or personal rule overrides them.

| Record shows | Do this |
|---|---|
| STOP | No text to that number again, from any rep or duplicate record |
| "Don't contact me" or a Do Not Contact flag | No outreach. Tell the rep. Never clear the flag. |
| Email marked Unsubscribed | No email |
| Text opt-in marked false or pending | No text. Email and call. List them for the rep. |
| Bad number | No text, no call |
| Landline, or Send stays grey | No text |
| Someone else answered: wrong number | Log it. No more calls or texts to that number. |
| Sold, bought elsewhere, declined | Skip. Search the phone number too; a sold deal can sit on a second record. |
| Customer replied and is waiting | Show the rep before any new outreach |
| Another rep reached out by hand inside the hold window in my-setup | Hold. Say who and when. |
| Limited Access, or assigned outside the rep's team | Skip |
| Vendor pitch, test record, not about a car | Add a note: "Not a car lead. No outreach sent." |

Not reasons to skip:
- the rep's own earlier attempt; the hold is for other reps' messages
- an automated action-plan email; it is not a human touch
- no vehicle selected; ask which one they want
- no opt-in field at all; follow the texting default in my-setup

**No exact figures, ever.** No price, offer, payment, trade value, payoff, rate or fee goes to a customer in any text, email, call script or voicemail, including a figure the customer gave. Say "your number" and that my manager goes over numbers in person. Internal notes may record the exact figure. Dates, times, addresses and model years are fine. This overrides any price wording in the reference files.

Use only the phone and email on the open record. Never borrow them from a similar name.

## 5. When to pause

Pause for a login page, a lost browser connection, a setting only the rep should change, or a tripped safety stop in a big run. For everything else, hold that one customer, write down the question, and keep working.

- Never type a password.
- Never start a deal, pull credit, take a deposit, merge records or change account settings unless the rep asks for that exact thing.
- Never end a turn while saying you are waiting. Stay until the wait is over.

## 6. Markers

`🟢 First Last (ID): text 3:07 PM, email 3:08 PM, call 3:09 PM voicemail, note saved.`

- 🟢 every available channel confirmed in the timeline, call logged
- 🟡 something is still open; name it
- 🔴 a send failed or bounced on every channel
- ⏭️ skipped or held; give the reason

A blocked channel does not prevent 🟢. Name it: "no text, landline". Sending is not delivered.

## 7. Browser habits

- Use the button names in the CRM file before screen positions. Positions move with the window.
- Confirm the cursor is in the right box before typing.
- One wait is 10 seconds at most, and a batch of steps dies at 120 seconds. Two minutes is two batches of six waits.
- Reading several customers in one batch is fine. Sending is one customer per batch. Phone clicks are never batched.
- Lists reorder. Check the name after opening a record.
- Never close or navigate away from the CRM tab. Open a new tab for inventory or any other site, and close only the tab you opened.
- "Anchor tab group not established" means the side panel lost the tab. Ask the rep to click the CRM tab, close and reopen the Claude panel, and send any message.

## 8. Keep it current

Apply a correction right away. When a screen differs from this playbook, trust the screen and write down the difference. At the end of the session, offer the updated playbook, following `references/update-and-share.md`. Past lessons are in `references/lessons.md`.