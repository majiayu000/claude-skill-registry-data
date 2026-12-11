---
name: process-call
description: "Process a call transcript end to end. Resolve the type and the subcase, open the ONE cell that governs that pair, reload the prior thread, extract what that cell declares, write the dated summary to 09-sources/call-summaries/, and walk only the output legs the cell turns on: the entity through sync/entity, the CRM through sync/crm, the content seeds, the gated proposals. One call per run, and it writes no learning: the objections, the buyer's words, the alternatives and the feature requests of the week's calls are mined once a week by call-mining. Not for: material that is not a call (ingest), questions about what the brain already knows (query), content already drafted in this chat (save), a pre-call brief (research, variant meeting-prep), the emails after the call (recap), a win-loss read on a closed deal (win-loss), a back catalogue of recordings (call-mining)."
when_to_use: "'processa questa call', 'process this call', 'ho fatto una call con X', 'logga la call con X', 'processa questa call di discovery / con il cliente / interna / con un investitore / con un advisor / di networking / di hiring / con un fornitore / di ricerca', 'aggiorna l'account dopo il meeting', 'riassumi questo meeting', '/process-call'. Fires after any conversation that left a transcript or notes: a transcript pasted, a Notetaker id or link, or raw meeting notes."
goal: "Turn one conversation into a summary somebody can act on, plus the writes its cell declares."
outcome: "09-sources/call-summaries/{YYYY-MM}/YYYY-MM-DD-{type}-{slug}.md, plus the propagation bundle of stop 6. Or a STOP record in chat and in .claude/skills/process-call/memory.md"
inputs:
  required: [transcript]
  recommended: [call-type, subcase, subject-slug, meeting-date, prior-summary, crm-record]
tier: shared
validation: verifiable
status: active
mcps_used: [crm, notetaker]
feeds_into: [sync/entity, sync/crm, update/memory, update/seed, slack]
version: 4
last_updated: 2026-11-22
model: sonnet
---

# process-call

One skill for every call. Two things are resolved first and everything downstream reads off them: the **type** and the **subcase**. Together they name one CELL, a section of one variant file, and that section declares what to extract, which blocks the summary carries and which output legs fire. Nothing is universal except the spine: no verdict on every call, no pitch score on every call, no CRM write on every call.

## How it works

### Stop 0, memory, the input and the type

Read [[.claude/skills/process-call/memory.md]] first: its learnings patch the stops below.

**The input.** A pasted transcript, raw notes, or a Notetaker id or link read through the Notetaker role of [[.claude/tools/connections.md]]. One call per run: two transcripts pasted together are two runs. No transcript and no notes, or a Notetaker record with zero sentences: `STOP: no transcript`, the gap named, nothing written.

**The type.** The identity of the counterpart decides, never the topic: a signed client talking product is `client`.

| Variant | How to identify | File |
|---|---|---|
| `prospect` | external org with a deal record, evaluating us | [[.claude/skills/process-call/variants/prospect.md]] |
| `client` | signed account | [[.claude/skills/process-call/variants/client.md]] |
| `internal` | team only, no counterpart | [[.claude/skills/process-call/variants/internal.md]] |
| `investor` | fund, angel, accelerator partner | [[.claude/skills/process-call/variants/investor.md]] |
| `advisor` | advisor or candidate advisor, JUDGING our work | [[.claude/skills/process-call/variants/advisor.md]] |
| `networking` | connector, ecosystem contact, no deal record | [[.claude/skills/process-call/variants/networking.md]] |
| `hiring` | candidate for a role | [[.claude/skills/process-call/variants/hiring.md]] |
| `vendor` | supplier selling TO us | [[.claude/skills/process-call/variants/vendor.md]] |
| `research` | ECP interview, no account and no deal | [[.claude/skills/process-call/variants/research.md]] |

Several rows fit: the counterpart's PRIMARY relationship decides. An advisor DOING our work in the room is `internal`. Say in `## Provenance` which rows were rejected and why. Never split one call across two types. Open only the file of the type resolved.

Type not resolvable from the transcript or the operator's words: `STOP: type unresolved`, ask the operator, write nothing.

**The subcase.** Read the cell list of the type and its selection test, choose one. A subcase the room does not resolve is an OMITTED key plus a line in `## Provenance`, never a guess.

### Stop 1, reload the prior thread

**Run the lookback FIRST, always.** Paste its line into `## Provenance` unchanged, INCLUDING a zero.

    python3 .claude/skills/process-call/scripts/lookback.py --date <YYYY-MM-DD> --source <source id> <account-slug> "<counterpart name>"

First contact is an OUTPUT of this search, never a reason to skip it.

**`--date` is the call's own date and `--source` its source id, and neither is optional.** The script exits 2 when a summary of that day already names this call: `STOP: duplicate call`. Open the existing summary, extend it where this run knows more, and never write a second file. A same-day summary whose `source:` names another id is a second call with the same counterpart, and the script reports it without blocking.

Then open, stopping as soon as the picture is coherent: the entity page `03-entities/org/{slug}/{slug}.md` and its `history.md`, the summaries the lookback named, most recent first, and for `prospect`, `client` and `investor` the CRM record. What was said in the call UPDATES prior research.

**Read the folder again immediately before writing.** Parallel runs move the archive.

### Stop 2, compact before extracting

Three or more sources are now open. Distill them into a brief scoped to THIS call: participants with real roles, what the call was for, open loops, contradictions to test. Every later stop works from the brief. Log what was opened and what was skipped.

### Stop 3, extract, one cell

Open ONLY the section of the resolved subcase, never a second cell. The cell declares its fields, its blocks and its legs, and this file never restates them.

Three blocks are shared and open only when a cell declares them: [[.claude/skills/process-call/schemas/pitch-response.md]], [[.claude/skills/process-call/schemas/market-read.md]] and [[.claude/skills/process-call/schemas/referrals.md]], the last declared by every cell of every type.

**Every extraction carries a verbatim quote, never paraphrased inside the quote marks.** Read [[.claude/skills/process-call/worked-examples/quality-bar.md]] before quoting anything. Named garbles are one line in `## Provenance`.

### Stop 4, write the summary

The primary output, spine in `## Output`. A summary, never the transcript. Strip personal contact details, ID and financial data before the write; the business identity of a counterpart stays.

### Stop 5, propagate

Every leg below is a call to a doer or a declared append, and this skill carries none of their routing. The cell says which legs fire.

| Leg | Home | Doer | Gate |
|---|---|---|---|
| Entity page, typed rows, State | `03-entities/` | [[.claude/skills/sync/SKILL.md]] | every subject that passes notability. On `internal` a FAN-OUT, N subjects N writes |
| CRM record and stage | the CRM | [[.claude/skills/sync/SKILL.md]] | only the cells that declare it. A good conversation is never a stage move |
| Company decision | `07-memory/decisions/` | [[.claude/skills/update/SKILL.md]] | decisive only, surfaced in chat for approval before the write |
| Company memory | [[07-memory/MEMORY.md]] | [[.claude/skills/update/SKILL.md]] | an open strategic question the room could not answer. Same gate |
| Knowledge proposal | `08-inbox/knowledge/` | this skill | decisive only, same gate. Most calls yield zero |
| Referral | `03-entities/`, org and person | [[.claude/skills/sync/SKILL.md]] | only at `introduction-offered` or `name-usable`, plus an `[outcome]` row on the referrer. `mentioned` stays in the summary |
| Content seed | `12-workspace/05-inbox/{YYYY-MM}-seeds.md` | [[.claude/skills/update/SKILL.md]] | **at most two.** This skill hands the material over |
| Event line, catalog | [[log.md]], [[index.md]] | this skill | same bundle as the summary |
| Slack update | the team channel `slack` resolves | [[.claude/skills/slack/SKILL.md]], shape THE CALL | every call, after the operator's ok on the text. What moved, what is owed and by whom, the one quote worth keeping. Never the summary itself |

**`{YYYY-MM}` on a seed file is the month of the CALL, never the month you are processing it in.**

**The learnings of a call are not a leg.** The objections, the buyer's words, the buying triggers, the alternatives named and the feature requests stay in the summary's fields, and [[.claude/skills/call-mining/SKILL.md]] reads the week's calls once a week and writes them to `06-learning/`, so each kind has one writer.

**The operator todo list is NOT a leg.** An action owed by us stays in `## Actions`, and the next lookback picks it up as an open loop.

**Three legs need a human before the write**: company decision, company memory and knowledge proposal. Detect them, present them in chat with the proposed text, write on approval.

### Stop 6, close the bundle

The [[log.md]] event line and the [[index.md]] catalog entry ship in the SAME write as the summary. Then report in chat: what was written, what was skipped and why.

## Output

Primary: `09-sources/call-summaries/{YYYY-MM}/YYYY-MM-DD-{type}-{slug}.md`, named per [[09-sources/CLAUDE.md]]. English, target **1800 to 2200 words**.

    ---
    status: emergent
    scope: company
    description: "<type> call with <subject>, <what moved>"
    last-reviewed: YYYY-MM-DD
    tags: [call-summary]
    related: []
    type: prospect|client|internal|investor|advisor|networking|hiring|vendor|research
    subcase: <a value from the cell list of this type>
    schema-version: 2
    date: YYYY-MM-DD
    participants: [Name (Role), Name (Role)]
    account: <org slug>                     # prospect and client only
    source: <notetaker>:<transcript id>     # the Notetaker vendor of connections.md
    pitch-verdict: perceived|partial|missed # only when the cell opened the scorecard
    pitch-stake: high|medium|none           # travels with the verdict or neither is written
    ---

**One key for the second axis, `subcase`.** On `prospect` its values ARE the CRM deal stages, read from the stage table of [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]].

**The spine, in this order.** A section carries `/` when the cell declared it and found nothing, and does not print at all when the cell did not declare it.

| Section | What it holds |
|---|---|
| `# H1` | one line: what happened and what moved |
| `## Framing` | 4 to 6 lines. Who they are, why this call, what it was for. **No duration, no transcript id, no notetaker forensics** |
| `## Open loops` | only when the lookback found commitments. State per loop, no adjectives. Does not print on a first contact |
| `## What happened` | the substance. What to look for is the cell's job |
| `## Decisions` | only what was actually resolved |
| `## Actions` | owner and date, ours and theirs kept apart |
| `## Quotes` | verbatim |
| **cell blocks** | the variable part, in the order the cell lists them |
| `## Next steps` | what has to happen |
| `## Provenance` | the machine footer, one line per item: source id, duration, the lookback line, named garbles, declared gaps, each leg not walked |

Every leg not walked gets one line `leg . reason` in `## Provenance` and in the chat report.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | subject | reason` under `## STOP records` of [[.claude/skills/process-call/memory.md]]. Each one writes no summary:

- `STOP: no transcript`: no transcript, no notes, or an empty Notetaker record.
- `STOP: type unresolved`: the counterpart fits no type, or two with no primary relationship to decide.
- `STOP: duplicate call`: the lookback found this call already summarised. The existing file is extended, never doubled.

## References

- The quality bar, read before every run: [[.claude/skills/process-call/worked-examples/quality-bar.md]]
- What real runs taught, and the STOP records: [[.claude/skills/process-call/memory.md]]
- The stop 1 lookback, unconditional, reports zero and REFUSES a duplicate of this call: [[.claude/skills/process-call/scripts/lookback.py]]
- Cell schema, sales: [[.claude/skills/process-call/variants/prospect.md]]
- Cell schema, delivery: [[.claude/skills/process-call/variants/client.md]]
- Cell schema, the team and the fan-out contract: [[.claude/skills/process-call/variants/internal.md]]
- Cell schema, the raise: [[.claude/skills/process-call/variants/investor.md]]
- Cell schema, advisors and the boundary against internal: [[.claude/skills/process-call/variants/advisor.md]]
- Cell schema, the network: [[.claude/skills/process-call/variants/networking.md]]
- Cell schema, candidates: [[.claude/skills/process-call/variants/hiring.md]]
- Cell schema, suppliers: [[.claude/skills/process-call/variants/vendor.md]]
- Cell schema, ECP interviews: [[.claude/skills/process-call/variants/research.md]]
- Shared block, the pitch scorecard: [[.claude/skills/process-call/schemas/pitch-response.md]]
- Shared block, the competitive alternative: [[.claude/skills/process-call/schemas/market-read.md]]
- Shared block, who the call hands us to work next: [[.claude/skills/process-call/schemas/referrals.md]]
- The Notetaker and CRM roles: [[.claude/tools/connections.md]]
- The prior thread, the account page: [[03-entities/CLAUDE.md]]
- The deal stages the prospect subcase takes: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The entity and CRM legs, one doer for every write into either store: [[.claude/skills/sync/SKILL.md]]
- The memory and seed legs: [[.claude/skills/update/SKILL.md]]
- The Slack leg: [[.claude/skills/slack/SKILL.md]]
- The weekly run that writes the learnings of the calls: [[.claude/skills/call-mining/SKILL.md]]
- Evidence contract and naming of summaries: [[09-sources/CLAUDE.md]]
- Typed proposal row and lifecycle: [[08-inbox/CLAUDE.md]]
