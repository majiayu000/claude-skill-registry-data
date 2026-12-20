---
name: mnc-learn
description: 'Run a time-boxed spike to learn an unfamiliar tool or library on a scratch branch, and explain what was learned to the user. Use when the team has not used a tool before, or the user is in teach mode.'
---

# Learn by spiking

> Department: **Research and learning** · Phase: `research` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the question the spike must answer and a time box (for example 30 minutes of agent time).
2. Create a scratch branch: `git switch -c spike/<topic>`.
3. Build the smallest thing that answers the question. No tests, no polish.
4. Write `.mnc/evidence/spike-<topic>.md`: the answer, what surprised you, what it means for the design, and the commands that worked.
5. Delete the branch or keep it unmerged. Spike code never goes to main.
6. If `.mnc/memory/user.md` says `teach`, add a three-line explanation for the user: what the tool is, the one idea that makes it click, and when not to use it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event research research "spike done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
