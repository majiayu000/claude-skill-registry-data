---
name: mnc-chaos
description: 'Inject faults locally or in staging (latency, dropped connections, a dependency down) with Toxiproxy or container stops, and check the system recovers. Use in hardcore mode, or after adding retries, timeouts or failover.'
---

# Chaos tests

> Department: **Simulation lab** · Phase: `simulate` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the hypothesis: "If the payment API adds 2 s latency, checkout still answers within 5 s and shows a retry message."
2. Put Toxiproxy between the app and the dependency in the local stack.
3. Inject one fault at a time:
   ```bash
   toxiproxy-cli toxic add -t latency -a latency=2000 payment_api
   toxiproxy-cli toxic add -t reset_peer payment_api
   docker compose stop cache
   ```
4. Run a small k6 load during the fault and watch errors and latency.
5. Remove the fault and check recovery time.
6. Record hypothesis, fault, result and fix in `.mnc/evidence/simulation.md`.

## Rules

- Local or staging only.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event simulation simulate "chaos run"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
