# Contributing

Thank you for helping. The most useful thing you can send is a step that no longer works, or a lesson that holds for any CRM. Leave the CRM maker's name out: this playbook names none.

## Before you post

Take out every customer name, phone number, e-mail address, store name and CRM link with an ID in it. Check your screenshots too. Anything posted here is public, and a copy can stay around after you delete it.

## Report a step that is wrong

Use the form [A step is wrong](https://github.com/getjoey-app/crm-playbook/issues/new?template=wrong-step.yml). Say which step, what the playbook says and what you saw.

## Add a lesson

1. Say what happened and what prevents it, in words that fit any CRM.
2. Test it on one record, with you watching.
3. Run `python3 master-crm-playbook/scripts/check_playbook.py master-crm-playbook --share`. It looks for phone numbers, e-mail addresses and filled-in setup.
4. Send it with the form [A new lesson](https://github.com/getjoey-app/crm-playbook/issues/new?template=crm-map.yml), or as a pull request.

Say how far you tested it. "Read one record, sent nothing" is a good answer.

## Pull requests

This repo is built from the salesperson's own playbook, so we do not press the merge button here. We read your pull request, and if it fits we put the change into that playbook. It comes back here in the next version, and we close the pull request with a link to it. The commit will carry the name JOEY, not yours.

A change that weakens the stop list will not go in.

By sending a change you agree that it is shared under the [MIT license](LICENSE).

## Questions

Write to support@getjoey.app.
