---
name: release-upgrade-safety
description: "Run the pre-release upgrade-safety audit before tagging a v<version> release: verify tag-diff migration immutability, store upgrade and rollback readiness, version and dependency pins, and release-branch discipline."
---

# Release upgrade safety

Run this audit on the exact candidate release commit before fast-forwarding `main` and pushing a
`v<version>` tag. Release versioning rules live in [docs/development/versioning.md](../../../docs/development/versioning.md)
and store migration rules live in [docs/store.md](../../../docs/store.md).

## Gates (run from repository root)

### 1. Migration immutability and hygiene

The baseline is the previous release tag, not `origin/dev`: the candidate is already on `dev`, so
`origin/dev` compares it with itself and sees no new migrations. `check_release_migrations.py`
picks the newest `v*` tag that is not on the candidate commit. Against that tag it fails when a
released migration was modified, deleted, or renamed, and runs the numbering and data-removal
checks on every migration added in the release interval. Check that the tag it names is the
previous release; pass `--tag` otherwise:

```sh
python3 scripts/ci/check_release_migrations.py
python3 scripts/ci/check_old_names.py
```

If any released SQL file under `services/store/migrations/` changed, revert it and ship a new
forward migration instead.

### 2. Schema upgrade and rollback readiness

Run the store upgrade, data-report, and RLS integration tests against the candidate commit:

```sh
cargo test --locked --package lina-core --test memory_suite migrate
cargo test --locked --package lina-core --test memory_suite data_report
cargo test --locked --package lina-core --test store_rules
```

Confirm before tagging:

1. Any renamed store table or column is recorded in `services/store/renames.tsv` so
   `data report --before` accounts for moved rows.
2. Any reviewed `DROP` in a new migration is explicitly listed in `REVIEWED_DROPS` in
   `scripts/ci/check_migration_data.py` with no `CASCADE`, `DELETE`, or `TRUNCATE`.
3. Rollback readiness: PostgreSQL migrations in `services/store/migrations/` are forward-only;
   verify release notes call out taking a database dump before upgrading whenever schema changes
   cannot be served by the previous binary.

### 3. Version, pinned toolchains, dependencies, and public text

Verify `Cargo.toml`, `app/package.json`, `Cargo.lock`, and `app/package-lock.json` agree on the
release version, `changelog.d/` fragments are folded into `CHANGELOG.md` via
`scripts/release/fold_changelog.py`, toolchains stay pinned (`rust-toolchain.toml`,
`engine/rust-toolchain.toml`, `app/native/rust-toolchain.toml`), dependency policy (`deny.toml`,
`.github/workflows/cargo-deny.yml`) and inherited-source notices are clean, and public text leaks
no personal data:

```sh
node --input-type=module -e 'import { readBuildVersion } from "./app/scripts/version.ts"; console.log(readBuildVersion())'
bash scripts/ci/check_rust_toolchain_pin.sh
python3 scripts/ci/check_ported_notices.py
node app/scripts/check-personal-data.ts --files README.md CHANGELOG.md
```

### 4. Release-branch and tag discipline

1. Do not merge `dev` into the release commit or branch after the version-bump commit.
2. Wait until every required check on the version-bump commit is green on `dev`.
3. Fast-forward `main` to that audited `dev` commit, obtain owner approval, and tag that exact
   commit `v<version>`. Never move or delete a published tag.

### 5. Install and upgrade on the candidate

Before the tag, on the archives of an isolated build of the candidate commit (a manual Release run or the pull
request's, never a live server):

1. Clean install: the run's `Install` jobs pass (install.sh from the archives, a first answer, a second run changes
   nothing). Then join one node with `lina-node join` and see it in `GET /api/lina/nodes`.
2. Upgrade straight from the last public release (`v0.0.1-alpha.1.1` before `v0.0.1-alpha.5`): install it, write
   synthetic data (conversations, goals, a joined node), back up, upgrade to the candidate with the steps of
   [docs/operations/install.md](../../../docs/operations/install.md#upgrade) and compare `data report --before`. Then take the way back
   (restore the backup under the old release, which must answer again) and run the upgrade a second time.
3. Run 1 and 2, and each milestone's exit check that the release notes name as `Done: <evidence>`, on the same
   final candidate commit: if anything merges after a run, run it again on the new commit.

A throwaway machine in a container usually mounts `/tmp` without the right to run programs: run `data read-back`
there with `TMPDIR` set to a folder that allows it, or every agent fails with `no_hello`.

After the release is published, install once more on a clean machine by following the public README and the release
page alone.
