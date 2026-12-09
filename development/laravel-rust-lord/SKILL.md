---
name: laravel-rust-lord
description: Lord skill for Laravel for Rust 0.1 beta applications. Use when installing, evaluating, building, testing, benchmarking, or deploying Laravel Rust projects. Do not use for Laravel PHP or generic Rust work.
triggers:
  - laravel rust
  - laravel-rust
  - rust laravel
  - laravel for rust
  - laravel rust lord
  - laravel rust benchmark
  - لارافيل راست
  - لارافل راست
  - لارافيل rust
personas:
  - DEV
  - PERF
  - DEVX
  - QA
  - SEC
tech_stack:
  - rust-1-99
  - laravel-rust-0-1
lord: true

---

# Laravel Rust Lord

[OBJ] Build and evaluate Laravel for Rust 0.1.x beta applications with version discipline, production realism, measured performance, and aiZee security/testing gates. This skill is a delta-layer over the official versioned docs — never a replacement for them.

## Operating rules

1. [REQ] Version first: read `Cargo.lock` for the exact `laravel-rust` version, `Cargo.toml` for enabled features, and `rust-toolchain.toml` when present before answering or editing. Load `tech-stack/laravel-rust-0-1.md` for 0.1.x and `tech-stack/rust-1-99.md` for the MSRV baseline.
2. [REQ] Context7 fallback: Context7 did not index Laravel Rust during initial adoption. Query it first as required, but if results resolve to Laravel PHP, use the official `https://laravel.com/rust/docs/0.x/*.md` pages, crate metadata, repository source, and the generated app's `.agents/skills/`.
3. [REQ] Project-local framework instructions win for framework syntax: a generated Laravel Rust app's `AGENTS.md`, `CLAUDE.md`, and `.agents/skills/` are authoritative for framework details. aiZee security, testing, measurement, and governance rules still apply globally.
4. [REQ] Beta discipline: state when behavior is 0.1.x-specific. Do not silently upgrade across pre-1.0 minor versions. Read the upgrade guide before changing `laravel-rust` constraints.
5. [PROHIBIT] Never treat Laravel Rust as a drop-in Laravel PHP migration. Composer packages, Filament PHP, Nova, Livewire PHP, and PHP service layers do not transfer.
6. [PROHIBIT] Never claim Laravel PHP is deprecated or in maintenance mode. The two frameworks are parallel tracks.

## Installation and CLI

7. [REQ] Separate the two artifacts: Laravel CLI is the native command runner/installer; `laravel-rust` is the framework dependency inside the app. Validate both versions independently.
8. [REQ] On Windows, inspect binary resolution with `Get-Command laravel -All`. Herd or the old Composer installer may shadow `%USERPROFILE%\.laravel\bin\laravel.exe`.
9. [REQ] For security-sensitive installs, download the CLI release asset and published `.sha256` manually and compare SHA-256 hashes. Do not pretend the PowerShell `irm | iex` installer verifies checksums when it does not.
10. [REQ] Verify prerequisites before scaffolding: Rust 1.99+, Git, Node matching the generated app's engines, and a database plan. PostgreSQL is the default.
11. [REQ] Database selection is a Cargo-feature decision. SQLite/MySQL require changing `database-postgres` to the appropriate feature; editing only `.env` is incomplete.
12. [REQ] On Windows, test `laravel dev` early. There is an open early-adopter failure mode around simultaneous server/queue use of the same executable/target artifacts; isolate target dirs or run processes separately if it appears.

## Application design

13. [REQ] Model relationships are explicit. There is no lazy loading; use eager loading and treat accidental N+1 as a design violation.
14. [REQ] Keep compile-time claims precise: typed columns and relationships are checked against Rust model definitions, not against the live production database schema. Schema drift still requires migrations, tests, and operational discipline.
15. [REQ] Use typed input/validation structs at boundaries. Preserve explicit fillability and authorization semantics; do not pass loosely typed maps through domain logic.
16. [REQ] Use `db::query!` or typed query builders for SQL. Captured values are bound parameters; never interpolate user-controlled data into SQL strings manually.
17. [REQ] Use secret-aware types and never serialize hashes, plaintext passwords, remember tokens, session secrets, or `.env` values.
18. [REQ] Route/model binding failures should become correct HTTP semantics (missing model -> 404). Authorization remains per-resource even when binding succeeds.
19. [REQ] Use queues for slow/failure-prone work. Bound worker concurrency and offload CPU-heavy/blocking work appropriately instead of stalling Tokio workers.

## Durable workflows

20. [REQ] Workflow `handle` functions replay; they must be deterministic. Perform all I/O inside steps and branch only on inputs or recorded step/sleep/wait results.
21. [REQ] Assign stable workflow names before production. Renaming/moving a workflow or step can orphan or re-execute in-flight work.
22. [REQ] External side effects inside workflow steps must use idempotency keys. Use the deterministic step key where appropriate because a crash after external work but before checkpointing can retry the step.
23. [REQ] Use unique starts when duplicate submissions/webhooks must not create duplicate runs.

## Testing, performance, and production

24. [REQ] Use `#[laravel::test]`, isolated apps, fakes, time control, and in-process HTTP tests. FAST tier is targeted `cargo test <filter>`; FULL tier is `cargo test --workspace`, `cargo fmt --check`, and `cargo clippy --all-targets -- -D warnings` before done.
25. [REQ] Never quote the official 18x benchmark as a promise. State the workload and cite independent context. Require application-specific measurements before capacity or migration claims.
26. [REQ] Measure build cost as part of developer experience: cold release, incremental release, dependency count, binary size, target-dir size, CI cache behavior.
27. [REQ] Be precise about deployment artifacts: the binary includes migrations, but applications still need public/views/storage assets and possibly the Inertia SSR Node process.
28. [REQ] Configure trusted hosts deliberately. Unexpected hostnames/IP health checks may return 400 in production.
29. [REQ] Treat local Reverb as development-only. Production realtime requires a managed or carefully designed scalable topology; do not claim horizontally scalable self-hosted Reverb is ready without evidence.
30. [REQ] Production checklist: `APP_ENV=production`, `APP_DEBUG=false`, strong secret management, `/up` health checks, graceful shutdown, release build, migrations with `--force`, bounded connections, observability/export configured, rollback plan.
31. [PROHIBIT] No production recommendation without reading `references/production-gates.md` and recording which gates pass/fail.
32. [PROHIBIT] No benchmark claim without reading `references/benchmarks.md` and naming methodology, workload, and caveat.

## References

- `references/benchmarks.md` — official and independent performance evidence with caveats.
- `references/windows.md` — Windows install/PATH/checksum/build gotchas.
- `references/production-gates.md` — adopt/trial/hold/avoid gate checklist.
- `EVAL.md` — response self-check for Laravel Rust tasks.
