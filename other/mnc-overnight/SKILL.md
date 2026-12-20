---
name: mnc-overnight
description: 'Prepare a long unattended run: a tight brief, safe limits (no deploys, no installs, no pushes to main), a progress file and a morning report. Use when the user wants work done while away.'
---

# Overnight run

> Department: **Review, release and memory** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the brief with `mnc-brief` and make every done-when item checkable by a command.
2. Set hard limits in the brief:
   - work on a branch, never push to main;
   - no installs, no deploys, no paid API calls beyond a stated budget;
   - no deleting data.
3. Use `mnc-persistent` for the loop and keep `.mnc/progress.md` current.
4. In the morning report (`.mnc/evidence/overnight-<date>.md`): what is done with proof, what failed and why, what needs a decision, and the exact commands to review the work.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review build "overnight report"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
