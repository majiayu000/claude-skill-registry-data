---
name: mnc-tdd
description: 'Work test-first: write a failing test for the next behaviour, make it pass with the smallest change, then refactor. Use for bug fixes (always) and for logic-heavy features.'
---

# Test first

> Department: **QA and test factory** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write one failing test for the next behaviour, or for the bug as reported.
2. Run it and see it fail for the right reason.
3. Write the smallest code that passes.
4. Run the full related suite.
5. Refactor with the tests green.
6. Repeat.

## Rules

- For a bug: the failing test comes before the fix, always. It becomes a regression test.
- Do not change a test to make it pass unless the test was wrong; say so when you do.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event qa test "TDD cycle done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
