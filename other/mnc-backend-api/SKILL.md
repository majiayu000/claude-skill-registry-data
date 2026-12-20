---
name: mnc-backend-api
description: 'Build or change API endpoints from the contract: validation at the edge, idempotent writes, timeouts, structured errors and logs with request IDs. Use when writing HTTP, gRPC or event handlers.'
---

# Build the API from the contract

> Department: **Backend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Start from the contract (`mnc-api-contract`). Generate types or validators from it when the stack supports it.
2. Validate every input at the edge. Reject with a structured error: code, message, field.
3. Writes: accept an idempotency key; a retried request must not create a second record.
4. Every outside call has a timeout, retries with backoff and jitter for safe operations only, and a circuit breaker for flaky dependencies.
5. Pagination on every list endpoint (cursor-based for large sets).
6. Logs: structured JSON, one request ID passed through every call, no secrets or personal data.
7. Auth: check permissions on every handler, not only in the UI.
8. Tests: unit tests for logic, contract tests against the spec, and a regression test for every bug fixed (`mnc-regression`).

## Rules

- Config comes from the environment, never from code.
- Return the same error shape everywhere.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event backend build "API built"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
