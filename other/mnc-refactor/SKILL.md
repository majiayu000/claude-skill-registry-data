---
name: mnc-refactor
description: 'Refactor safely in small steps with tests green after each one, one theme per pass, guided by the code graph. Use when code is hard to change, duplicated, or has cycles, never mixed into a feature change.'
---

# Refactor in small steps

> Department: **Review, release and memory** · Phase: `review` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Pick one theme: rename, extract, remove duplication, break a cycle, split a module.
2. Make sure tests cover the code you touch. If not, add characterization tests first (they pin current behaviour, right or wrong).
3. Use `mnc-code-graph impact <file>` to see who depends on it.
4. Change in small steps. Run the tests after each step. Commit each green step.
5. Do not change behaviour. If you find a bug, note it in `.mnc/backlog.md` and fix it in a separate change.
6. Record the theme and before/after graph numbers (cycles, fan-in) in `.mnc/evidence/review.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review review "refactor done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
