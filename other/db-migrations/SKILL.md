---
name: db-migrations
description: Plan, write and check database schema or data changes that keep the app running and can be recovered from. Use when adding, renaming, changing or dropping tables, columns, indexes or constraints, backfilling data, or reviewing a migration.
metadata:
  stage: operate
---

# Database migrations

Code can be rolled back. Lost data cannot. This work is always high-risk. Never run anything
against a shared or production database without the user's explicit yes for that database.

## Expand, migrate, contract

Old and new app versions run side by side during a deploy, so both must work with the schema.

1. **Expand:** add the new column or table, optional or with a safe default.
2. **Write both,** read the old one.
3. **Backfill** in small batches that can stop and continue.
4. **Switch reads** to the new one and compare.
5. **Contract:** remove the old one in a later release, when nothing uses it.

A rename is an add, a copy and a later drop. Small local or single-user databases, such as
SQLite in a desktop app, can do it in one step, after a backup and inside a transaction.

## Before writing

- Which engine and version? Table size? Which queries and jobs touch it?
- What does this statement lock, and for how long? Look it up for this engine and version. Do
  not assume.
- How is data recovered: a reversible step, a backup that was test-restored, or a fix forward?

## Writing

- One purpose per migration. Keep schema changes apart from data changes.
- Never edit a migration that has already run elsewhere. Add a new one.
- Safe to run again after a crash halfway.
- Build large indexes without blocking writes where the engine supports it. Set lock and
  statement timeouts.
- Add constraints after the data satisfies them, and prove it with a query.

## Checking

1. Run it on an empty database and on a copy with realistic size and messy rows. No real
   personal data on developer machines.
2. Measure the time and watch the locks.
3. Run the old app version against the new schema.
4. Test the way back, then forward again.
5. Compare row counts and key totals before and after.

## Output

The migration, the release order, timings, the recovery plan, and what was not tested.
