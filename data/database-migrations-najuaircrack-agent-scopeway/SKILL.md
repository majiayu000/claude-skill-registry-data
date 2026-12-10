---
name: database-migrations
description: "Plan and implement requested schema migrations and backfills across supported application versions, with bounded operations, recovery and data-integrity verification."
license: MIT
---

# Migration boundaries

Inspect the owning database, migration runner, current schema, affected queries and supported application versions. Treat a generated migration as a proposal until its SQL and operational effects are reviewed. Keep schema assumptions distinct from observed database state.

When old and new application versions coexist, use an appropriate expand, migrate and contract sequence. Make backfills bounded, resumable and idempotent where required. Consider locks, indexes, transaction duration, uniqueness, nullability and partial failure on the actual database engine.

Validate existing data before enforcing a constraint. Define how conflicting or incomplete rows are accounted for; do not silently discard them. A rollback that restores a column definition may not recover transformed or deleted data. State the real recovery boundary and backup dependency.

Exercise forward application, relevant retry or interruption and supported recovery on isolated data. Verify through the application's actual reads and writes. Local migration files or a test database do not authorize a production change or establish production rollout safety.
