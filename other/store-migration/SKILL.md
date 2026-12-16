---
name: store-migration
description: "Author and verify PostgreSQL schema migrations and upgrade paths in services/store/migrations/ without losing live data or violating RLS and naming checks."
---

# Store migration

Use this procedure whenever a change adds a migration under `services/store/migrations/`, renames
store objects, or alters PostgreSQL roles or row-level security. Schema layout and role rules live
in [docs/store.md](../../../docs/store.md).

## Rules

1. Never edit or delete an applied migration in `services/store/migrations/`.
2. Name the new file `NNNN_<snake_case>.sql` strictly above the highest number on `origin/dev`.
3. Never use `CASCADE`, `DELETE`, or `TRUNCATE` in a migration. If a reviewed `DROP` is required,
   list the migration path in `REVIEWED_DROPS` in `scripts/ci/check_migration_data.py` in the same
   pull request.
4. Preserve live user data on upgrade: backfill existing rows inside the migration, record object
   renames in `services/store/renames.tsv` when needed for `data report --before`, and keep
   `Store::scoped` vs `Store::shared` RLS boundaries intact.
5. Never reintroduce retired table, column, route, or program names checked by
   `scripts/ci/check_old_names.py`.

## Commands (run from repository root)

1. Verify numbering, data-loss guards, and retired names against `origin/dev`:

```sh
python3 scripts/ci/check_migration_numbers.py --base origin/dev
python3 scripts/ci/check_migration_data.py --base origin/dev
python3 scripts/ci/check_old_names.py
```

2. Run upgrade, data-report, and RLS integration tests:

```sh
cargo test --locked --package lina-core --test memory_suite migrate
cargo test --locked --package lina-core --test memory_suite data_report
cargo test --locked --package lina-core --test store_rules
```

3. For schema or table moves, include an invariant test that seeds a store stopped before the new
   migration, runs `migrate`, and verifies existing rows survive intact.
