---
name: mnc-retro
description: 'Run a short retro after a task or phase: what worked, what failed, which tools were used or unused (from the ledger), and what to change in memory, skills or the tool guide. Use at the end of a task or phase.'
---

# Retro

> Department: **Review, release and memory** · Phase: `learn` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Read `.mnc/events.jsonl` for this task and `mnc ledger --by department`.
2. Answer in a few lines each:
   - what worked (keep doing);
   - what failed or wasted time (stop doing);
   - which gate caught a real problem, and which gate only cost time;
   - which installed tools were used, and which were not used in 30 days.
3. Turn answers into changes:
   - lessons go to `.mnc/memory/do.md` or `dont.md` (`mnc-memory`);
   - repeated manual work goes to `mnc-skill-smith`;
   - unused tools: ask the user, then `mnc vendor remove <name>`;
   - a better tool found: propose a change to `tools/guide.md`.
4. Save to `.mnc/evidence/retro-<date>.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review learn "retro done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
