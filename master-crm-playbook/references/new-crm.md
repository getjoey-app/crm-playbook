# Add a new CRM

Goal: a working file for the CRM by the end of the first session, and real leads worked the same day.

## Pass 1: look only

Send, call and save nothing. Before you start, read the CRM's user agreement and ask the store. If the agreement says no, stop: use the playbook for drafts only.

1. Ask the rep: the store name for these leads, whose leads are in scope, how often to touch a lead, and which phone rings.
2. Read the menus and write down each page and its address.
3. Find these twelve things:
   1. New-lead list, and how "untouched" shows
   2. Inbox for customer replies, for the whole store
   3. Activity feed for all reps
   4. Missed appointments
   5. Next-record control
   6. Full timeline, and whether it has pages
   7. Vehicle, stock number, sold marker
   8. Text box, send button, opt-out marker
   9. Email box, default signature, send button, failure status
   10. Call button, which phone rings first, how the end shows, outcome choices
   11. How to add a note and finish a task
   12. Buttons never to click: start deal, credit pull, deposit, merge
4. Compare the bell and badge counts with the real lists. Write down what the badges miss.

## Pass 2: find buttons that do not move

```js
[...document.querySelectorAll('button,textarea,input,[contenteditable=true],iframe')]
  .filter(e => e.offsetParent)
  .map(e => e.tagName + '|' + (e.placeholder || e.innerText || '').trim().slice(0,20) + '|' + (e.name || '') + '|' + String(e.className).replace(/[^A-Za-z0-9 _-]/g,'').slice(-40))
  .join('\n').slice(0, 950)
```

Output is cut at 1,000 characters, so narrow the filter and run it again. Keep names made of words, such as sendTextButton. Skip random letters; those change.

## Pass 3: test without sending

1. Focus the text box and confirm it.
2. Type "draft check", read it back, and confirm search and notes stayed empty.
3. Clear it. Do the same in the email body and look for a signature.
4. Reload and confirm no draft was left.
5. For big runs, write a collector (all IDs in a list), a reader (one record in under 1,000 characters) and a guard that throws an error when the name or text is wrong. Test that the error stops the batch.

## Pass 4: first real customer

One lead with the rep watching. Learn how the call rings, how long its entry takes, and where the outcome is saved.

## Pass 5: write the file

Name it `crm-` plus the CRM's name, in the references folder. Use `references/crm-any.md` as the pattern. The checker requires these headings:

Navigation, New lead check, Inbox check, Read a record, Send a text, Send an email, Call, Log the call, Big runs, Traps

Write "Not mapped yet" under anything not learned. Then add the CRM to SKILL.md section 1 and its description, to my-setup, and to lessons, and run the checker.

Keep passwords, customer details and store-only links out of the CRM file. Store links go in my-setup.
