---
name: forecast
description: "Call the forecast for a period, deal by deal: commit, best case and pipeline per owner and in total, read from the CRM against the stages and forecast categories of the deal record, each deal's category checked against its last call and its next step, the deals at risk of slipping named with the reason and the source, and what changed since the previous forecast, every sum computed by script. Read-only on the CRM. Not for: the health of every open deal and its stage against the calendar (pipeline-review), moving a category or a close date in the CRM (sync/crm, on the owner's decision), the brief before one call (research/meeting-prep)."
when_to_use: "'fammi il forecast', 'qual e' il commit del trimestre?', 'commit e best case per questo mese', 'quali deal rischiano di slittare?', 'prepara il forecast per la call di lunedi', 'cosa e' cambiato dall'ultimo forecast?', 'forecast per owner', '/forecast'."
goal: "Commit and best case for the period, each number traced to its deals, and the deals likely to slip named before the forecast call."
outcome: "12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-forecast.md, or a STOP record in .claude/skills/forecast/memory.md"
inputs:
  required: [deals]
  recommended: [period, owner, previous-forecast, calendar-access, call-summaries]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, calendar, notetaker]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# forecast, the number for the period and the deals behind it

The deals of the period are read from the CRM, each category is checked against the evidence the brain holds, and the arithmetic is a script. The skill reports and never moves a category or a close date: those are the owner's.

## How it works

### Stop 0, memory, period, previous

1. Read [[.claude/skills/forecast/memory.md]]: its learnings patch the stops below, the category mapping of stop 1 included.
2. **The period**: the one the operator names, default the current calendar quarter, written as two absolute dates. **The owner**: default every owner.
3. **The previous forecast**: the newest `*-forecast.md` of the same period in the desk folder `03-pipeline/`. None: the run says it is the first and stop 4 runs without `--previous`.

### Stop 1, the definitions

Open [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]: the stage table (what puts a deal in each stage, what moves it out), the forecast categories with their probability and what a deal needs to sit there, and the slugs of stage, category, value, close date and owner. Then [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]], § What each event sets, for which event moves a deal.

- **Commit** is the category the page puts at the top. **Best case** adds every category between it and the lowest. **Pipeline** is every deal of the period. When the page's categories do not make this order plain, ask the operator once and write the answer under `## Learnings` of the memory, so it is not asked again.
- **The page still a skeleton**: use the stage and forecast values of its starting model, leave the weighted column `/` (a probability nobody wrote is never invented), mark the report `generic`, and close it on the line naming the page.

### Stop 2, the deals of the period

From the CRM, read-only: every open deal whose close date falls in the period, plus every open deal whose close date has already passed. Per deal: name, account, owner, stage, category, value, close date, the previous close date when the CRM keeps the field history, last activity. An export file the operator names stands in for the CRM.

Write `deals.csv` in a temporary folder outside the repository, with the columns the script declares.

- No CRM answer and no export: STOP `CRM unreachable`.
- No deal in the period: STOP `nothing in the period`, a reading of the pipeline and never an error.

### Stop 3, the evidence per deal

At most 30 deals read in depth, the largest by value first; the rest carry the script's flags only, and the report says how many.

- **Next step**: the next Calendar event with the deal's people. The deal record puts the next step in the calendar, so its date goes in the `next_step` column. Calendar unreachable: the column is empty and the report says `[UNAVAILABLE]`.
- **The last call**: the newest summary in `09-sources/call-summaries/` for the account, else the Notetaker's last meeting with those people. What it says against the category's requirement on the page: who decides, budget, timing, the next step both sides agreed.
- **The account since**: `history.md` and § State of the entity page under `03-entities/org/`, the `[decision]`, `[outcome]` and `[feedback]` rows dated after that call.

A category the evidence does not support goes under **Category not supported**: the deal, its category, what the page requires, what the evidence shows, the source. Nothing is moved.

### Stop 4, the arithmetic, by script

    python3 .claude/skills/forecast/scripts/forecast.py deals.csv --start <date> --end <date> \
      --commit "<categories>" --best "<categories>" [--prob "<category>=<p>,..."] \
      [--previous <the previous forecast file>]

It prints the totals per owner and in total (commit, best case, pipeline, weighted only when every category has a probability on the page), the deals table with the deterministic slip flags (overdue, no next step, next step after close, pushed, quiet), and what changed since the previous file. Every number of the report is copied from this output.

### Stop 5, at risk of slipping

A deal is at risk when the script flags it, or when stop 3 found a reason the script cannot see: a category not supported, a champion gone quiet or gone, a decision maker never met, a step the buyer's process still requires. Each risk carries its reason and its source, a call summary, a `history.md` row, a Calendar gap. A reading of ours is marked `[HYPOTHESIS]`. One line per deal, the owner's next action in it.

### Stop 6, the report

Write the file in Output. In chat, in the operator's language, at most eight lines: commit, best case, pipeline, the change since last time in one line, the three deals that decide the number, the path. When [[10-data/objectives.md]] holds a revenue key result for the period, add the gap to it; when it holds none, say nothing about a target.

## Output

Declared home: `12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-forecast.md`, beside the pipeline reviews. Dated, because the next run reads this one with `--previous`.

```markdown
---
status: emergent
scope: personal
description: "Forecast YYYY-MM-DD, <period>"
last-reviewed: YYYY-MM-DD
tags: [pipeline, report]
related: []
---

# Forecast, YYYY-MM-DD

**Period:** <start>, <end>. **Owner:** <all or one>. **Definitions:** deal record filled | generic. **Sources:** CRM, Calendar, call summaries, each answered or [UNAVAILABLE].

## Totals
<the script's table>

## Deals
<the script's table, kept whole: the next run parses it>

## At risk of slipping
| Deal | Owner | Reason | Source | Next action |

## Category not supported
| Deal | Category | The page requires | The evidence shows | Source |

## Changed since <previous file>
<the script's lines>

## Opened
<each file opened, the deals read in depth and the ones not, each source skipped and why>
```

A generic run ends on one line: `Sharper with: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]], the forecast categories and their probabilities.`

**Nothing reaches the CRM.** A category or a close date moves only on the owner's decision, through [[.claude/skills/sync/SKILL.md]], variant `crm`, in a run of its own.

**STOP record**, a dated row `YYYY-MM-DD | period | reason` under `## STOP records` of the memory, printed in chat too:

- `CRM unreachable`: no CRM answer and no export file.
- `nothing in the period`: no open deal closes in the period and none is overdue.

## References

- Memory, the category mapping and the STOP records: [[.claude/skills/forecast/memory.md]]
- The arithmetic: [[.claude/skills/forecast/scripts/forecast.py]]
- Stages, forecast categories and deal fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The events that move a deal: [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]]
- The account timeline and § State: [[03-entities/CLAUDE.md]]
- The revenue key result, when one exists: [[10-data/objectives.md]]
- The CRM, Calendar and Notetaker roles: [[.claude/tools/connections.md]]
- The one writer of the CRM: [[.claude/skills/sync/SKILL.md]]
- The health of every open deal, a different read: [[.claude/skills/pipeline-review/SKILL.md]]
