---
name: one-to-one-prep
description: "Prepare a sales manager's 1:1 with one rep: the rep's open deals read from the CRM, what moved on each since the last 1:1, the rep's call reviews, activity, wins and losses in that window, then an agenda of three topics, two coaching points each carrying its evidence, and the deals to discuss. Writes the prep on the manager's desk and carries forward what was agreed at the last 1:1. Not for: coaching one call (call-review), the pipeline of the whole team (pipeline-review), the next move on one deal (next-move), the forecast of the quarter (forecast)."
when_to_use: "'preparami l'1:1 con X', 'prep del one to one con X', 'cosa discuto con X nel one to one', 'agenda del 1:1 con X', 'come sta andando X? preparami il 1:1', 'su cosa faccio coaching a X questa settimana', '/one-to-one-prep'. Fires before the weekly or fortnightly 1:1 of a sales manager with one rep. Not a trigger: 'rivedi la call di X' (call-review), 'facciamo la pipeline review' (pipeline-review)."
goal: "The manager walks into the 1:1 with the rep's deals, what moved, and two coaching points the rep can check, because each carries its evidence."
outcome: "12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-one-to-one-{rep-slug}.md, dated with the 1:1, or a STOP record in .claude/skills/one-to-one-prep/memory.md"
inputs:
  required: [rep]
  recommended: [one-to-one-date, crm-export]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [crm, calendar, notetaker]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# one-to-one-prep, one rep, one 1:1

One rep in, one prep out. Every coaching point carries the record that shows it, so the 1:1 discusses what happened and not an impression of it.

## How it works

### Stop 0, memory and the rep

- Read [[.claude/skills/one-to-one-prep/memory.md]] first.
- **The rep**: a person page in `03-entities/people/team/`, and the owner of the same name in the CRM. The 1:1 date is the one given, else the next 1:1 in the Calendar, else today.
- **No rep named**: `STOP: no rep`. Two people answer to the name: `STOP: ambiguous rep`, naming both. A name that is not on the team, such as a buyer's contact: `STOP: not on the team`.

### Stop 1, the window and the records inside it

Run `python3 .claude/skills/one-to-one-prep/scripts/rep-window.py --rep <rep-slug> --date <YYYY-MM-DD>`, adding `--deals <export.csv>` when the deals come as a file.

- **The window** runs from the day after the last `{YYYY-MM-DD}-one-to-one-{rep-slug}.md` on the desk to the 1:1; with none, the default days the script prints. It exits 2 when this prep already exists: show it, `STOP: duplicate`.
- **The call reviews** of the rep inside the window, the files `call-review` wrote, by their `Seller:` line.
- **The deals**: from the CRM, the rep's deals with stage, value, close date, last activity and stage change. Write them to a CSV in the columns the script reads and pass it as `--deals`, or pass the export the operator gave. The stage names that mean won and lost come from The stages of [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]] as `--won` and `--lost`; a page still a skeleton leaves the script's default rule, which it prints. With no CRM and no export, the deals are `[UNAVAILABLE]` and the prep says so.
- **The activity**: the rep's calls, emails and meetings in the window as the CRM counts them, and the meetings held in the Calendar. The calls the Notetaker recorded with no review yet are listed as such.

### Stop 2, the last 1:1 and the deals' own records

- The section Agreed this time of the last 1:1 file, each item marked done or open from the records of stop 1.
- For each deal the script flagged, its account's State in `03-entities/org/{slug}/{slug}.md` and its last call summary, for what the record says the next step is.
- Wins and losses: the lost reason from the CRM, and the episode in `06-learning/win-loss/` when one exists.

### Stop 3, compact into a brief

Four sources are open, so the agenda is written from a brief of the rep's window: deals by flag, the letters that failed their exit test in each call review, the habits those reviews named, the items carried from the last 1:1. Log what was opened and what was missing.

### Stop 4, the method the points rest on

Open one section of each, for the gaps the brief shows:

- [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]], The exit test, for a letter that keeps failing.
- [[02-wiki/03-sales-enablement/01-context/01-sales-process/multithreading.md]], for a deal on one contact.
- [[02-wiki/03-sales-enablement/01-context/01-sales-process/posture.md]], the Anti-rules, for a deal chased without a next step owned by the buyer.

A page still a skeleton: the point rests on the records alone, and the prep names the page.

### Stop 5, the agenda, the points, the deals

- **Three topics**, in this order: the deal with most at stake that moved or stalled; the pattern across the call reviews; what was agreed last time and is still open. Fewer records, fewer topics, never a filler.
- **Two coaching points**, each a pattern seen in two records or more, with each record cited: the call review and its timestamp, the deal and its date. One record is an observation, written under the deal, never as a point.
- **The deals to discuss**: the open deals the script flagged, each with what moved, the gap and one question for the rep.

### Stop 6, write and report

Write the outcome file, then say in chat the path, the three topics and the two points in one line each.

## Output

`12-workspace/01-workstreams/gtm/03-pipeline/{YYYY-MM-DD}-one-to-one-{rep-slug}.md`, beside the pipeline review of the same desk:

    ---
    status: emergent
    scope: personal
    description: "1:1 with {Rep}, YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [sales, pipeline]
    related: []
    ---

    # 1:1, {Rep}, YYYY-MM-DD
    Window: the line the script printed.

    ## Agenda
    ## Coaching points
    ## Deals to discuss
    | Deal | Stage | What moved since the last 1:1 | The gap | Question for the rep |
    ## The window in numbers
    open, moved, won, lost, silent, activity, calls reviewed and not reviewed
    ## Agreed last time
    ## Agreed this time
    left empty for the manager to fill during the 1:1; the next prep reads it
    ## Provenance
    the records read, the pages opened, what was [UNAVAILABLE]

**STOP record**, in chat and as a dated row `YYYY-MM-DD | rep | reason` under `## STOP records` of [[.claude/skills/one-to-one-prep/memory.md]]:

- `no rep`: no rep named.
- `ambiguous rep`: two people answer to the name.
- `not on the team`: the name is not a page in `03-entities/people/team/`.
- `duplicate`: the prep for this rep and this date exists.
- `no records`: no deal, no call review and no activity could be read for the rep in the window.

## References

- The window, the call reviews and the deals sorted by script: [scripts/rep-window.py](scripts/rep-window.py)
- The stages and the lost reasons: [[02-wiki/04-revenue-operations/01-context/01-data-model/deal-record.md]]
- The exit test per letter: [[02-wiki/03-sales-enablement/01-context/01-sales-process/qualification.md]]
- One contact is one point of failure: [[02-wiki/03-sales-enablement/01-context/01-sales-process/multithreading.md]]
- The anti-rules: [[02-wiki/03-sales-enablement/01-context/01-sales-process/posture.md]]
- The reviews it reads: [[.claude/skills/call-review/SKILL.md]]
- The CRM, Calendar and Notetaker roles: [[.claude/tools/connections.md]]
- Memory, learnings and STOP records: [[.claude/skills/one-to-one-prep/memory.md]]
