---
name: mnc-test-suite
description: 'Design and build the test suites a change needs: unit, component, integration, contract, e2e, property and regression, following the test pyramid and the acceptance criteria. Use when starting to test a feature or when a repo has weak tests.'
---

# Build the test suites

> Department: **QA and test factory** · Phase: `test` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Map acceptance criteria from the spec to tests. Every criterion gets at least one test.
2. Pick the layer for each test (the pyramid):

| Layer | Tool (use the repo's own first) | For |
|---|---|---|
| unit | Vitest, Jest, pytest, go test, JUnit | pure logic |
| component | Testing Library, Storybook tests | UI pieces |
| integration | Testcontainers, WireMock, MSW | code + real database or fake service |
| contract | Schemathesis, Pact | API shape and consumers |
| e2e | ego lite journey scripts (`mnc-e2e`) | the main user journeys only; run on a dev machine, not in CI |
| property | fast-check, Hypothesis | parsers, money, dates |
| regression | golden files | every fixed bug, API responses |

3. Test data: factories and fixed seeds. No shared mutable fixtures between tests.
4. Run everything and record in `.mnc/evidence/tests.md`: suites, counts, time, coverage before and after.
5. In hardcore mode, run mutation tests on changed files (Stryker for JS/TS, mutmut for Python) and record the score.

## Rules

- Coverage must not drop.
- A flaky test gets a ticket in `.mnc/backlog.md` and a fix, never a silent skip.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event qa test "suites built"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
