---
name: mnc-observability
description: 'Add traces, metrics and logs with OpenTelemetry, dashboards in Grafana, alerts on user-facing symptoms and a runbook per alert. Use when a service goes to production, or when debugging needs more data.'
---

# Observability

> Department: **DevOps and platform** · Phase: `ship` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Instrument with OpenTelemetry: traces across service calls, and the RED metrics for each endpoint (rate, errors, duration).
2. Logs are structured and carry the trace ID.
3. Run the local stack (OpenTelemetry Collector, Prometheus, Grafana) through `mnc-local-sim` and check traces appear.
4. Define SLOs and alert on symptoms users feel (error rate, latency), not on causes (CPU).
5. Every alert links a runbook: what it means, how to check, how to fix or roll back.
6. Record dashboards, alerts and runbooks in `.mnc/evidence/pipeline.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event devops ship "telemetry added"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
