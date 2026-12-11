---
name: outreach
description: "Write the next outreach touch to one person and only that, an email or a LinkedIn DM, against what changed on both sides since the last one. Four variants resolved at stop 0 by the trigger and the thread: inbound-response answers somebody who reached out, signal-led opens on the signal that fired, re-engagement returns to a quiet thread on a new fact, cold-outbound is the first touch and assumes nothing. Also rewrites an existing draft to the bar. Shows a sourcing brief and the draft, saves nothing before the operator's ok and never sends; a multi-touch sequence is refused by design and answered with the next touch. Not for: content for the feed (write), the account POV (research), the person's angle and buckets (enrich-persona), the qualification (icp-qualifier), classifying the replies to a campaign (reply-handler), the CRM or entity write (sync)."
when_to_use: "'scrivi la mail a X', 'scrivi il prossimo messaggio a X', 'preparami un DM per X', 'riscrivi questa mail', 'migliora questo messaggio', 'cosa gli scrivo adesso', 'scrivimi la sequenza per X' (answered with the next touch), '/outreach'. Fires on a handoff from enrich-persona and on a person nobody prepared, in which case it retrieves what exists first. Not a trigger: 'scrivi un post su X' (write), 'classifica le risposte della campagna' (reply-handler)."
goal: "One touch, written against the world as it is today rather than as it was when the plan was made."
outcome: "the sourcing brief and the draft in chat; after the operator's explicit ok, one entry appended to 12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/outreach-log.md marked drafted; on a send the operator confirms, the entry marked sent, an [action] row handed to sync variant entity for 03-entities/org/{slug}/history.md and the activity handed to sync variant crm; the delta between draft and send in 12-workspace/03-learning/outreach-deltas/{YYYY-MM}-deltas.md. Or a STOP record in .claude/skills/outreach/memory.md"
inputs:
  required: [person]
  recommended: [account, angle, pov, enrichment, thread-state, channel, voice-file]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, search]
feeds_into: [sync]
version: 3
last_updated: 2026-11-22
model: sonnet
---

# outreach, the next touch

One touch, the next one, never a sequence. A timeline fixed today for a message going out in nine days is fixed against a world that will have moved on both sides: they will have hired, shipped or gone quiet, and the team will have published, signed a customer or learned something that changes the argument. So the unit is the touch, and the next one is written when the previous one has landed.

## How it works

### Stop 0, memory, the variant, the voice

Read [[.claude/skills/outreach/memory.md]] first: its learnings patch the stops below.

- **No person named**: `STOP: no person`.
- **A full sequence asked for**: `STOP: sequence refused`, then the run writes the next touch only, plus the condition that would make the one after it writable.
- **Already drafted**: `outreach-log.md` holds an entry for this person still marked `drafted`: show it and `STOP: duplicate`, unless the operator asks for a new one.

Then the variant, from the trigger and the thread state, read top down, first match wins. Open only its file.

| Variant | Fires when |
|---|---|
| `inbound-response` | they reached out: a form, a reply to a post, a DM, an intro. [[.claude/skills/outreach/variants/inbound-response.md]] |
| `signal-led` | a signal fired and the POV placed this person on the committee. [[.claude/skills/outreach/variants/signal-led.md]] |
| `re-engagement` | a thread went quiet and a new fact exists. [[.claude/skills/outreach/variants/re-engagement.md]] |
| `cold-outbound` | none of the above, first touch. [[.claude/skills/outreach/variants/cold-outbound.md]] |

The thread state decides three of them, so they exclude each other. A request that fits none, or two with nothing to decide: `STOP: variant unresolved`, naming both. None of the four may open on the silence.

**The voice is loaded next, before a line is written.**

1. `12-workspace/01-workstreams/gtm/01-knowledge/voice.md`: the operator's recurring constructions, what they cut on sight, the register by counterpart, the language that converted. Unreadable: `STOP: no voice loaded`. A touch in a borrowed voice is worse than none.
2. The recent entries of `12-workspace/03-learning/outreach-deltas/{YYYY-MM}-deltas.md`. They are examples, not a checklist: where one shows a construction cut again and again, do not produce it.

### Stop 1, the mode, then retrieve

**Handoff**: the angle arrives with the person, the account and the buckets. **Out of the blue**: nothing arrives, so everything is retrieved first, cheapest and most trustworthy first.

1. The person page, `03-entities/people/contacts/{slug}.md`: § Summary with its `[HYPOTHESIS]` lines, § State, and § History, what they published and what they told the team.
2. The account, `03-entities/org/{slug}/`: `{slug}.md` for the Summary and the State, `history.md`, `org-chart.md`.
3. The desk: `pov.md` and `enrichment.md` in `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/`.
4. The CRM: the contact and the company record.
5. `09-sources/call-summaries/`, searched on the person and the account.

What is missing is named, never invented. Nothing and nobody produced an angle: `STOP: no angle`, routed to `enrich-persona`.

### Stop 2, where the thread is

The CRM computes the last interaction per channel, the first contact, the first reply and the next meeting, the read-only fields of [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]. Read the open thread: what was sent, what they answered, where it sits. A thread waiting on them is not waiting for another message: `STOP: waiting on them`.

### Stop 3, the two worlds

**The frame, read once.** [[01-foundations/04-narrative/positioning.md]], its Positioning statement and its Secondary anchor, for where the company sits against the alternatives; [[01-foundations/04-narrative/messaging.md]] for what it says canonically. They frame the writing and never dictate it: the touch need not carry the statement, must not repeat the messaging and must not contradict either.

**Their world since the last touch**: a hire, a round, a launch, a departure, a post. A light re-check with the Search provider against the signal stack of `pov.md`, never a research pass.

**Our world since the last touch**:

- what the team shipped or published, from [[log.md]] and the desk content artifacts;
- who the company now serves, from `04-customers/`: a customer that is proof for their segment changes what can be claimed;
- who the team now knows, from the people pages in `03-entities/people/team/` and `03-entities/people/contacts/`: a connection in common is a warm path;
- what changed in the offer, from the Current state of [[07-memory/MEMORY.md]].

**A re-entry needs a new fact from one of the two worlds.** Without one: `STOP: no new fact`, and the wait is recorded with the condition that would end it. The move itself is read from `pov.md`, never recomputed here.

### Stop 4, the channel, then that channel's library

The channel is where they answer: what they told the team on their page, and the last interaction per channel. Then that channel's library only.

| Channel | Practice first | Then the reference | The craft |
|---|---|---|---|
| Email | [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]] | [[02-wiki/02-demand-generation/01-context/03-outbound/email-frameworks.md]] | [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]] |
| LinkedIn DM | [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-dms.md]] | [[02-wiki/02-demand-generation/01-context/03-outbound/dm-frameworks.md]] | [[02-wiki/02-demand-generation/01-context/03-outbound/dm-craft.md]] |

**Practice beats reference.** A message the team already sent to this role, with the reply it got, is evidence; a framework is a starting point that never met this market. A practice page with no section yet: use the framework and say which one. Frameworks are a palette: the opener of one and the offer of another is legitimate where it fits the diagnosis.

### Stop 5, compact, then write

The stops above assemble the POV, the angle, the pages, the thread, both worlds and the craft, so distil a brief of at most 10 lines first: who, what changed, the one argument, the one ask.

Then write, from the craft page of the channel and:

- [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]: Ego protection, Destination language, and Pattern breakers, two or three fitted to the diagnosis, never more;
- [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-playbook.md]]: The personal reference rule, and ATL and BTL with Opening altitude for the altitude of this person;
- [[02-wiki/02-demand-generation/01-context/03-outbound/subject-lines.md]] for the subject, written last and looking internal.
- the approach page of the person's persona, `02-wiki/01-product-marketing/01-context/02-personas/{persona}/approach.md`, when the enrichment named one: the angle, the CTA, the objections and the language that converted for that kind of person.

Four rules decide whether it reads as written by a person.

1. **Destination language**: say what they become, never what the company built.
2. **Ego protection**: no line implies they are wrong, behind or failing; the problem is named at the level of the situation or the stage.
3. **Rewrite, never patch**: open from the anchor, one problem, one destination line, one soft ask. A patched draft keeps the shape that failed.
4. **The voice is the last layer.** The craft supplies the structure, the voice file makes it sound like the operator. The language follows the prospect, whatever language the brain is written in.

### Stop 6, the gate

The ten points and who owns each failure: [[.claude/skills/outreach/schemas/quality-gate.md]]. All ten pass or the draft goes back. Point 6 runs as a script, never by eye: write the draft to `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/draft.md`, run `python3 .claude/skills/brain-lint/scripts/lint.py --path` on it, fix every banned-formula and dash finding, and delete the scratch file. A point that cannot be met: `STOP: gate failed`, naming the point and its owner, and no draft is shown.

### Stop 7, the sourcing brief, the draft, then wait

The sourcing brief first, always: who the person is in two facts, then, line by line for everything load-bearing, where it came from. The operator catches a wrong fact here, before prose that reads well makes it look true.

Then the full draft in chat, and wait for an explicit ok on the text. Never save in the same turn as presenting. No ok: nothing is saved, `STOP: not approved`.

### Stop 8, save, then record the send

On the ok, append one entry to the outcome file, marked `drafted`, and run `python3 .claude/skills/brain-lint/scripts/lint.py --path <the file>`. Approving the text and sending it are two events: no skill here sees an outbox. When the operator says it went out, mark the entry `sent`, hand `sync` variant `entity` one `[action]` row for the account's `history.md`, and `sync` variant `crm` the activity. Until then: `STOP: not sent`, the normal state of every touch before somebody presses send.

### Stop 9, the delta, where this skill learns

After the operator edits the draft, append what changed and why, never the diff alone, to `12-workspace/03-learning/outreach-deltas/{YYYY-MM}-deltas.md`, then route it.

| The delta says something about | Where it goes | Gate |
|---|---|---|
| how this operator writes | `12-workspace/01-workstreams/gtm/01-knowledge/voice.md`, the rule with its instance count | none, the desk is free-write |
| how anyone should write to this market | the craft page that owns it, proposed through `08-inbox/skills/` | the human gate, never applied by this skill to itself |

A message that shipped and got a reply worth having goes to the practice page of its channel as a new section: the message as sent, verbatim, with names, companies and numbers as placeholders, and one field above it, Why it worked. The frameworks are never edited here.

## Output

`12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/outreach-log.md`, beside `pov.md` and `enrichment.md`. Append-only, one entry per touch: the date, the channel, the role, the angle used, the message as approved, `drafted` or `sent`, and the outcome when it arrives. What was sent on a date stays what was sent on that date.

| What happened | Desk log | Account `history.md` and CRM |
|---|---|---|
| draft approved, send unconfirmed | the entry, `drafted` | nothing |
| send confirmed by the operator | the entry, `sent` | the `[action]` row and the activity |

**STOP record**, in chat and as a dated row `YYYY-MM-DD | person | reason` under `## STOP records` of [[.claude/skills/outreach/memory.md]]. These are shared, and a variant file may add its own:

- `no person`: nobody named.
- `variant unresolved`: two variants fit, both named.
- `duplicate`: a drafted entry for this person already waits.
- `sequence refused`: a full sequence was asked; the next touch and the condition for the one after it are given.
- `no voice loaded`: the voice file cannot be read.
- `no angle`: nothing produced one; routed to `enrich-persona`.
- `waiting on them`: the thread is open and the ball is theirs.
- `no new fact`: a quiet thread and neither world moved; the condition that would end the wait is named.
- `gate failed`: a point of the ten fails, named with its owner.
- `not approved`: no ok on the text; nothing saved.
- `not sent`: approved and saved, the send not confirmed; no `[action]` row.

## References

- The four variants, one file each: [[.claude/skills/outreach/variants/inbound-response.md]], [[.claude/skills/outreach/variants/signal-led.md]], [[.claude/skills/outreach/variants/re-engagement.md]], [[.claude/skills/outreach/variants/cold-outbound.md]]
- The ten-point gate: [[.claude/skills/outreach/schemas/quality-gate.md]]
- Where the company sits and what it says: [[01-foundations/04-narrative/positioning.md]], [[01-foundations/04-narrative/messaging.md]]
- The read-only interaction fields of a contact: [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]
- The practice pages, read first: [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-emails.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/our-best-dms.md]]
- The frameworks: [[02-wiki/02-demand-generation/01-context/03-outbound/email-frameworks.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/dm-frameworks.md]]
- The craft of each channel: [[02-wiki/02-demand-generation/01-context/03-outbound/email-craft.md]], [[02-wiki/02-demand-generation/01-context/03-outbound/dm-craft.md]]
- Ego protection, destination language, pattern breakers: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]
- The personal reference rule, ATL and BTL, opening altitude: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-playbook.md]]
- The subject, written last: [[02-wiki/02-demand-generation/01-context/03-outbound/subject-lines.md]]
- The personas and their approach pages: [[02-wiki/01-product-marketing/01-context/02-personas/README.md]]
- What moved on our side: [[log.md]], [[07-memory/MEMORY.md]]
- The banned formulas the gate runs: [[.claude/rules/banned-formulas.md]]
- The entity and CRM write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/outreach/memory.md]]
