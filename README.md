<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/art/banner-dark.jpg">
    <img src=".github/art/banner-light.jpg" width="900" alt="A car lot under a big orange kangaroo sign. Your AI agent works the leads. You talk cars.">
  </picture>
</p>

# CRM playbook for car sales

This is the playbook a working car salesperson uses to run leads with an AI agent. The agent reads the customer's record, writes the text and the email, lines up the calls and logs them in your CRM. You check it, and you do the talking.

<p>
  <a href="CHANGELOG.md"><img src="https://img.shields.io/github/v/tag/getjoey-app/crm-playbook?sort=date&style=flat-square&label=version&labelColor=212121&color=C2410C" alt="Newest version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/getjoey-app/crm-playbook?style=flat-square&label=license&labelColor=212121&color=C2410C" alt="License"></a>
</p>

<p>
  <a href="https://getjoey.app/playbook"><img src=".github/art/button-playbook.png" height="46" alt="Copy the playbook"></a>
  <a href="https://getjoey.app/signup"><img src=".github/art/button-trial.png" height="46" alt="Start 14 days for $0"></a>
</p>

The playbook is free. The second button is for JOEY, our paid product that runs in your browser: card required, nothing charged today.

[Start in 3 steps](#start-in-3-steps) · [CRMs](#crms-and-how-far-each-was-tested) · [How it works](#how-it-works) · [What it will not do](#what-it-will-not-do) · [Questions](#questions) · [Contributing](#contributing)

## One customer, start to finish

<p align="center"><img src=".github/art/demo.gif" width="560" alt="Film of one customer. The agent reads the record, checks the stop list, writes a text and an email, hands the call to you and saves the note. The next customer said STOP and is skipped."></p>

The film is a drawing of a run, with made-up customers. Say "." for one lead, or "run 50" to work that many without stopping.

| Say | Get |
|---|---|
| . | New leads, inbox and missed appointments first, then the next person |
| run 50 (up to 250) | That many customers without stopping |
| do calls | One call at a time through your phone |
| status, stop | Where it stands, or finish and report |
| learn this CRM | Steps for a CRM it does not know yet |

## Start in 3 steps

Your agent needs a browser it can control, with your CRM open and signed in. Without one it can still write drafts from what you paste.

**Claude**

1. Download [master-crm-playbook.skill](master-crm-playbook.skill) and add it as a skill in Claude's settings.
2. Open your CRM in Chrome with the Claude side panel.
3. Say "set up my playbook" and answer its questions.

**Claude Code**

1. Run `git clone https://github.com/getjoey-app/crm-playbook.git`.
2. Copy the folder `crm-playbook/master-crm-playbook` into `~/.claude/skills/`.
3. Start Claude Code with a browser connected and say "set up my playbook".

**Codex**

1. Put `PLAYBOOK.md` in an empty folder and start Codex there.
2. Say "Read PLAYBOOK.md to the end and follow it."
3. Answer its set-up questions.

**Gemini CLI**

1. Put `PLAYBOOK.md` in an empty folder and start Gemini CLI there.
2. Say "Read @PLAYBOOK.md to the end and follow it."
3. Answer its set-up questions.

Any other agent: copy all of `PLAYBOOK.md`, paste it as your first message, and send.

[PLAYBOOK.md](PLAYBOOK.md) is the whole playbook in one file. The folder [master-crm-playbook](master-crm-playbook) is the same playbook as a skill.

## What it looks like

<p align="center"><img src=".github/art/shot-setup.png" width="560" alt="The set-up: the agent asks for your name, your CRM, your hours and who it may text."></p>

The set-up asks a few questions at a time. Your answers stay in your own copy.

<p align="center"><img src=".github/art/shot-report.png" width="560" alt="A status report: two customers done, one still open because the text shows Sending, one skipped because the record shows STOP."></p>

After each customer you see what went out, what is still open, and why someone was skipped. Both pictures are drawn, with made-up people.

## CRMs, and how far each was tested

| CRM | State |
|---|---|
| Any CRM | General lessons from past sessions. Test each button once on yours. |
| A CRM you map with "learn this CRM" | Your own steps, kept in your copy |

This table comes from the playbook itself, so it changes when the playbook does. For any other CRM, say "learn this CRM" and the agent maps it with you.

## How it works

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/art/how-dark.png">
    <img src=".github/art/how-light.png" width="560" alt="How it works. You sign in. The agent reads the record, checks the stop list and writes the text and email. You talk on the phone. The agent logs the call and starts the next customer.">
  </picture>
</p>

It works in the browser tab you already have open. There is no connection to install in your CRM, and nothing in this repo runs on a server of ours.

## What it will not do

- Text a number that said STOP.
- Contact anyone marked Do Not Contact, or clear that mark.
- Email someone who unsubscribed.
- Give a customer a price, payment, trade value or rate.
- Type your password, pull credit, or start a deal unless you ask for that exact thing.

<p align="center"><img src=".github/art/shot-stoplist.png" width="560" alt="Six rules of the stop list, from the playbook itself."></p>

These are instructions to an AI agent, and an agent can make mistakes. Watch the first leads yourself. Check your store's rules and the texting laws where you are before you use it at volume.

## Your details stay with you

The setup in this copy is blank. Your name, store and links go into your own copy. Do not post a filled-in copy.

## Questions

**Do I need JOEY to use this?** No. You need an AI agent that can control a browser, and your own CRM login.

**Does it send without asking me?** In a run, yes. "run 50" texts and emails up to 50 customers without stopping. Start with "." and one lead at a time, and set your agent to ask before it acts until you trust what it writes.

**Who makes the calls?** You do. The agent clicks the number, your phone rings, and you talk. It writes the note afterwards.

**Can I change the rules?** Yes. Your own rules win over everything in the playbook except the stop list.

**How do I get a new version?** When the salesperson changes theirs, this one gets a new version, listed in [CHANGELOG.md](CHANGELOG.md). On GitHub, choose Watch, then Custom, then Releases to hear about it. Keep your filled-in setup when you swap the files.

**Is JOEY itself open source?** No. This playbook is the part that is open today.

## Contributing

Found a step that no longer works, or learned something any CRM user needs? [Open an issue](https://github.com/getjoey-app/crm-playbook/issues/new/choose). [CONTRIBUTING.md](CONTRIBUTING.md) says what helps and how a change gets in. Never post a customer's details, also not in a screenshot.

Something that could send a message to the wrong person goes to [SECURITY.md](SECURITY.md) instead.

## Who made it

It comes from the people who make [JOEY](https://getjoey.app). It is not made by or connected to any CRM company.

Free to use, change and share under the [MIT license](LICENSE).
