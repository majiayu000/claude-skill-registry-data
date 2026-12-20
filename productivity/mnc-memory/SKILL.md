---
name: mnc-memory
description: 'Keep the workspace memory short and true: what to do, what not to do, decisions and the user''s working style, in .mnc/memory/. Use at the end of a task, when the user corrects you, or when a lesson repeats.'
---

# Workspace memory

> Department: **Review, release and memory** · Phase: `learn` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

Memory lives in `.mnc/memory/` in the repo, so every agent and every session reads the same lessons.

| File | Holds |
|---|---|
| `do.md` | things that work here, with the tool or command ("use pnpm, not npm") |
| `dont.md` | things that failed here and why ("do not mock the DB: migrations broke prod in March") |
| `decisions.md` | choices made and who made them, with the date |
| `user.md` | how this user likes to work: mode, explanation level (quiet, normal, teach), review style |

## Procedure

1. At the start of a task, read all four files.
2. When the user corrects you, add the rule in their words to `do.md` or `dont.md` the same turn.
3. When a lesson repeats twice, add it, with the evidence file that shows it.
4. Each file stays under about 60 lines. Merge or delete stale lines. Date every line.
5. Never store secrets, personal data, or guesses about the user's personality. `user.md` holds working preferences they stated or showed, nothing else.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review learn "memory updated"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
