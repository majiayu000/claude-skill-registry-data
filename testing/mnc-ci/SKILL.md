---
name: mnc-ci
description: 'Build or fix the CI pipeline: stages in order (lint, types, unit, build, integration, security, e2e), actions pinned by commit SHA, caching, and a local dry run with act. Use when setting up CI or when CI is slow, flaky or failing.'
---

# CI pipeline

> Department: **DevOps and platform** · Phase: `ship` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Stages, fastest first so failures show early: lint, type check, unit tests, build, integration tests, security scans, e2e.
2. GitHub Actions rules:
   - pin every third-party action to a full commit SHA, with the version in a comment;
   - `permissions:` set to the least needed, default `contents: read`;
   - cache dependencies;
   - cloud credentials through OIDC, never long-lived secrets.
3. Lint the workflow: `actionlint`.
4. Dry-run locally where possible: `act -j <job>`.
5. Add Renovate (or Dependabot) to keep dependencies and pinned actions current.
6. Record the stages, timing and the green run link in `.mnc/evidence/pipeline.md`.

## Rules

- A flaky step is fixed, not retried forever.
- Never print secrets; never run untrusted pull-request code with secrets.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event devops ship "CI green"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
