---
name: kit-database-migrations
description: Use when migrating persisted schema or data with ordering and recovery plans.
license: MIT
---

# Evolve stored data safely

## Procedure

1. Identify the migration owner from configuration and existing migrations,
   not the HTTP framework: Django ORM uses native app migrations; SQLAlchemy
   projects may use Alembic. Read engine/version support and release ordering.
   For Django, follow the companion skill kit-django-service, reference
   `references/database-and-migrations.md`
   and inspect the graph and applied state; for Alembic inspect `alembic heads`.
   Stop if ownership or the target database is unclear.
2. Identify every reader and writer that may run concurrently with the change:
   application versions, workers, scheduled jobs, reports, and replicas.
3. Plan the change as expand, deploy compatible code, backfill, switch, then
   contract whenever old and new versions overlap; see [expand and
   contract](references/expand-contract.md).
4. Write one logical change per migration. Django uses app-local
   `Migration.dependencies` and `operations`; Alembic uses the
   [revision template](assets/alembic_revision.py.template) and
   [Alembic hygiene](references/alembic-hygiene.md). Record phase, release
   dependency, rollback mode, and point of no return beside the migration.
5. Keep schema and data changes in separate revisions. Make backfills batched,
   idempotent, resumable, and safe against concurrent writes; see [data versus
   schema](references/data-vs-schema.md).
6. Review lock level, rewrite risk, and statement duration for the target
   engine version. For PostgreSQL, set `lock_timeout` and `statement_timeout`;
   use Django's concurrent index operations in a non-atomic migration, or
   Alembic's autocommit block. The
   [locking reference](references/locking.md) uses Alembic examples.
7. Define nullability, defaults, constraints, indexes, and conversion semantics
   explicitly, including nulls, empty values, and invalid legacy data.
8. Choose the rollback mode (reversible, forward-only, destructive). Implement
   Django reverse operations/`RunPython.reverse_code` or Alembic `downgrade()`
   honestly; see [rollback strategy](references/rollback.md) for the shared
   decision and Alembic examples.
9. For Alembic only, run
   [check_migration_safety.py](assets/check_migration_safety.py) on revisions.
   Resolve findings by restructuring, or waive with
   `# migration-safety: reviewed` and a written reason. It does not inspect
   Django migration operations; a clean scan is not Django safety evidence.
10. Test graph consistency, migration from empty and the previous release,
    supported reversals, model drift, and representative data conversions.
    Use the Django workflow in companion skill kit-django-service, reference
    `references/database-and-migrations.md`
    or adapt the Alembic [tests](assets/test_migrations.py.template) and
    [testing reference](references/testing.md).
11. Rehearse contract and data migrations on a production-sized, masked snapshot and record duration and lock waits.
12. Complete the [review checklist](assets/migration-checklist.md.template) and
    document the rollout order and the point after which rollback is unsafe.
13. For teams applying raw SQL files, use the existing runner and
    [SQL header](assets/migration_header.sql.template), not Django or Alembic
    machinery introduced just for this change.
14. Never run a migration against a live or shared environment from an authoring
    session; deployment belongs to the operator pipeline.
15. Read the [migration guide](references/guide.md) for shared failure modes
    and recovery; its revision examples and checker are Alembic-specific.

## Acceptance gates

- Django has a consistent dependency graph with no unresolved app conflicts;
  Alembic has one head under this skill's convention. Every migration records
  phase, rollback mode, and point of no return.
- Native migration checks pass; Alembic's static checker has no unreviewed
  findings, and each waiver states why the operation is safe now.
- Every running application version is compatible with the schema before, during, and after the migration.
- Upgrade, stairway, drift, and data conversion tests pass on the production engine and major version.
- Backfills are batched, idempotent, and verified complete by a query before any contract step.
- Destructive steps have a confirmed backup or point-in-time recovery window and an operator-approved runbook entry.

## Commands

Alembic only, in a configured consumer project with the checker copied to
`assets/`; upgrade/downgrade tests require an isolated disposable database.
Django commands and prerequisites belong to the native workflow in companion
skill kit-django-service, reference `references/database-and-migrations.md`.

```text
alembic heads
alembic upgrade head --sql
alembic check
python assets/check_migration_safety.py migrations/versions --dialect postgresql
python assets/check_migration_safety.py --self-test
pytest tests/integration/test_migrations.py -q
```

An empty-database upgrade alone does not prove a production-safe migration.
