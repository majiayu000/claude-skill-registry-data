---
name: mnc-decision-record
description: 'Write a short architecture decision record (ADR) for any choice that is hard to undo: the context, the options, the choice and what was rejected. Use when picking a database, framework, API style, vendor or a breaking change.'
---

# Record a decision

> Department: **Strategy and product** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

The next person, or the next session, needs to know why, not just what.

## Procedure

1. Number the record and save it as `docs/decisions/NNNN-<slug>.md` (or `.mnc/decisions/` if the repo has no docs folder).
2. Use this template:
   ```md
   # NNNN. <decision>
   Date: <YYYY-MM-DD>  Status: accepted | superseded by NNNN

   ## Context
   <the forces: constraints, numbers, deadlines>

   ## Options
   1. <option> - pros / cons
   2. <option> - pros / cons

   ## Decision
   <what we chose and the main reason>

   ## Consequences
   <what gets easier, what gets harder, what we must watch>
   ```
3. Tell the user the decision and the strongest rejected option, so they can disagree.

## Rules

- One decision per record. Never edit an accepted record; supersede it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event strategy design "decision recorded"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
