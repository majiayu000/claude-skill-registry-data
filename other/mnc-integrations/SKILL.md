---
name: mnc-integrations
description: 'Integrate third-party APIs and webhooks safely: wrapped in an adapter, faked in tests, verified signatures, retries and dead-letter handling. Use when calling an external service or receiving its webhooks.'
---

# Third-party integrations

> Department: **Backend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Wrap the service in one adapter module. The rest of the code calls the adapter, never the SDK directly.
2. Timeouts, retries with backoff for safe calls, and a clear error type for each failure.
3. Webhooks: verify the signature, reject old timestamps, store the event ID to drop duplicates, and answer fast; do the work in a queue.
4. Failed events go to a dead-letter store with a way to replay them.
5. Tests: fake the service with WireMock (JVM or Docker), MSW (JS) or `responses`/`respx` (Python). Record real responses once, then replay.
6. Keys come from the environment or a secret store; check with `mnc-secrets`.
7. Note rate limits and quotas in `.mnc/evidence/backend.md`.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event backend build "integration done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
