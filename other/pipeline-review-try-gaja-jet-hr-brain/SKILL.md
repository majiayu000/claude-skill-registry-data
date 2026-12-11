---
name: pipeline-review
description: "Read the open deals out of the CRM and report what the pipeline actually supports: every deal with its stage, the event its stage waits for and whether the calendar holds it, whether its call summaries and call-born learnings support the stage, with the line that shows it, the last activity, and the open loop on its account nobody closed. Grouped by forecast category when the team has one. The stages and the categories are read from the deal record, and when its tables are still empty the review runs generic, any meeting booked with the account, and says which page would sharpen it. Read-only on the CRM: it reports and never moves a stage. Not for: the forecast number of a period (forecast). Not for writing anything back to the CRM (sync/crm). Not for the brief before one booked call (research, variant meeting-prep). Not for the next move on one deal (next-move). Not for the fields and activities missing on records (crm-hygiene). Not for assigning a forecast category, which is the operator's judgment."
when_to_use: "'com'e' la pipeline', 'fammi una panoramica dei deal aperti', 'pipeline review', 'cosa ho aperto', 'quali deal sono fermi', 'mostrami i miei deal aperti', 'rivedi la pipeline', '/pipeline-review'. Fires on the weekly cadence declared in the desk RHYTHM.md, before a forecast conversation, and on demand on the whole pipeline or on one stage."
goal: "Say what the pipeline holds and which stages the calendar or the calls do not support."
outcome: "a chat report grouped by forecast category, with the two Stages-not-supported blocks and an Open-loops block, handed to save at 12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-review.md when the operator wants it kept. Or a STOP record in chat and in .claude/skills/pipeline-review/memory.md"
inputs:
  required: [crm-access-or-export]
  recommended: [calendar-access-or-export, owner, stage-filter]
tier: shared
validation: verifiable
status: draft
mcps_used: [crm, calendar]
feeds_into: [research/meeting-prep, forecast]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# pipeline-review, what the pipeline actually supports

A stage claims that something is next: a demo, a proposal call, a signature. This skill reads the pipeline and reports the gap between what each stage waits for and what the calendar holds, and between what each stage claims and what its calls show, so a stage stops being an opinion nobody checks.

## How it works

### Stop 0, memory, and the scope

Read [[.claude/skills/pipeline-review/memory.md]] first: its learnings patch the stops below. The scope is the whole pipeline unless the operator names an owner or a stage. A stage named that the CRM does not hold: `STOP: stage unknown`, the CRM's own stages listed.

### Stop 1, open the contract, and say whether it is filled

Read [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]], § The stages and § Forecast categories. Everything below is applied FROM that page and nothing about stages is written in this file.

- **The stage table filled**: each stage's row names what puts a deal there and what moves it out. The event that moves it out is what the calendar has to hold.
- **The stage table still holding its placeholder rows**: the review runs GENERIC. A deal is open when the CRM's own stage metadata does not mark it closed, and a stage is supported when the calendar holds any future meeting with someone at the account. The report opens with one line: the stage table of the deal record is empty, and filling it is what lets the review check each stage against the event it waits for.
- **The forecast table filled**: its categories, in its order. **Empty**: one group, `uncategorised`, or the CRM's own forecast values as it names them, with the same kind of line naming the page.

The starting model at the bottom of the deal record is a suggestion to the company, never a stage list this skill applies.

### Stop 2, pull the open deals

From the CRM, or from the export of the deals the operator hands over in its place, every deal whose stage is not closed, won or lost, as the stage table or the CRM's stage metadata says. Per deal, carry the account, the stage, the stage's own last change, the last activity of any kind, the forecast value when there is one, and the owner.

The CRM unreachable and no export handed over is `STOP: CRM unreachable`, because a partial pipeline read presented as a pipeline is worse than none. No open deal is `STOP: pipeline empty`, a legitimate reading of a real pipeline.

### Stop 3, check the stage against the calendar and the calls

Per deal, one lookup in the calendar, or in the export of it the operator hands over: does it hold the event its stage waits for, booked in the future, with someone at the account? A stage whose row names no booked event, the span after a proposal call for instance, is not checked and the report says so.

A deal whose calendar holds no matching future event goes into the Stages-not-supported-by-the-calendar block with the date its stage last moved. The skill reports it and never corrects it: moving a stage is a decision with an author.

Calendar unreachable is not a STOP. The column reports `[UNAVAILABLE]` and the rest of the review runs.

Then, per deal, its calls: the account's summaries in `09-sources/call-summaries/`, newest first, with their `subcase`, `## Next steps` and `## Outcome`, and the rows of `06-learning/` whose pointer back is the `source` of one of those summaries. The calls support the stage when a summary shows the event that puts a deal there, its row of the stage table, or in a generic run when the newest `subcase` is that stage or its next steps book it. They do not when no summary shows that event, or when a later line says the opposite: a decision pushed back, the budget gone, another way chosen. That deal goes into the Stages-not-supported-by-the-calls block with the line quoted and its path. An account with no call summary is not judged on its calls, and the audit trail counts it.

### Stop 4, read the open loops

For each account behind a deal, open `03-entities/org/{slug}/history.md` and find the `[action]` and `[decision]` rows whose named date has passed with no `[outcome]` after them, and the `Waiting for:` lines of § State on `{slug}.md`. That shape is what [[.claude/rules/knowledge-format.md]] section 7 calls a detectable open loop, and it is the half of the pipeline the CRM does not hold.

An account with no entity page is reported as such and never invented.

### Stop 5, compact

Four sources are assembled here, the CRM, the calendar, the calls and the entity pages, so the brief is distilled before the report is built: one line per deal carrying only what the report prints. The audit trail names how many deals were read, how many accounts resolved to an entity page, how many had no call summary, and what the calendar could not answer.

### Stop 6, report

Grouped by forecast category in the order the deal record gives them, or the one `uncategorised` group. A deal the operator has never categorised prints under `uncategorised` rather than being placed by this skill.

Three blocks close the report, and they are the reason to run it: **Stages not supported by the calendar**, **Stages not supported by the calls**, and **Open loops past their date**. Each finding names the route a person takes to act on it, `sync/crm` for a CRM change. A generic run ends on the line naming the page that would sharpen it.

## Output

Declared home: a chat report. Nothing is written by default, in the same shape as [[.claude/skills/query/SKILL.md]], because a pipeline read is acted on rather than filed. On an explicit request to keep it, the handoff is `save` with the default home `12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-review.md`.

**Nothing reaches the CRM.** A finding in this report becomes a CRM change only through `sync/crm`, invoked separately, on a payload a person approved.

**STOP records**, in chat and as a dated row `YYYY-MM-DD | scope | reason` under `## STOP records` of [[.claude/skills/pipeline-review/memory.md]]:

- `STOP: CRM unreachable` when the connector does not answer. Names what failed, reports nothing else.
- `STOP: pipeline empty` when no deal is open. A legitimate reading, not an error.
- `STOP: stage unknown` when the operator names a stage the CRM does not hold.

## References

- The stages, what moves a deal between them, and the forecast categories: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The account page, its State and its typed timeline: [[03-entities/CLAUDE.md]]
- The calls of a deal, and the stage each was held at: [[09-sources/CLAUDE.md]]
- The lessons born on those calls: [[06-learning/CLAUDE.md]]
- The open-loop shape and the absolute-date rule behind it: [[.claude/rules/knowledge-format.md]]
- The CRM and Calendar roles: [[.claude/tools/connections.md]]
- The only skill that writes the CRM: [[.claude/skills/sync/SKILL.md]]
- The chat-report shape and the save handoff: [[.claude/skills/query/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/pipeline-review/memory.md]]
