---
name: mnc-subagents
description: 'Split work across subagents when the agent supports them: independent research, parallel reviews or separate files, each with its own brief and a merge step. Use for wide searches or independent parallel tasks, not for tightly coupled edits.'
---

# Use subagents

> Department: **Review, release and memory** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Check the work splits cleanly: independent searches, separate files, reviews from different angles. Tightly coupled edits stay in one agent.
2. Give each subagent a full brief: it does not see your conversation. Include goal, files, limits and the output format.
3. Ask for a short structured result (a table or a list), not a long story.
4. Merge: check results against each other; re-run anything two subagents disagree on.
5. Log one `mnc event` per subagent with its department.

## Rules

- A subagent never installs tools or makes changes the user has not approved.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review build "subagents merged"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
