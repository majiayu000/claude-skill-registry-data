---
name: mnc-load
description: 'Write and run k6 load tests with thresholds taken from the SLOs (latency percentiles, error rate), against the local stack or staging only. Use before releases that change hot paths, or when the user asks about scale.'
---

# Load tests with k6

> Department: **Simulation lab** · Phase: `simulate` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Get the SLOs: for example p95 latency under 300 ms and errors under 1%. If none exist, propose them and ask.
2. Write the script from the template in `templates/k6/load.js` next to this file. It has stages (ramp up, hold, ramp down) and thresholds.
3. Run against the local stack (`mnc-local-sim`) or staging:
   ```bash
   k6 run -e BASE_URL=http://localhost:8080 templates/k6/load.js --summary-export .mnc/evidence/k6-summary.json
   ```
4. Kinds of run: smoke (1 to 5 users, 1 minute), load (expected peak), stress (beyond peak until it breaks), soak (expected load for an hour or more).
5. Read the summary: thresholds pass or fail, p95, p99, error rate, and where it broke.
6. Write `.mnc/evidence/simulation.md`: run type, numbers, the bottleneck and the fix.

## Rules

- Never load test a system you do not own or have permission to test. Never production without the owner's written plan.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event simulation simulate "load run"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
