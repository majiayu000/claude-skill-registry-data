---
name: event-follow-up
description: "Turn an event or a webinar into pipeline: before it, read the event page or the registrant list, hand the companies to icp-qualifier, map each person's role and pick who to book a meeting with, with a meeting request drafted for each; after it, draft the follow-up for each person by attendance, attended, registered and missed, or met in person, each naming the event. Drafts are shown in chat and never sent; the event file is kept on the prospecting desk and the attendance goes to the CRM through sync on the operator's ok. Not for: a company list from an exhibitor page with no event the company attends (list-build), the verdict itself (icp-qualifier), the next touch to one account outside an event (outreach), the emails after a sales call (recap), a nurture sequence to newsletter subscribers (newsletter)."
when_to_use: "'abbiamo un evento giovedi, chi vale la pena incontrare', 'ecco la lista degli iscritti al webinar', 'prepara i follow-up dell'evento', 'scrivi ai partecipanti del webinar', 'chi non si e' presentato al webinar', 'ho conosciuto queste persone alla fiera', 'trasforma l'evento in pipeline', '/event-follow-up'. Fires on an event page or a registrant export before the event, and on an attendance export or a list of people met after it. Entry of the prospecting chain, handing companies to icp-qualifier."
goal: "Every person worth a conversation at an event gets a meeting request before it and a follow-up after it that could only have been sent to them."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/events/{slug}.md: the event, the people with their verdict, role and attendance, and the drafts the operator approved; the attendance handed to sync variant crm on the ok. Or a STOP record in .claude/skills/event-follow-up/memory.md"
inputs:
  required: [event, people]
  recommended: [event-date, event-page, agenda, met, notes, channel]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [scraper, crm, calendar]
feeds_into: [icp-qualifier, sync/crm, outreach]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# event-follow-up, an event turned into conversations

The people at an event share one fact with the company: they were in the same room or on the same call. Every message this skill drafts starts from that fact.

## How it works

### Stop 0, the memory, the event, the phase

Read [[.claude/skills/event-follow-up/memory.md]]. Then resolve the event: its name, its date, its page. No date, or a name two events answer to: `STOP: event ambiguous`, one question for the date or the page.

| Variant | When | Schema |
|---|---|---|
| `before` | the event is today or ahead | [[.claude/skills/event-follow-up/variants/before.md]] |
| `after` | the event is past | [[.claude/skills/event-follow-up/variants/after.md]] |

The script of stop 2 prints the phase from the event date; the operator's own word ("dopo l'evento", "domani") wins. The slug is the event name and year in kebab-case, `acme-summit-2026`. When `events/{slug}.md` exists, the run continues on it: a `before` file gains its `after` section. The same phase already drafted for every person: `STOP: already drafted`, naming the file, and ask whether to redo it.

### Stop 1, the people

The people come from an export the operator hands over (registrants, attendance, badge scans) or from the event page. A page is read through the Scraper by the rules of [[.claude/tools/connections.md]]: the speakers, the sponsors, the agenda with its session titles, and an attendee list when the page shows one. The rows go to a CSV outside the repository. The people the operator met in person are named in the request or asked for in one question during `after`.

No export, no page and no names: `STOP: no attendees`, naming what would unblock it.

### Stop 2, normalise, by script

    python3 .claude/skills/event-follow-up/scripts/attendees.py <export.csv> --event-date <YYYY-MM-DD> --met "<names>" --companies-out <companies.csv>

It finds the columns by their header, keeps name, title, company and domain, derives the domain from a work email and never prints the email, flags a personal mailbox, deduplicates, sets the attendance (`attended`, `missed`, `met`, `registered`) and prints the phase. Exit 2 is `STOP: no attendees`.

Write the event file now, the table under `## People`, so an interrupted run leaves it readable.

### Stop 3, fit, through icp-qualifier

Hand the companies file to `icp-qualifier`. It returns, per company, the verdict, the segment, the Account Score and the Fit Explainer, and writes the entity pages and the CRM payloads through `sync`, which this skill never calls for that. Copy the verdict and the score into the event table. A company with a current verdict on its entity page is read, not qualified again.

### Stop 4, each person's role

Open [[01-foundations/02-audience/03-archetypes/buying-committee.md]] and place each title on a role: Decision maker, Champion, Influencer, Gatekeeper, Technical gate, End user, for the company's segment. Where the page is still a skeleton (it carries its `What this page is for` block, or its tables are blank), place by seniority: a founder, C-level, VP or Head of is the Decision maker, a manager or lead the Champion, everyone else the End user. The hand-over then names the page that would sharpen the roles.

### Stop 5, the craft, compacted

Open the voice `12-workspace/01-workstreams/gtm/01-knowledge/voice.md`, then [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]] for the value line per persona, [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]] or [[02-wiki/02-demand-generation/01-context/03-outbound/dm-craft.md]] for the channel, and [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]] for ego protection. Write a brief of at most twelve lines: the voice rules, the value line per role, the word count and the one-ask rule of the channel. The drafts are written from the brief. A missing voice file or a skeleton page is named in the brief and the drafts go on in a plain first-person register, shorter.

### Stop 6, the variant's drafts

The variant says who gets a message, what it carries and its gate. At most 15 drafts a run, in order of verdict `in` first, then Account Score, then role. Every draft names the event in its first two lines, carries one ask, and is in the prospect's language.

### Stop 7, show, wait, then write

In chat: the people table with verdict, role and attendance, then the drafts, then the people who get none and why. Nothing is sent, by this skill or by any tool it calls. On the operator's ok:

1. The approved drafts go into the event file under `## Before` or `## After`, one block per person.
2. The attendance of each person, as an activity naming the event and its date, goes to `sync` variant `crm`.
3. An approved draft to a person whose account is already worked carries a pointer in the event file to `02-prospecting/accounts/{slug}/`, where `outreach` takes the next touch.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/events/{slug}.md`, beside `lists/` and `accounts/`: the event (name, date, page, agenda), `## People` with name, title, company, domain, verdict, score, role, attendance, then `## Before` and `## After` with the approved drafts. No email address or phone number is written there.

**STOP records**, printed in chat and appended as `YYYY-MM-DD | event | reason` under `## STOP records` of [[.claude/skills/event-follow-up/memory.md]]:

- `STOP: event ambiguous` when the date is missing or two events answer to the name.
- `STOP: no attendees` when no export, page or name gives a person.
- `STOP: already drafted` when the phase's drafts exist for every person in the event file.

## References

- The before variant: [[.claude/skills/event-follow-up/variants/before.md]]
- The after variant: [[.claude/skills/event-follow-up/variants/after.md]]
- The normaliser and the phase: [[.claude/skills/event-follow-up/scripts/attendees.py]]
- What this skill has learned: [[.claude/skills/event-follow-up/memory.md]]
- How a page is read through the Scraper: [[.claude/tools/connections.md]]
- The roles in a purchase: [[01-foundations/02-audience/03-archetypes/buying-committee.md]]
- The value line per persona: [[02-wiki/01-product-marketing/01-context/01-messaging/messaging-matrix.md]]
- The email craft: [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]]
- The DM craft: [[02-wiki/02-demand-generation/01-context/03-outbound/dm-craft.md]]
- Ego protection and the saturated patterns: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]
- The qualifier the companies go to: [[.claude/skills/icp-qualifier/SKILL.md]]
- The CRM writer: [[.claude/skills/sync/SKILL.md]]
