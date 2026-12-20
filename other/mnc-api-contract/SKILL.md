---
name: mnc-api-contract
description: 'Write or update the API contract first (OpenAPI, JSON Schema, GraphQL or protobuf), lint it, and version breaking changes. Use before adding or changing any API, event or message format.'
---

# Contract first

> Department: **Architecture** · Phase: `design` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Find the existing contract (`openapi.yaml`, `schema/`, `*.proto`, `schema.graphql`). If none exists, create one for the part you are changing.
2. Change the contract before the code.
3. Lint it:
   - OpenAPI: `npx @stoplight/spectral-cli lint openapi.yaml`
   - protobuf: `buf lint` and `buf breaking --against '.git#branch=main'`
4. Breaking change check: removed fields, renamed fields, new required inputs, changed types. If any, add a new version (`/v2`, a new message) and keep the old one until callers move.
5. Plan the contract tests: Schemathesis for an OpenAPI service (`schemathesis run openapi.yaml --url http://localhost:PORT`), Pact for consumer-driven contracts between services.
6. Note the lint result in `.mnc/evidence/lld.md`.

## Rules

- Every field has a type, and every error has a documented shape.
- Pagination, idempotency keys for writes, and rate-limit headers are part of the contract, not afterthoughts.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event architecture design "contract linted"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
