---
name: mnc-evals
description: 'Prove a skill, rule or installed tool helps: test that skills open when they should and stay closed otherwise, and replay past tasks with and without a change. Use after adding or changing a skill, rule or tool, and in mnc-retro.'
---

# Evals for skills, rules and tools

> Department: **Evals lab** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Trigger tests: for each skill, write 3 prompts that should open it and 3 nearby prompts that should not. Save them in `evals/triggers/<skill>.jsonl` as `{"prompt": "...", "expect": true}`.
2. Run each prompt in a fresh session of each agent you support, and record whether the skill opened.
3. Outcome tests: pick 3 to 5 past tasks from `.mnc/events.jsonl`. Replay each with and without the change. Score: did it pass the proof command, how many turns, how many tool errors.
4. Write `.mnc/evidence/evals.md` with a table per model.
5. Decide: keep, change or remove. A tool that never helps goes to `mnc-retro` for removal.

## Rules

- Same task, same model, same settings for both arms.
- Small samples mislead. Say how many runs each number comes from.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event evals test "evals run"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
