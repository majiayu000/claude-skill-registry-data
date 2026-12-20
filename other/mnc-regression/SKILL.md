---
name: mnc-regression
description: 'Keep a backend and API regression suite: golden-file response tests, a test for every fixed bug, real databases through Testcontainers and recorded third-party responses. Use after any bug fix, refactor or dependency upgrade.'
---

# Regression suite

> Department: **QA and test factory** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Every bug fix adds a test that failed before the fix. Name it after the bug.
2. Golden files for API responses: call each endpoint with fixed input, save the JSON to `tests/golden/`, and compare on every run. Update goldens only on purpose, with the diff in the review.
3. Data tests run against a real database (Testcontainers), seeded with the same data each time.
4. Third-party calls are replayed from recordings (WireMock, MSW, VCR-style libraries), so the suite runs offline.
5. Before and after a dependency upgrade or refactor, run the full suite and compare results.
6. Record: suite size, failures, and any golden updated (with why) in `.mnc/evidence/tests.md`.

## Rules

- Never delete a regression test to get green. Fix the code or prove the test wrong.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event qa test "regression run"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
