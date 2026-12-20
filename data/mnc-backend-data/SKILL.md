---
name: mnc-backend-data
description: 'Write data access code that is correct and fast: transactions, no N+1 queries, indexes that match queries, safe migrations, tested against a real database. Use when writing queries, repositories, ORM code or migrations.'
---

# Data access

> Department: **Backend** · Phase: `build` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Write the query first, then check its plan (`EXPLAIN ANALYZE` in Postgres, `EXPLAIN` in MySQL, `.explain()` in Mongo).
2. Avoid N+1: load related rows in one query or a batched one. Count queries in a test for list endpoints.
3. Use transactions for multi-step writes; keep them short; never call outside services inside one.
4. Migrations follow `mnc-data-model` (expand then contract, with a down step).
5. Test against a real database with Testcontainers, not a mock:
   - Python: `testcontainers.postgres.PostgresContainer`
   - Node: `@testcontainers/postgresql`
   - Java: `org.testcontainers:postgresql`
6. Seed realistic data volumes for performance checks (`mnc-local-sim`).

## Rules

- Parameterized queries only. No string-built SQL.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event backend build "data code done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
