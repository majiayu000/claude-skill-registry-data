---
name: mnc-deploy
description: 'Plan a safe deploy: build once and promote the same artifact, canary or blue-green, feature flags, health checks and a one-command rollback. Use before shipping to any shared environment.'
---

# Deploy safely

> Department: **DevOps and platform** · Phase: `ship` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Build one artifact (image digest or package version) and promote that same artifact through environments.
2. Pick the rollout: canary (small share of traffic first) or blue-green (switch all at once with instant switch-back).
3. Put risky behaviour behind a feature flag, off by default.
4. Health checks and the metrics that decide go or no-go (error rate, latency, a business metric).
5. Write the rollback command and test it in staging (hardcore mode: required).
6. Database changes follow expand then contract, so rollback does not need a down migration.
7. Record the plan and the rollback test in `.mnc/evidence/pipeline.md`.

## Rules

- Deploying to production is the user's call. Prepare everything; ask before you run it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event devops ship "deploy planned"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
