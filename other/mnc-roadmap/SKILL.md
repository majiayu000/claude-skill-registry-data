---
name: mnc-roadmap
description: 'Split a large goal into phases, each with a gate that a test or a recorded run proves, and keep .mnc/roadmap.md current. Use for multi-week work or when the user asks what comes next.'
---

# Plan the roadmap

> Department: **Strategy and product** · Phase: `plan` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the end goal in one sentence.
2. Split it into 3 to 7 phases. Put the parts everything else depends on first.
3. Give each phase:
   - what ships;
   - a gate: the test, command or recorded run that proves it is done;
   - what it depends on.
4. Save as `.mnc/roadmap.md` with a status per phase: not started, in progress, done (with the date and the evidence file).
5. At the end of each phase, update the file and run `mnc-retro`.

## Rules

- No phase without a gate.
- If a phase slips twice, split it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event strategy plan "roadmap updated"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
