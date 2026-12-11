---
name: renewal-radar
description: "Scan the customer base for the renewals in a window (asked, default 90 days) and the ones at risk: each contract's end date, value and notice period from the CRM per the data model, else from the customer's charter in 04-customers/, the risk signals read with their source (recent calls, a champion who left, silence, open blockers in the delivery report, usage and tickets when connected), the owner and the owner's next action, ordered by date, the contracts past their end date with no renewal recorded listed apart, the dates and counts by script. Read-only. Not for: one customer at risk and its save plan (churn-prevent), new-business deals and the number for the period (forecast, pipeline-review), writing the CRM (sync/crm)."
when_to_use: "'quali rinnovi ho nei prossimi 90 giorni?', 'renewal radar', 'chi rinnova questo trimestre?', 'quali clienti sono a rischio?', 'scadenze dei contratti dei clienti', 'rinnovi a rischio', 'chi devo chiamare prima del rinnovo?', '/renewal-radar'."
goal: "Every renewal in the window seen in time, with its risk and its source, and one next action per owner."
outcome: "12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-renewal-radar.md, or a STOP record in .claude/skills/renewal-radar/memory.md"
inputs:
  required: [customer-base]
  recommended: [window, owner, crm-access, call-summaries, customer-folders]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, notetaker, enrichment-provider]
feeds_into: [churn-prevent]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# renewal-radar, the renewals in the window and the ones at risk

The whole base is scanned, the dates are computed by script, and every risk names the source that shows it. The skill reads and reports; a customer at high risk goes to `churn-prevent`.

## How it works

### Stop 0, memory and the window

1. Read [[.claude/skills/renewal-radar/memory.md]]: its learnings patch the stops below.
2. **Ask the window** when the request names none, proposing 90 days from today; no answer keeps 90. **The owner**: default every owner.
3. The newest `*-renewal-radar.md` in the desk folder `03-pipeline/`: a customer it already flagged keeps its first flag date in this report.

### Stop 1, where the dates live and what counts as risk

- [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]] and [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]: the status value that marks a customer, and the field that holds the contract end or the renewal date, its value and its owner. [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]] when renewals run as deals in a pipeline of their own: the renewal deal's close date is the end date.
- No field named on those pages: the end date, the value and the notice period come from each customer's `governance/charter.md`, per [[04-customers/CLAUDE.md]] and [[04-customers/_TEMPLATE/README.md]].
- **The renewal and health pages**: `renewal.md` in `02-wiki/05-customer-success/01-context/03-renewal/` (when the conversation opens) and `churn-signals.md` in `02-wiki/05-customer-success/01-context/02-health/` (what precedes a loss, which signal is decisive). Each folder's README, [[02-wiki/05-customer-success/01-context/03-renewal/README.md]] and [[02-wiki/05-customer-success/01-context/02-health/README.md]], says whether the page exists yet.
- **Those pages still empty**: the radar reads the default signals of stop 3, opens the renewal conversation by the notice date, marks the report `generic`, and ends on the line naming the two pages.

### Stop 2, the customer base

The CRM companies whose status is the customer value, read-only, and every folder of `04-customers/` but `_TEMPLATE`. Per customer: slug, name, owner, value, end date, notice period in days, the date of the last touch (the CRM's computed last interaction, else the newest dated row of the entity `history.md`). Write `customers.csv` in a temporary folder outside the repository.

- A customer in the CRM with no folder, or a folder with no CRM customer, is listed under **Mismatches** and kept in the scan.
- Neither a CRM answer nor a customer folder: STOP `no customer base`.

### Stop 3, the risk signals, with their source

For each customer whose end date falls in the window, at most 25 read in depth, the soonest first:

| Signal | Where it is read |
|---|---|
| a statement of doubt, a budget cut, a competitor named, a reorganisation | the call summaries of the last 90 days in `09-sources/call-summaries/` for the account, else the Notetaker |
| a champion or sponsor who left | `org-chart.md` and the `[signal]` rows of the entity page, the Enrichment provider's job change when connected |
| silence | the last touch, counted by the script against 45 days, or the threshold the churn-signals page sets |
| delivery blocked | `management/latest.md` of the customer folder, its blockers and `## Open`, and the `[deviation]` rows of its `history.md` |
| usage down, tickets up | the product and support tools when [[.claude/tools/connections.md]] lists them, else `[UNAVAILABLE]` |

Each signal found goes into `signals.csv`: customer, signal, date, source (a path or a record id), and `decisive` when the churn-signals page names it so. A reading of ours is marked `[HYPOTHESIS]`, never counted as a signal.

### Stop 4, the radar, by script

    python3 .claude/skills/renewal-radar/scripts/renewals.py customers.csv --days <window> --signals signals.csv

It keeps the renewals ending in the window, in date order, with the days left, the notice deadline (flagged when passed), the days since the last touch, the signals counted, and the risk: `high` with two signals or one decisive, `watch` with one, `clear` with none. Then the contracts whose end date has passed, in their own group, **past end date, no renewal recorded**, with the days past and the last touch: a recorded renewal carries the new end date, so a past one is an account at risk. Then the customers with no end date. Every date and count of the report is copied from this output.

### Stop 5, the owner's next action

One line per renewal, for its owner, dated:

- `high`: run `churn-prevent` on this customer before the notice deadline.
- `watch`: the action the signal calls for, a call with the sponsor, the blocker closed, a new champion named, with the date it is due by.
- `clear`: open the renewal conversation when the renewal page says, by default before the notice deadline.

No message is drafted and nothing is written to the CRM or the customer folders.

### Stop 6, the report

Write the file in Output. In chat, in the operator's language, at most eight lines: how many renewals and their value, how much at high risk, how many past their end date with no renewal recorded, the three that need a move this week, the path.

## Output

Declared home: `12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-renewal-radar.md`. A renewal is revenue read on a cadence, like the forecast and the pipeline review beside it. A scan of the whole base has no home in `04-customers/`, one folder per customer and nothing at its root, nor in the customer success wiki, which holds method pages and no dated reports.

```markdown
---
status: emergent
scope: personal
description: "Renewal radar YYYY-MM-DD, next N days"
last-reviewed: YYYY-MM-DD
tags: [customer-success, report]
related: []
---

# Renewal radar, YYYY-MM-DD

**Window:** <today> plus N days. **Definitions:** renewal and health pages filled | generic. **Sources:** CRM, customer folders, call summaries, product and support tools, each answered or [UNAVAILABLE].

## Renewals in the window
<the script's table>

## Past end date, no renewal recorded
<the script's table>

## Signals
| Customer | Signal | Date | Source |

## Next actions
| Customer | Owner | Action | Due by |

## End date unknown
<the script's table, each with where the date should be written>

## Mismatches
| Customer | In the CRM | In 04-customers/ |

## Opened
<each file opened, the customers read in depth and the ones not, each source skipped and why>
```

A generic run ends on one line: `Sharper with: churn-signals.md and renewal.md in 02-wiki/05-customer-success/01-context/`.

**STOP record**, a dated row `YYYY-MM-DD | window | reason` under `## STOP records` of the memory, printed in chat too:

- `no customer base`: no CRM answer and no folder in `04-customers/`.
- `nothing in the window`: no renewal ends in the window; the contracts past their end date and the customers with no end date are still listed.

## References

- Memory, learnings and STOP records: [[.claude/skills/renewal-radar/memory.md]]
- The dates and counts: [[.claude/skills/renewal-radar/scripts/renewals.py]]
- The objects and the conventions: [[02-wiki/04-revenue-operations/01-context/01-data-model/data-model.md]]
- The customer status and the contract fields: [[02-wiki/04-revenue-operations/01-context/01-data-model/company-record.md]]
- A renewal run as a deal: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The customer folders and the charter: [[04-customers/CLAUDE.md]], [[04-customers/_TEMPLATE/README.md]]
- What customer success holds: [[02-wiki/05-customer-success/README.md]]
- The renewal page, when written: [[02-wiki/05-customer-success/01-context/03-renewal/README.md]]
- The churn signals page, when written: [[02-wiki/05-customer-success/01-context/02-health/README.md]]
- Entity pages, org chart and timeline: [[03-entities/CLAUDE.md]]
- The tools by role: [[.claude/tools/connections.md]]
- One customer at risk: the skill `churn-prevent`
