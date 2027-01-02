# Any CRM

What past sessions taught, said for any CRM. Menus and buttons differ, so map yours with `references/new-crm.md` and check each line on the first record.

**Ask first.** Some CRM makers do not allow other programs or AI agents in their product. Read your CRM's user agreement, and ask your store, before the agent opens it. If the agreement says no, use the playbook for drafts only: you copy, you send.

The words in CAPITALS inside the scripts are yours to fill from your map. A script with a CAPITALS word left in it will not work.

- Some CRM maps come from past sessions and may be out of date. Check button positions on the first record.
- Test each button once before you rely on it.
- Date your map and say what was tested. Keep the store's address and list numbers in my-setup.
- Write down which parts of the CRM you have not mapped yet, such as inventory, deals, marketing, accounting, admin and settings.

## Navigation

- The daily work list and the sales pipeline are often separate pages. Write both addresses into your own map.
- Some CRMs give page-text tools almost nothing back. Check first; if the text is empty, use screenshots.
- Some work lists reorder after each record closes. Check the name each time.
- Some profiles have an arrow that goes to the next person. Find it and write it down.
- Keep your dashboard links in my-setup. Where a CRM offers two dashboards, use the newer one, set to month to date.
- Set task lists to the largest page, such as 200. Some CRMs sign you out after about 5 idle minutes.
- Close every chat, mail window and popup before the next person.
- Page paths follow the store's own CRM address. Write each one into your map.
- New-lead list (the one for untouched leads): its address has a list number, kept in my-setup
- One person: the address holds the record ID
- Inbox
- Tasks: today, overdue, future
- Calendar and deals
- Reports: agent activity, lead sources, calls and call logs, texts, batch emails, marketing, deals, appointments, leaderboard, goals
- Admin
- Admin pages can change the whole team's account: lead flow, groups, action plans, automations, templates, phone numbers. Read only.
- Write down the saved lists: new leads that need contact, revived leads, appointment set, current clients, nurture, past clients. Missed appointments: check the appointment-set list and the calendar.
- In some CRMs arrow keys sent by a script do not change records. Open each one by its ID.
- Where IDs go up over time, the highest ID is the newest. A lead can leave a list once it gets outreach, so collect the IDs first.
- If a report's address does not work, open the report by name from the CRM's report list.
- Work list: the report of all customers
- Unread replies for the whole store: the incoming messages report
- Inbox with filters
- All activity by all reps: the activity list report
- Home tiles
- List the reports by group in your map:
- Leads: all customers, lead pipeline, follow-ups, new prospects, not contacted, unconverted, lost, deleted, historical search
- Credit: applications and reports
- Email and texts: inbox, outbox, texts from unknown numbers, spam
- Contact management: all activities, birthdays, chat, email and text statistics
- Appointments: calendar and report
- Visits and deposits: check-in, visit report, deposits
- Sales: return on spend, activity, conversion, leader board, score card, sold customers
- Compliance: adverse action letters, compliance and identity reports
- Wish list: vehicles customers are waiting for
- Write down the side menu too.
- Where home tiles show the rep's number large and the store's as a total, open the total.
- Set the largest page size (100 where offered; a list may start at 50), newest first. Run the report again before trusting it.
- Some filters need their Run button; Return does nothing.
- Use the top search box to search a phone number and find duplicates.
- See what each row of the customer list holds (name, email, phones, rep, source, status, credit application, created date, vehicle, price, mileage, VIN, stock number), so you open fewer records.

## New lead check

- Look at the top of the work list. A row with no phone icon often has no number: email only.
- Where the CRM has these lists, work them in this order: unresponded, unread texts, new leads, overdue tasks, then active leads past the touch time in my-setup.
- With the list sorted newest first, read the top rows. New means created minutes or hours ago with no contact yet, or only automated messages. The first timeline entry shows the type:
- A cash-offer request from a value site, with an offer amount: SELLER
- A form with VIN and mileage: SELLER
- "What vehicle are you looking for", or a financing form: BUYER
- Home or property questions: not a car lead
- Take the rows with status New and today's date, any rep. Skip test and internal rows.
```js
const today = new Date().toLocaleDateString('en-US', {month:'2-digit', day:'2-digit', year:'numeric'});
const rows = [...document.querySelectorAll('tr,[role="row"]')].map(r => r.innerText.replace(/\s+/g,' ').trim()).filter(t => t.length > 20);
rows.filter(t => t.includes(today)).slice(0,10).map(t => t.slice(0,90)).join('\n')
```

## Inbox check

- If your map has no inbox yet, say so in it, and read each timeline for customer replies.
- Texts: open the message list and filter to Unread. Some contact lists ignore a scripted click; click them normally. Then mark each one read.
- Email: open the mail list and filter to unread.
- Where chats split into your own leads and all chats, use your own leads, never all.
- A personal inbox can hold only the rep's own number while a company inbox holds everyone's, so open both. A count is not proof of a reply; see whether the customer wrote last.
- A bell can count only the rep's own leads. One showed 0 while the store had 21 unread texts.
- Open the store's incoming messages, not only your own, filtered to unread.
- Open each customer to see whether someone already answered.
- Do not mark a message read until it is handled.
- Calls from customers: filter the activity list to received calls.
- Missed appointments: filter the customer list to the missed-appointment status.

## Read a record

- Scroll back to where the deal was created. Skip dead deals, bought elsewhere and asked to be removed.
- Read the timeline from the top, with the lead notes and contact notes. Work the record only if the rep is listed as one of its salespeople. A limited-access warning means skip. A sold tag means that car is gone. An opted-out mark (some CRMs draw scissors) means no texts. A call shown as 59 minutes long can be a missed call, so check. The customer is sold only when the log says the stage changed to Sold.
- Once your map has the selectors, one script reads a record in one short answer:
```js
const t = (document.querySelector('main') || document.body).innerText.replace(/[ \t]+/g, ' ');
const tel = document.querySelector('PHONE_LINK_SELECTOR');
const bad = !!tel && /line-through/.test(getComputedStyle(tel).textDecorationLine);
const flags = ['BOUNCED', 'UNSUBSCRIBED', 'Unsubscribed', 'STOP', 'landline', 'wrong number', 'Do Not'].filter(f => t.includes(f));
const line = (t.split('SUMMARY_HEADING')[1] || t).replace(/https?:\S+/g, '[url]').replace(/\n+/g, ' | ');
'title=' + document.title + ' phone=' + !!tel + ' badNumber=' + bad + ' flags=' + flags.join(',') + ' latest=' + line.slice(0, 420) + ' ... first=' + line.slice(-330)
```
- It shows the newest and oldest parts only. When the middle matters, or a flag shows, read the full page text.
- Entries marked as sent by an automated plan are not human. A coworker's entry without that mark is a human touch.
- A red, struck-through phone number usually means a bad number.
- Scroll the name into view, click it, wait 5 seconds and check the header. A first click can do nothing, and the old record can still show.
- A timeline can have pages. Read them all. A list can stay filtered after you send an email; switch back to All.
```js
const t = document.body.innerText;
const a = t.indexOf('TIMELINE_HEADING');
a < 0 ? 'not loaded' : t.slice(a, a + 900).replace(/\n+/g,' | ').replace(/https?:\/\/\S+/g,'[url]')
```
- Find the panel with phones, email, lead source, inquiry type, sales rep and the customer's first message.
- Look through the record's tabs: lead, credit application, pre-qualification, vehicle, deals, files, compliance, duplicates, accounting, logs.
- Use the activity filters (notes, appointments, phone, texts, email, tasks, chat) to narrow a long timeline.
- Learn the store's statuses, for example: new, contact attempt, contacted, appointment set, working deal, missed appointment, visit follow-up, sold, lost.
- A text opt-in field that reads false means no text. A red icon by a number can mean Do Not Contact.
- Small icons beside a number can change consent. Never click them.
- A plain "SOLD" note on a call by any rep means sold.
- An email missing on the record can show in this customer's own report row.
- The interested-vehicle panel shows stock, VIN and price. Close it with its own button; some do not close on Escape, and they cover the action buttons.
- Leave alone: check-in, start deal, start desk, take deposit, update status, credit report, pre-qualification, find or merge duplicates.
- Scripts may return 1,000 characters at most and cannot wait. Read in slices and use a separate wait step.
- A blocked answer from your browser tool can mean the text held a link. Strip links, or use the page text tool.
- Element references change after each page change. Find them again.
- List rows can stay hidden in the page behind a record. Trust the header name, not a text match.
- Vehicle check: run the sold check in SKILL.md section 3 before every message that says a car is available. A Sold mark on the record wins over a website listing. With no Sold mark, the store's website decides, not the CRM's inventory search. Not listed: ask the rep once. The rep's word that it is on the lot settles it.

### Buttons to map

- The tabs for note, email, text and log call
- The text box, found by its hint text
- Send text
- Email subject and body. The body is often a frame inside the page.
- Send email
- The phone number link that places a call
- The global search box, to avoid
- A clock beside Send often schedules instead. Buttons that write AI drafts write in another voice. Do not click any of these.

## Send a text

- Some CRMs hold texts while opt-in is pending and offer a resend button. Click it once, then go to email. Texts stay blocked until the customer says yes. Landline: no text.
- Some chat boxes have an internal note mode and a customer mode. Switch to the customer mode. Read the box's hint text: it must be the one for a message, not the one for a note.
```js
document.querySelector('TEXT_BOX_SELECTOR').focus()
```
- Send, then close any text outcome box:
```js
document.querySelector('SEND_TEXT_SELECTOR').click()
```
- Open and focus:
```js
document.querySelector('TEXT_TAB_SELECTOR').click();
await new Promise(r => setTimeout(r, 900));
const box = document.querySelector('TEXT_BOX_SELECTOR');
box.focus();
if (document.activeElement !== box) throw new Error('HALT text box not focused');
if (box.value) throw new Error('HALT old draft in box');
'ready'
```
- Type it with the computer tool, on one line.
- Guard, with the real name and message filled in:
```js
const NAME = 'First Last', MSG = 'the exact message';
const n = s => s.replace(/\s+/g, ' ').trim();
const who = document.querySelector('RECORD_NAME_SELECTOR').innerText.trim();
const box = document.querySelector('TEXT_BOX_SELECTOR');
const tel = document.querySelector('PHONE_LINK_SELECTOR');
if (who !== NAME) throw new Error('HALT wrong record');
if (!box || n(box.value) !== n(MSG)) throw new Error('HALT message does not match');
if (document.querySelector('SEARCH_BOX_SELECTOR').value) throw new Error('HALT typing went to search');
if (tel && /line-through/.test(getComputedStyle(tel).textDecorationLine)) throw new Error('HALT bad number');
if (document.querySelector('SEND_TEXT_SELECTOR').disabled) throw new Error('HALT texting not available');
'safe to send'
```
- Click Send once and see the new entry in the timeline.
- Open the text window. If it says there is no interested vehicle, close it and reopen once.
- Click the message box, type, read it back, click send once.
- Do not pick a saved template. Check whether the CRM adds the STOP line itself.
- A manual text shown as Delivered is confirmed.
- An invalid-number box can block both text and call. Take a screenshot to see it; page text may not show it.

## Send an email

- Subject and body can hold an old draft. In each: click, select all (ctrl+a), Delete, type.
- A grey mail icon means no email. Type below the header image. Some CRMs add the signature themselves. Accept a low deliverability warning once you have read it. If the window stays open after Send, it failed. Close it. Do not hunt for another Send button; one of them can create a deal.
- Some email boxes add a signature with a phone number every time.
- Open the tab and focus the subject. Type it.
```js
document.querySelector('EMAIL_TAB_SELECTOR').click();
await new Promise(r => setTimeout(r, 1200));
const s = document.querySelector('SUBJECT_SELECTOR');
s.focus();
if (document.activeElement !== s) throw new Error('HALT subject not focused');
'ready'
```
- Focus the body. Press ctrl+a, Delete, then type.
```js
const f = document.querySelector('BODY_FRAME_SELECTOR');
f.contentWindow.focus();
f.contentDocument.body.focus();
if (document.activeElement !== f) throw new Error('HALT body not focused');
'ready'
```
- Guard:
```js
const NAME = 'First Last', SUBJECT = 'the exact subject', BODY = 'the exact body';
const n = s => s.replace(/\s+/g, ' ').trim();
const who = document.querySelector('RECORD_NAME_SELECTOR').innerText.trim();
const f = document.querySelector('BODY_FRAME_SELECTOR');
if (who !== NAME) throw new Error('HALT wrong record');
if (n(document.querySelector('SUBJECT_SELECTOR').value) !== n(SUBJECT)) throw new Error('HALT subject does not match');
if (n(f.contentDocument.body.innerText) !== n(BODY)) throw new Error('HALT body does not match or signature left in');
'safe to send'
```
- Click Send once. If the box still holds the message, look at the timeline before clicking again. A bounce can show within a minute or so.
- Open the email window. Wait until the store name shows in the body, or typing can be lost.
- Empty To line: no email on file.
- Type the subject. Click in the body, ctrl+a, type over it.
- Read it back, send once. Check the status: sending, delivered, opened, dropped or failed.

## Call

- In some CRMs the Call button rings the rep first. If the call is still running at 2 minutes, end it.
- Calling depends on the store's phone setup. If a call shows a setup error, list the calls for the rep.
- Give the rep the brief line.
- Click the number once. Many CRMs ring the rep, then the customer. No visible change can be normal.
- Wait 2 minutes. No entry: reload once, wait another minute. Entries can take 5 minutes.
- Still none: do not click again. Mark 🟡 and say so.
- A phone icon in a list may only open the call log. Check which one dials.
- Where there is a choice of phones, use the number the customer has called or texted from. Call-back and reply buttons may also show on inbound entries; if reply opens nothing, use the text button.
- Take a screenshot right away: an invalid number shows a box, and then the text is blocked too.
- Watch the call panel move from calling the rep's phone, to calling the customer, ringing, in progress and completed.
- Do not click Hang Up. Watch until it shows completed:
```js
const t = document.body.innerText;
const i = t.indexOf('CALL_PANEL_HEADING');
i < 0 ? 'panel closed' : t.slice(i, i + 220).replace(/\n+/g,' | ')
```

## Log the call

- When the outcome box opens, give the rep 15 seconds to choose. Then pick the left-voicemail outcome and save.
- Where calling is not set up, the rep logs their own calls.
- Add the note on that call's own entry and save it there. A separate log-call tab can make a second entry. An automatic summary may need a call over 15 seconds. Transcripts mishear names and numbers.
- When the call completes, keep the left-message outcome, set the note to "left voicemail" and save. If the entry says someone spoke to the customer, ask the rep what was said. If the panel closed on its own, read the newest entry before saying anything about the call.
- Add a note with the button inside the note window. Appointments: pick date and time from the picker; typed times can go wrong.

### Finish a task

- Open the menu at the end of the task row, then mark it done.
- If only Reschedule shows, some CRMs need it once: choose it, leave only the "other" type checked, save, close and reopen the task panel. Mark as done then shows.
- Wait for the screen to confirm the task is complete.
```js
const card = document.querySelector('TASK_CARD_SELECTOR');
card.dispatchEvent(new MouseEvent('mouseover', {bubbles: true}));
card.querySelector('TASK_MENU_SELECTOR').click();
```
- Send credit applications only through the CRM's own button for them, and only with phone and email on file.

## Big runs

- Use the customer's name as the ledger ID where the CRM shows no number. Where page text is empty, work one person at a time, by screenshot.
- Linking delivery records to customers: if a typed date jumps to another year, set it with the calendar's year picker.
- Search by last name and email. Link a real match; a 5% match is not a match.
- No results: add a new record. No name and no email: leave it for the rep.
- Take a screenshot after each link. Some pages jump to the next row by themselves.
- A count of items left can be out of date. Trust the rows, or the report the rows come from.
- A linking window can take 3 to 4 seconds to open; wait for it. Do not resize the browser mid-run, because buttons move.
- Open the overdue list at the largest page size. Open each person by name, and mark each task done before the next:
```js
[...document.querySelectorAll('TASK_ROW_SELECTOR')].find(el => el.textContent.includes('NAME')).click()
```
- If a text and an email both went out inside the hold window, mark the task done without sending.
- Collect every ID on the open list. Lists often draw only the rows on screen, so the script scrolls:
```js
const wait = ms => new Promise(r => setTimeout(r, ms));
const ids = new Set();
const LINK = 'a[href*="RECORD_PATH"]';
const grab = () => document.querySelectorAll(LINK).forEach(a => { const m = a.getAttribute('href').match(/(\d+)\D*$/); if (m) ids.add(+m[1]); });
grab();
let box = document.querySelector(LINK);
while (box && !(box.scrollHeight > box.clientHeight + 50 && /auto|scroll/.test(getComputedStyle(box).overflowY))) box = box.parentElement;
box = box || document.scrollingElement;
for (let i = 0, same = 0; i < 60 && same < 3; i++) { const c = ids.size; box.scrollTop += box.clientHeight * 0.8; await wait(350); grab(); same = ids.size === c ? same + 1 : 0; }
const shown = (document.body.innerText.match(/Showing (\d+)/) || [])[1];
box.scrollTop = 0;
'shown=' + shown + ' collected=' + ids.size + ' ids=' + [...ids].sort((a, b) => b - a).join(',')
```
- The count shown and the count collected must match. If your tool cuts answers at 1,000 characters (about 220 IDs), end longer lists with `.slice(0, 200)` before `.join`, then again with `.slice(200)`.
- Read 5 people per batch: navigate, wait 4 seconds, reader, five times over.
- Send one person per batch: open, wait, text focus, type, guard, click, wait 2, email focus, type, body focus, clear, type, guard, click, wait 3, screenshot. A HALT stops everything after it. A batch tool may report only "failed" on a HALT, so take a screenshot to see where it stopped, clear the box, and check the timeline before going on.
- If a texting registration or limit notice appears, stop texts for the run.
- Where names repeat, use the name plus created date as the ledger ID. Work down one page of the list, then the next. Until you have tested the batch guard on this CRM, check each send by screenshot. Do not leave a record while its call panel is open.

## Traps

| What happened | Prevention |
|---|---|
| Wrong store name sent | Read the store on the lead |
| Wrong record opened | Check the name |
| Logged out mid-draft | Stop at the login page |
| Message typed into notes | Check the box's hint text |
| Sold car pitched | Look for the sold tag |
| Typing opened search or an appointment window | Focus step. Close with X, not save. |
| Same email sent twice | Check the timeline before a second click |
| Buyers asked about selling a car | Read the first entry |
| Two reps messaged within the hour | Check every rep's last touch |
| Inbox called clear from the bell | Open the store's incoming messages |
| Told customers a sold car was available because the website still listed it | A Sold mark wins over the website |
| Emailed an address from a second, sold record | Open record only |
| Real deal nearly noted as junk | Read the full timeline first |
