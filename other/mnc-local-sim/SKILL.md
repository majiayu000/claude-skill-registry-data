---
name: mnc-local-sim
description: 'Run a production-like stack locally with one command: services, database, queues, fake third parties, seeded realistic data and telemetry. Use before load or chaos tests, or to reproduce a production bug.'
---

# Simulate production locally

> Department: **Simulation lab** · Phase: `simulate` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write or update `compose.yaml` (Docker Compose) with every service the app needs: app, database, cache, queue, and fakes for third parties (WireMock, MSW server, LocalStack for AWS).
2. Add a seed script with realistic volumes and shapes (names, long text, unicode, empty fields). Fixed random seed.
3. Add the observability stack when needed: OpenTelemetry Collector, Prometheus, Grafana.
4. One command to start and one to reset, for example `make sim` and `make sim-reset`.
5. Health check every service before tests run.
6. Record the start command, services and seed size in `.mnc/evidence/simulation.md`.

## Rules

- No production data or credentials in the local stack.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event simulation simulate "stack running"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
