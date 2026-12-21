---
name: rust-best-practices
description: Write or review Rust in a cargo workspace - crate layout, errors, async, state, file IO, lints, release profile, tests. Use for any Rust change, a new crate, clippy failures, error types, Cargo.toml edits, or when the user says Rust best practices.
metadata:
  stage: stack
---

# Rust best practices

## Goal

Small, fast, panic-free Rust with clear errors and crates that depend one way.

## When to use

- Any `.rs` or `Cargo.toml` change, a new crate, a review of Rust code.

Not for: Tauri wiring (commands, capabilities, IPC) → `tauri-best-practices`.

## Steps

1. Read `.agents/project.md` for pinned versions and commands.
2. Apply the rules below to the diff.
3. Run `cargo fmt --all --check`, `cargo clippy --workspace --all-targets -- -D warnings`, `cargo test --workspace`; record real output.

## Rules

### Workspace

- One cargo workspace. Root holds `[workspace.package]`, `[workspace.dependencies]`, `[workspace.lints]`; every member uses `workspace = true` and has `[lints] workspace = true` (lints are not inherited implicitly).
- Crates layered: `domain` (pure types and rules, no IO) → `storage`/`media` (IO) → `app` (the only crate that knows Tauri). No cycles, no upward imports.
- A crate has one job. Split when a crate has two reasons to change, not before.

### Lints

```toml
[workspace.lints.rust]
unsafe_code = "forbid"

[workspace.lints.clippy]
all = { level = "deny", priority = -1 }
pedantic = { level = "warn", priority = -1 }
unwrap_used = "deny"
expect_used = "deny"
await_holding_lock = "deny"
missing_errors_doc = "allow"
module_name_repetitions = "allow"
must_use_candidate = "allow"
```

- `#[allow]` only at the narrowest item, with the reason in the attribute's `reason = "..."`.

### Errors

- Library crates: one `thiserror` enum per crate, variants describe what failed, `#[from]` for wrapped sources.
- The app crate maps every crate error to one serializable IPC error `{ code, message }`. Messages are for users: no paths, no stack text.
- No `unwrap`/`expect`/`panic!` outside tests and startup. Use `?`.

### Async and threads

- `tokio` runtime from Tauri; `async fn` for IO-bound work.
- CPU-heavy or blocking work (decode, hash, zip, disk scans) in `tokio::task::spawn_blocking` or `rayon`.
- `std::sync::Mutex` by default; `tokio::sync::Mutex` only when the guard must live across `.await`. Never hold a std guard across `.await`.
- Long jobs take a cancellation token and report progress.

### Data and IO

- Borrow (`&str`, `&[T]`) in signatures; own only at boundaries.
- Newtypes for ids and units (`ProjectId`, `Millis`), not bare `String`/`u64`.
- Parse, don't validate: turn outside input into typed values once, at the boundary.
- Atomic writes: temp file in the same folder, `sync_all`, rename.
- Paths from the user are validated against allowed roots; reject traversal.

### Release profile (smaller, faster binary)

```toml
[profile.release]
codegen-units = 1
lto = true
opt-level = 3
panic = "abort"
strip = true
incremental = false

[profile.dev]
incremental = true
```

`opt-level = 3` favours speed; use `"s"` only if size matters more than speed.

### Tests

- Unit tests next to the code (`#[cfg(test)] mod tests`), integration tests in `tests/`.
- Test behavior and error variants, including bad input fixtures.
- No real user folders in tests: use `tempfile`.

### Code style

- No comments except `// SAFETY:` or a one-line non-obvious constraint.
- Functions do one thing; prefer iterators and `match` over flags and index loops.
- `pub` only what another crate needs; default to `pub(crate)`.

## Output

Code that passes fmt, clippy (deny) and tests; in review, findings with file:line and severity.

## References

- Rust API Guidelines checklist: https://rust-lang.github.io/api-guidelines/checklist.html
- Cargo lints table: https://doc.rust-lang.org/cargo/reference/lints.html
- Clippy lint list: https://rust-lang.github.io/rust-clippy/stable/index.html
- Rust Performance Book, build configuration: https://nnethercote.github.io/perf-book/build-configuration.html
- Microsoft Pragmatic Rust Guidelines: https://microsoft.github.io/rust-guidelines/
- Tauri state management (Mutex guidance): https://v2.tauri.app/develop/state-management/
