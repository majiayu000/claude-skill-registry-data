---
name: reply-handler
description: "Classify the replies to a campaign and draft the answer to each: read them from the Mail tool or a pasted export, the quoted thread set apart by script, put every reply in one class (interested, question, objection, not interested, not now, referral, wrong person, data source, out of office, unsubscribe), draft the answer its class calls for on the outreach it answers, from the objection library, the objection answers and the outreach guidelines, show every draft in chat and send nothing; after the operator's ok, append each to the account's outreach log and hand the contact's status to sync (variant crm). An unsubscribe is honoured and never answered with a pitch; a data-source question is answered from what the brain records, never invented. Not for: answering someone who wrote first with no campaign behind it (outreach, variant inbound-response); the next cold touch on a quiet thread (outreach); a call transcript (process-call); designing the campaign (campaign-strategist)."
when_to_use: "'gestisci le risposte della campagna', 'classifica le risposte', 'chi ha risposto alla campagna logistics?', 'prepara le risposte alle reply', 'smista le risposte di questa settimana', 'ho incollato le risposte, preparami le bozze', 'rispondi alle obiezioni arrivate', 'reply handler', '/reply-handler'. Fires on the replies to a campaign, read from the Mail tool or pasted as an export."
goal: "Every reply to a campaign in one class, with the answer its class calls for drafted and the contact's state handed on, nothing sent."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-replies.md beside its evidence {YYYY-MM-DD}-replies.csv; after the operator's ok, one entry per reply appended to 12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/outreach-log.md and the contact status handed to sync (variant crm); or a STOP record in .claude/skills/reply-handler/memory.md"
inputs:
  required: [replies]
  recommended: [campaign, since-date]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [mail, crm]
feeds_into: [sync/crm, sync/entity, update/todo, enrich-persona]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# reply-handler, every reply to a campaign classed and answered

The replies to a campaign in, one class and one drafted answer per reply out. Nothing leaves the mailbox from here: the operator sends.

## How it works

### Stop 0, memory and the replies

- Read [[.claude/skills/reply-handler/memory.md]] first: its learnings patch the stops below.
- Read the replies from one source:

| Source | How it is read |
|---|---|
| the Mail tool | the vendor in [[.claude/tools/connections.md]]; the replies to the campaign's sends since `since-date` (default: the last 7 days), their words only, the quoted thread stripped |
| a pasted export | the text or the CSV in chat, or a file the operator names |

- Nothing read and nothing pasted: `STOP: no replies`. A campaign name matching two files in `campaigns/`: `STOP: ambiguous campaign`, both named.
- Write each reply as one row of `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-replies.csv` with the columns `id, from_name, from_email, company, date, subject, body`. The id is the message id, or `export-{n}` for a pasted reply.
- At most 30 replies per run, oldest first. The rest wait for the next run and are counted.

### Stop 1, the first pass, by script

```bash
python3 .claude/skills/reply-handler/scripts/triage.py triage 12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-replies.csv --seen 12-workspace/01-workstreams/gtm/02-prospecting/*-replies.md
```

- It first sets the quoted thread apart: `body` keeps their words, `quoted` the thread below them, so our own message, its opt-out footer included, is never classified as theirs.
- It marks what a pattern settles: `unsubscribe` (an opt-out wins over every other reading of the same reply), `out of office` with its return date, `not a reply` (a bounce, a system notice), `handled` (its id is in an earlier replies file).
- Every reply already handled: `STOP: already handled`, with the file that holds them.

### Stop 2, the pages, compacted

Open one page at a time:

1. [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-library.md]]: the ranked objections in their words, and the answer block each one points to.
2. [[02-wiki/03-sales-enablement/01-context/02-scripts/objection-answers.md]]: per objection, what they might mean, the question that tells which, what to say, what to ask next; and what to say with no answer.
3. [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-handling.md]]: the three types and the steps, read for a written reply.
4. [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]: ego protection, the disarming moves, the saturated patterns.
5. [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]: the Status values the contact takes; with the page a skeleton, its starting model.
6. `12-workspace/01-workstreams/gtm/01-knowledge/voice.md` when it exists: how the operator writes.

Compact them into a brief of at most 12 lines. A page still a skeleton is skipped and logged, its part of the draft takes the generic default below, and the file closes on one line naming it.

Then, per reply, **the outreach it answers**: the entry of `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/outreach-log.md` they replied to, its angle, its ask and the message as sent; no entry, the campaign file in `campaigns/` and the message that got the reply, from the Mail thread or the `quoted` column. Neither found: the reply is marked `outreach not found` and its draft answers their words alone.

### Stop 3, classify the rest

Each reply the script left empty gets one class, written in the `class` column, read in this order: `data source` asks where we got their name, their address or their data; `referral` names someone else to talk to; `wrong person` says it is not theirs and names no one; `objection` pushes back on the problem, the price, the timing of a tool, an incumbent; `not now` agrees and defers, with or without a date; `not interested` is a plain no, with no reason to answer; `interested` asks for the next step; `question` asks about the offer, the price or how it works, and asks for no next step. An objection takes its row of the library, matched on meaning, or `new` when no row says it.

```bash
python3 .claude/skills/reply-handler/scripts/triage.py count 12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-replies.csv
```

### Stop 4, draft by class

| Class | The draft | The state handed on |
|---|---|---|
| interested | the next step they asked for, a time or the asset, and nothing new to sell | the Status value for a live conversation |
| question | the answer, direct, from the page that holds it, [[02-wiki/01-product-marketing/01-context/01-messaging/faq.md]], [[02-wiki/03-sales-enablement/01-context/04-commercial/pricing.md]] or [[02-wiki/03-sales-enablement/01-context/05-collaterals/proof-points.md]], then one ask. No page answers it: no answer invented, the reply flagged to the operator | the Status value for a live conversation |
| objection | its block of objection answers adapted to writing: agree with what is true, the question that tells which, the one piece they did not have. A `new` objection: the honest answer of the page, and no invented proof | unchanged |
| not now | thanks, and the date to come back: theirs when they gave one, otherwise one question asking for it | the Status value for a paused contact, and the date to `update` variant `todo` |
| not interested | thanks, and the exit: no question, no rebuttal, no offer | the Status value for a contact who declined, never the one for do not contact |
| referral | thanks, and the ask for the introduction or for permission to name them | unchanged; the named person to `enrich-persona` |
| wrong person | thanks, and one question: who owns it | the Status value for not a fit |
| data source | where their data came from, as the brain records it: the `## Provenance` of their section in the account's `enrichment.md`, the list in `lists/` that sourced the account; and the offer to take them off the list. Nothing recorded: no draft, the reply flagged to the operator as `source not recorded` | unchanged |
| out of office | no answer; the next touch waits for the return date | unchanged |
| unsubscribe | no answer, or one line confirming the removal: no pitch, no link, no question, no offer; when they also ask where we got their data, the source as the data source row states it | the Status value for do not contact |

- Every draft continues the outreach it answers, read at stop 2: it keeps that message's angle and never asks again a question that message already asked.
- Generic defaults on a skeleton page: the objection draft acknowledges, asks the question that isolates it, and offers to send what would answer it; the guidelines' absence leaves the drafts short and plain.
- Read every draft against the saturated patterns and the ego protection of the guidelines before it is shown.

### Stop 5, write and show, then wait

- Write the file in the shape under Output, then show the counts and every draft in chat.
- Wait for the operator's ok, per reply or for all. No ok: nothing below happens, and the file keeps every draft marked `drafted`.
- No Mail tool call sends or schedules anything, on any class.

### Stop 6, after the ok

Per approved reply:

- Append one entry to `12-workspace/01-workstreams/gtm/02-prospecting/accounts/{slug}/outreach-log.md`, the shape `outreach` declares: the date, the channel, the seat, their reply and its class, the answer as approved, marked `drafted` until the operator confirms the send.
- Hand the contact's Status value to `sync` variant `crm`. An unsubscribe is handed even when nothing is sent.
- When the account has an entity page: their reply as an `[outcome]` row, and an objection's words as a `[feedback]` row, to `sync` variant `entity`.
- An objection marked `new` is appended to `06-learning/voice-of-the-market/objections/{YYYY-MM}-objections.md`, their words as written, with its source.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/{YYYY-MM-DD}-replies.md`, dated because reply batches accumulate, beside the evidence `{YYYY-MM-DD}-replies.csv`.

    ---
    status: emergent
    scope: personal
    description: "Replies of YYYY-MM-DD, {campaign}"
    last-reviewed: YYYY-MM-DD
    tags: [gtm, outbound]
    related: []
    ---

    # Replies, YYYY-MM-DD

    Campaign, source, replies read, handled before, not a reply, over the limit.

    ## Counts                  the table the script printed
    ## Replies
    ### {n}. {name}, {company}, {class}
    Received YYYY-MM-DD, id: {id}. The outreach it answers, or `outreach not found`.
    Their words, quoted short. The draft, or why none.
    State: the value handed on, `drafted` until the ok.
    ## Not a reply
    ## Sharpen with             one line per skeleton page, its wiki-link

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | campaign | reason` under `## STOP records` of [[.claude/skills/reply-handler/memory.md]]:

- `STOP: no replies`: the Mail tool returned none and nothing was pasted.
- `STOP: ambiguous campaign`: the name matches two campaign files, both named.
- `STOP: already handled`: every reply read is in an earlier replies file, which is named.

## References

- Memory, learnings and STOP records: [[.claude/skills/reply-handler/memory.md]]
- The mailbox vendor: [[.claude/tools/connections.md]]
- The objections, ranked: [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-library.md]]
- The answers: [[02-wiki/03-sales-enablement/01-context/02-scripts/objection-answers.md]]
- The types and the steps: [[02-wiki/03-sales-enablement/01-context/01-sales-process/objection-handling.md]]
- The rules every reply is written against: [[02-wiki/02-demand-generation/01-context/03-outbound/outreach-guidelines.md]]
- The Status values: [[02-wiki/04-revenue-operations/01-context/01-data-model/contact-record.md]]
- The answers to a question: [[02-wiki/01-product-marketing/01-context/01-messaging/faq.md]], [[02-wiki/03-sales-enablement/01-context/04-commercial/pricing.md]], [[02-wiki/03-sales-enablement/01-context/05-collaterals/proof-points.md]]
- The first pass and the counts: `.claude/skills/reply-handler/scripts/triage.py`
- The log it appends to, and approval against send: [[.claude/skills/outreach/SKILL.md]]
- The two stores it hands to: [[.claude/skills/sync/SKILL.md]]
- Where a new objection lands: [[06-learning/voice-of-the-market/README.md]]
