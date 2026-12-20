---
name: practice-sql
description: 'Use when writing, reviewing, or migrating SQL, schema, or migration files for any engine, including PostgreSQL, MySQL, MariaDB, SQLite, and SQL Server. Not for ORM models and query builders inside an application.'
---

# SQL practice

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

This skill holds the rules that apply to every SQL engine, the safeguards for statements that lose data or block a live database, and the picks for new code. Engine facts live in one file per engine under `references/`; load the one that matches the project. The skill changes no server, pin, or schema by itself.

## Before you write

Find the engine and its version before you write any statement. Read, in this order: the migrations tool config (for example `atlas.hcl`, a `migrations/` directory, or a `flyway.conf`), the driver name or connection string in the application config (its scheme or driver names the engine), the image or service tag in `compose.yaml` or `Dockerfile`, and the `Makefile` or `Justfile` targets that wrap the database. Query the server's version only when the user named that server; the engine file gives the query.

The project's engine, version, and tools win. When the server predates a form, use the older form and say which version the newer form needs. Never raise a pin unasked. Edit only the SQL, migration, and configuration files the task names. Nothing here authorizes a write to a server the user did not name.

Grounded on 2026-12-12 against sqlfluff 4.6.0 and Atlas CLI 1.4.0. Engine versions are grounded in each engine file.

## Safeguards

Each rule has a check. A failed check blocks the change.

1. Every value reaches the database as a bound parameter. An identifier that must be dynamic is quoted by the driver or checked against a fixed allowlist. Check: search the diff for SQL built with `+`, `%`, `format`, or an f-string, and confirm each value is passed as a parameter.
2. Before any `UPDATE` or `DELETE`, run the same predicate as `SELECT count(*)` and compare the count with the count the user expects. A statement with no `WHERE` runs only when the user says in the request that it should touch every row. Check: the count query and the data statement share the predicate text, and the counts match.
3. Run data changes inside one explicit transaction. Read the affected-row count from the driver, commit only when it equals the expected count, and roll back otherwise. Check: every path through the script ends in `COMMIT` or `ROLLBACK`, and the commit sits behind a count comparison.
4. Never run `DROP`, `TRUNCATE`, or a column or table removal without explicit approval of the exact statement text, a named restore path, and the environment named. The restore path is a backup, snapshot, or copy that you confirm exists before the change. Check: the approval quotes the statement, and the restore path is named with its file or snapshot identifier confirmed present.
5. Never run a destructive or schema-changing statement against production from an agent session without the approval in rule 4. Before the first statement, print the connected database with the current-database query in the engine file. Check: the printed name is the database the user named.
6. Before DDL on a live database, set the engine's lock-wait limit and its statement limit, and use the online form of the change for that engine. The engine file names each setting and each form, and marks an engine that has no server-side statement limit. Check: the migration's first statements set the limits the engine has (both limits where the engine has both, else the lock-wait limit plus the client-side bound the engine file names), and each DDL statement matches the online form in the engine file.
7. Migrate in expand, backfill, and contract steps so the previous application version keeps working after each step. Backfill in bounded batches with a commit per batch. Never run a long backfill in the same transaction as DDL. Check: each migration file is one step, and each backfill loop has a batch size and a commit inside the loop.
8. Every migration has a tested way back, or a recorded reason in its description that it cannot be reversed. Check: the reverse migration ran on a restored copy, or the description says irreversible and gives the reason.
9. Connect with the least privilege each task needs. Analysis and reads run on a read-only role. A migration runs on a separate migration role that holds only the grants that migration's statements need, and the change names that role. Check: each statement class runs under the role the change names, and the grant query in the engine file shows that role holds no grant beyond those statements.
10. Bound every interactive read with the engine's row limit or a keyset predicate. Before a heavy query on a live database, read its plan with the engine's explain form. Check: the query carries a limit or keyset, and the plan was read before the run.
11. Know the isolation level the session runs at, and state the level the invariant needs before writing any check-then-write path. Check: the change description names the isolation level and the reason.
12. Never print or log credentials or personal data from query results. Log counts and keys only. Check: the script's output and log calls carry no row values from personal or secret columns.
13. Fetch `RETURNING` or `OUTPUT` rows into memory before the commit call, and publish them or act on them only after the commit succeeds. SQLite refuses `COMMIT` while a `RETURNING` statement still has unread rows, and SQL Server returns `OUTPUT` rows even when the statement is rolled back. Check: the code reads every returned row before the commit call, and no returned row leaves the function or starts a downstream effect until that call returns.

## Picks for new code

| Job | Pick | Replaces | Why |
|---|---|---|---|
| Formatter and linter | `sqlfluff`, run with `--dialect` set to the engine label | `sqruff`, the Rust rival | sqlfluff documents 28 dialects and exit codes 0, 1, and 2; sqruff is faster and Apache-2.0, but its README gives a `--dialect postgres` example and no dialect list, so its coverage was not compared with sqlfluff's |
| Migration linter and planner | Atlas CLI: `atlas migrate lint` and `atlas schema diff` | a migration file reviewed by eye with no analyzer | the built-in analyzers run by default and flag destructive changes, backward-incompatible changes, table locks, table rewrites, and full table scans; custom rules, `force` on a check, and the declarative review policy require Atlas Pro (`atlas login`); the Atlas docs list PostgreSQL, MySQL, MariaDB, SQL Server, and SQLite; community binaries are Apache-2.0, and the default binaries ship under the Atlas MSA |
| Data diff before and after a backfill | `reladiff`, MIT | `datafold/data-diff` | Datafold stopped developing and supporting open-source data-diff on 2024-05-17. reladiff's newest release is v0.6.0, published 2025-03-04 (GitHub API), and no later release was found on 2026-12-12; its last commit on master was 2025-08-18 with no later release, so check its commit log before a large use |

Picks cover new code and projects. In existing projects, follow the project's choice, say so once, and do not migrate unasked.

## What changed

Standard-level and cross-engine facts only. Each row names the engine versions it was checked against.

| Area | Stale form | Current form | Since |
|---|---|---|---|
| JSON type | JSON kept in `text` and parsed on every read | a `JSON` data type, defined by SQL:2023 (T801); SQLite has no JSON type and keeps JSON as text, or as a `jsonb` blob | SQL:2023; SQLite JSONB 3.45.0 |
| JSON functions in SQLite | a JSON1 extension compiled in on request | JSON functions built in by default | SQLite 3.38.0 |
| Generated columns | a trigger that copies a value into a column | `GENERATED ALWAYS AS (expr)`; SQLite defaults to `VIRTUAL`, and `ALTER TABLE ... ADD COLUMN` can add only a `VIRTUAL` generated column | SQLite 3.31.0; MySQL 8.4 manual |
| Returning changed rows | a `SELECT` after the write | `RETURNING` on `INSERT`, `UPDATE`, and `DELETE`; SQL Server uses `OUTPUT` and has no `RETURNING` | SQLite 3.35.0; MariaDB and SQL Server current docs |
| Values in RETURNING | values after `AFTER` triggers changed them | SQLite returns the values the statement wrote, before later trigger changes | SQLite 3.35.0 |
| Row order from RETURNING or OUTPUT | the order of the input rows | order is not guaranteed; sort in a separate query | SQLite and SQL Server current docs |
| Merge | separate `UPDATE`, `INSERT`, and `DELETE` statements | `MERGE` in SQL Server; the statement indexes of MySQL 8.4 and SQLite list no `MERGE` | SQL Server current docs |
| MERGE with UPDATE | assuming one source row per target row | SQL Server raises an error when more than one source row matches one target row and the action is `UPDATE`; dedupe the source first | SQL Server current docs |
| Window frames | assuming `GROUPS` frames work everywhere | SQLite supports `ROWS`, `RANGE`, and `GROUPS`, with `EXCLUDE`; MySQL 8.4 frame units are `ROWS` and `RANGE` | SQLite window functions 3.25.0, `GROUPS` and `EXCLUDE` 3.28.0; MySQL 8.4 manual |

## Check the work

On an untrusted checkout, such as a contributor pull request, read the build, test, and task scripts first. Run them only with the user's consent or in a credential-free sandbox: they run project code with your process access, and a timeout bounds only duration.

Each command runs under a time bound. A non-zero exit ends the check as failed.

```sh
timeout 120 sqlfluff lint --dialect <label> <path>
timeout 120 sqlfluff parse --dialect <label> <file.sql>
timeout 300 atlas migrate lint --dir file://<migrations-dir> --dev-url <scratch-url>
```

Dialect labels: `postgres`, `mysql`, `mariadb`, `sqlite`, and `tsql` for SQL Server. `sqlfluff lint` exits `1` on a rule violation or a file it cannot parse, and `2` on a configuration or internal error; both fail the check.

`atlas migrate lint` fails linting for a check when the project config sets that check to fail, for example `lint { non_linear { error = true } }` in `atlas.hcl`. It exits non-zero when a check configured as an error fails.

`<scratch-url>` names an empty scratch database and never the live database. Forms from the Atlas dev-database page: `sqlite://dev?mode=memory` (no Docker), `docker://postgres/17/dev`, `docker://mysql/8/dev`, and `docker://sqlserver/2022-latest/dev`. The `docker://` forms need Docker running.

## Keep this skill current

When the grounding date is over 90 days old or a command fails as written, open the release pages in references/versions-and-sources.md, correct the facts, and update the date.

## Reach for more only when

| File | Load when |
|---|---|
| `references/postgresql.md` | the project's engine is PostgreSQL |
| `references/mysql-mariadb.md` | the project's engine is MySQL or MariaDB |
| `references/sqlite.md` | the project's engine is SQLite |
| `references/sql-server.md` | the project's engine is SQL Server |
| `references/versions-and-sources.md` | refreshing a tool version or checking a source |
| `references/safeguard-and-lint-tools.md` | the task sets up or runs SQL linting, migration linting, an online schema change, or a destructive-statement guard |
| `references/security.md` | the task handles untrusted input, authentication, secrets, cryptography, deserialization, file paths, or subprocesses |
| `references/concurrency.md` | the task adds threads, async tasks, shared state, locks, channels, transactions, or cancellation |
| `references/common-failures.md` | a build, test, or run fails and the cause is not yet known |
| `references/performance.md` | the task optimizes a measured hot path |
| `references/practices.md` | the task reviews existing code or designs a public API |
| `references/testing.md` | the task writes or repairs tests |
