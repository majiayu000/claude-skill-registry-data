---
name: observabilite
description: Make an application observable - structured logs, metrics (latency, errors, traffic, saturation), OpenTelemetry distributed tracing, actionable alerts, dashboards and error tracking - without exposing secrets or personal data. Use to prepare a production release or diagnose a problem in operation.
---

# Observability

## Goal
Know quickly **whether** the application works, **what** is wrong and **where**, without having to add code in the middle of a crisis.

## Logs
- Structured JSON format: `timestamp` (UTC), `level`, `message`, `service`, `request_id`/`trace_id`, pseudonymised `user_id`, useful business context.
- Consistent levels: `error` (action required), `warn` (handled anomaly), `info` (business event), `debug` (disabled in production).
- **Never**: passwords, tokens, keys, card numbers, full content of requests containing personal data.
- A correlation identifier propagated from the client to the database.

## Metrics (RED + USE method)
| Type | Examples |
|---|---|
| Requests (RED) | rate, error rate, p50/p95/p99 latency per route |
| Resources (USE) | CPU, memory, database connections, queue sizes |
| Business | orders created, failed payments, sign-ups |

## Traces
OpenTelemetry to follow a request through the API, database, queue and external providers; sampling suited to the traffic.

## Alerts
- On symptoms visible to the user (error rate, p95 latency, growing queue), not on every CPU spike.
- Every alert: threshold, duration, severity, link to the runbook, owner.
- Fewer alerts but all actionable, otherwise they will be ignored.

## Error tracking
Sentry or equivalent, with personal data filtered before sending, versions and environments tagged, errors grouped.

## Minimal dashboard
Availability, error rate, p95 latency, traffic, resource saturation, key business indicators, recent deployments overlaid.

## Verification
Deliberately trigger an error in staging and check that it is logged, traced, visible and that it fires the expected alert.
