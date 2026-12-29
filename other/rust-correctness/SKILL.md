---
name: rust-correctness
description: >
  Makes agent-written Rust compile, pass Clippy and tests, and stay current
  for stable Rust 1.100 and edition 2024: a verify loop (cargo check, fmt,
  clippy, test, diff sweep), reading the locked crate version's real API,
  unresolved imports, paths and methods (E0432, E0433, E0425, E0599), trait
  and type errors (E0277, E0308), borrow checker errors (E0382, E0499,
  E0502, E0597) and when a clone is right, Result or panic, unwrap, thiserror
  and anyhow, unsafe, as casts, allow or expect, Tokio async (Send futures,
  locks across await, async fn in traits), edition 2024 changes, std
  replacements for lazy_static and once_cell with the version each needs,
  Cargo features, workspaces, and a Clippy lint baseline. Use when writing,
  fixing, or reviewing Rust code, when cargo build, check, clippy or test
  fails, when editing Cargo.toml lints or features, or when moving a crate to
  edition 2024. Not for WGSL or browser WebGPU (webgpu), naming and magic
  numbers (code-readability), or agent hooks and AGENTS.md (repo-agent-setup).
---

# Rust correctness

## Contents

- Procedure
- Where to read
- The traps that cost the most time
- Review checklist

Getting agent-written Rust to compile, pass its lints and tests, and use the language as it is on stable 1.100 with edition 2024. The compiler catches a lot. What is left is what it cannot see for you: an API that changed after your training data, a path that is not in the locked version, and a fix that compiles and is still wrong.

**The toolchain is the oracle, not your memory.** Read the API in the version the project locks before you call it. Run `cargo check` before you say something compiles. A version number or a crate API you remember may be older than the project.

**A green build is not a finished task.** `todo!()`, `#[allow]`, an `unwrap()` on input, a clone added to quiet the borrow checker, and a weakened test all compile. Sweep your own diff for them before you report.

Source checks and dates: [SOURCES.md](SOURCES.md).

## Procedure

1. Find the project's own commands (CI workflow, `justfile`, `AGENTS.md`) and use them over the defaults here. Read `Cargo.toml` (`edition`, `rust-version`, features), `rust-toolchain.toml` and `rustc --version`. Do not change the edition, `rust-version` or a dependency as a side effect, and do not let a command download a toolchain unasked. See [verification.md](./resources/verification.md).
2. Run the gate once before editing, so you know which failures were there before you. On a large workspace, run it for the crates you will touch. Report those failures apart from your own. Do not fix them unasked.
3. Before you call a crate API, read it in the version `Cargo.lock` pins. See [names-and-paths.md](./resources/names-and-paths.md). Before you use a newer std API, check it against `rust-version`. See [std-replacements.md](./resources/std-replacements.md).
4. For a bug, write the failing test first and watch it fail.
5. After each edit run `cargo check -p <crate>`. On an error, read the whole diagnostic with its `help:` and `note:` lines, run `rustc --explain EXXXX` for a code you do not know, and open the resource for that error from the tables below. Fix the cause. After three failed attempts at one error, stop patching and ask what the design should be.
6. Run the narrow test, then the gate, with the project's feature set: `cargo fmt --check`, `cargo clippy --all-targets --config "build.warnings='deny'"`, `cargo test`, and `cargo doc --no-deps --config "build.warnings='deny'"` when doc comments or public items changed. On a Cargo older than 1.97 the clippy line ends in `-- -D warnings` instead. In a workspace whose root is also a package, add `--workspace`. The project's CI command wins over all of this.
7. Run the conditional checks that apply and are already installed: Miri when `unsafe` changed, `cargo semver-checks` when a published API changed, `cargo deny` or `cargo audit` when `Cargo.lock` changed. Never install a tool or a toolchain to run one.
8. Sweep your diff with the script in [verification.md](./resources/verification.md#stub-sweep). It sees uncommitted work. What each hit means is in [escape-hatches.md](./resources/escape-hatches.md).
9. Report the commands you ran with their results, the `rustc` version, and what you skipped and why. Never write "tests pass" for a command you did not run.

A single error fix or a direct question gets a direct answer: the fix or the answer, and the `cargo check` result if you ran it. No formal report.

A review or audit reports findings as Must fix / Should fix / Leave, with the file, the line, and the error code or lint name. Never report a problem you did not see in the code.

- **Must fix:** it does not compile on the project's toolchain, or it can fail silently or unsoundly. An API newer than `rust-version`, a swallowed `Result`, an `unsafe` block with no stated reason, a stub, a test weakened to pass.
- **Should fix:** it works today and will not stop the next mistake. A clone that only quiets a borrow error, an `#[allow]` where `#[expect]` with a reason fits, a crate that std now covers on this `rust-version`.
- **Leave:** a style the project already chose, or code the change does not touch.

```
read the project ──> first gate run ──> read the real API ──> failing test (bug) ──> edit ──> cargo check
verification.md      verification.md    names-and-paths.md    testing.md                        | error
toolchain-and-lints.md                                                                          v
  name, path or method not found ... names-and-paths.md
  trait bound or type mismatch ..... traits-and-types.md
  move, borrow or lifetime ......... ownership-and-lifetimes.md
  future is not Send, async ........ async.md
  worked on an older edition ....... edition-2024.md

cargo check ──> narrow test ──> gate ──> conditional checks ──> diff sweep ──> report
                testing.md      verification.md for all four, escape-hatches.md for what a hit means
```

## Where to read

| Task | Resource |
| --- | --- |
| The loop in full: project commands, the first run, the gate and what it does not cover, conditional checks, the diff sweep, the report, slow builds, denying warnings, JSON output | [verification.md](./resources/verification.md) |
| Unresolved imports, paths, names and methods, reading the API of the locked crate version, adding a dependency, Cargo features that hide items, modules | [names-and-paths.md](./resources/names-and-paths.md) |
| Trait bound and type mismatch errors, reading a long E0277, matches that miss a variant, generics or `impl Trait` or `dyn`, `Send` and `Sync` across threads, the orphan rule, derives, conversions | [traits-and-types.md](./resources/traits-and-types.md) |
| Borrow checker errors by code, fix patterns, signatures that avoid the fight, when a clone is right, lifetimes, sharing and locking outside async | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| `Result` or panic, `unwrap` and `expect`, `?`, error types for a library (thiserror) and an application (anyhow), swallowed errors, panics nobody wrote | [errors-and-panics.md](./resources/errors-and-panics.md) |
| `#[allow]` and `#[expect]`, `as` casts, stubs, what `unsafe` permits and its conventions, safer tools before `transmute`, warnings your own change caused, finding the hatches in a tree | [escape-hatches.md](./resources/escape-hatches.md) |
| Blocking in async, `Send` and `'static` for spawned tasks, which mutex, cancellation, shutdown, async fn in traits, async closures, channels (Tokio) | [async.md](./resources/async.md) |
| What edition 2024 turned into errors, warnings and silent changes, what needs the edition and what only needs a newer compiler, migrating when asked | [edition-2024.md](./resources/edition-2024.md) |
| Crates and workarounds that std or Cargo now covers, with the version each needs, and what is still unstable | [std-replacements.md](./resources/std-replacements.md) |
| `rust-version`, `rust-toolchain.toml`, workspaces, feature unification, lint levels, the `[lints]` table, Clippy groups, the lint baseline, `clippy.toml` | [toolchain-and-lints.md](./resources/toolchain-and-lints.md) |
| Where tests live and what each kind sees, doc tests, narrow runs, shared state between tests, assertions, tests that prove nothing | [testing.md](./resources/testing.md) |

## The traps that cost the most time

| Symptom | Usual cause | Read |
| --- | --- | --- |
| E0432 or E0433 on a dependency path, or E0061, E0308 or E0277 on the arguments of a dependency call | The call was written from memory and does not match the locked version. Read the source or the docs for that version. | [names-and-paths.md](./resources/names-and-paths.md) |
| E0599 `no method named x found`, with no note about a trait | The method is not in the locked version, was renamed, or the value has another type than you assumed | [names-and-paths.md](./resources/names-and-paths.md) |
| E0599 `no method named`, with `items from traits can only be used if the trait is in scope` | The trait is not imported. Apply the `help:` line. | [names-and-paths.md](./resources/names-and-paths.md) |
| `note: found an item that was configured out`, or ``cannot find derive macro `Serialize` in this scope`` | The Cargo feature that holds the item is off | [names-and-paths.md](./resources/names-and-paths.md) |
| E0432 `could not find x in the crate root` | The file has no `mod x;`, or `main.rs` used `crate::` for a library item | [names-and-paths.md](./resources/names-and-paths.md) |
| `multiple different versions of crate x in the dependency graph` | Two versions of one crate are linked. Run `cargo tree -d`. | [names-and-paths.md](./resources/names-and-paths.md) |
| A long E0277 with `required for ... to implement` | The innermost type named on the first line lacks the trait | [traits-and-types.md](./resources/traits-and-types.md) |
| E0308 `expected Option<&str>, found &Option<String>` | Coercion does not reach inside `Option`. Use `.as_deref()`. | [traits-and-types.md](./resources/traits-and-types.md) |
| E0282 or E0283 `type annotations needed` | `collect`, `sum` or `parse` with no target type | [traits-and-types.md](./resources/traits-and-types.md) |
| E0277 `the size for values of type [u8] cannot be known at compilation time` | A bare `[T]`, `str` or `dyn Trait` used by value. Take `&[T]`, `&str` or `Box<dyn Trait>`. | [traits-and-types.md](./resources/traits-and-types.md) |
| E0004 `non-exhaustive patterns` | A variant has no arm. Name it. A `_` arm compiles and hides the next new variant too. | [traits-and-types.md](./resources/traits-and-types.md) |
| E0382 `borrow of moved value` | A callee, or a `for` loop through `into_iter()`, took ownership it only needed to read | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| `error: lifetime may not live long enough` | The result borrows from a parameter the signature does not tie it to. Name one lifetime on both. Do not add `'static`. | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| E0502 inside a `for` over a collection | The iterator borrows the collection for the whole loop | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| E0521 or E0373 at `thread::spawn` | The closure borrows a local. Use `move`, or `thread::scope` to borrow. | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| A `clone` appears right after a borrow error and the build goes green | The error was silenced, not answered | [ownership-and-lifetimes.md](./resources/ownership-and-lifetimes.md) |
| E0277 on a `?` line | No `From` conversion from the inner error to the function's error type. Or the function, closure or `async` block around the `?` does not return `Result` or `Option`. | [errors-and-panics.md](./resources/errors-and-panics.md) |
| The code compiles clean and a failure never shows | `let _ =`, `.ok()`, `unwrap_or_default()`, or an empty `Err(_)` arm | [errors-and-panics.md](./resources/errors-and-panics.md) |
| A number is wrong after a conversion, with no warning | An `as` cast truncated, wrapped or saturated. Use `From` or `TryFrom`. | [escape-hatches.md](./resources/escape-hatches.md) |
| The build is green, then a panic `not yet implemented` | A `todo!()` or `unimplemented!()` left in the diff | [escape-hatches.md](./resources/escape-hatches.md) |
| `warning: this lint expectation is unfulfilled` | A stale `#[expect]`. Delete it. | [escape-hatches.md](./resources/escape-hatches.md) |
| A new `unused` or `dead_code` warning fails the gate | Your change left code unused. Remove it or use it. No `#[allow]`, and no `_` prefix to hide it. | [escape-hatches.md](./resources/escape-hatches.md) |
| `error: future cannot be sent between threads safely` | A `MutexGuard`, `Rc` or `RefCell` borrow is alive across an `.await` in a spawned task. End it with a block. `drop` is not enough. | [async.md](./resources/async.md) |
| E0038 `not dyn compatible` on a trait with an `async fn` | `dyn` needs boxed futures: the async-trait crate, or boxing by hand | [async.md](./resources/async.md) |
| E0728 `await is only allowed inside async functions and blocks`, or E0277 `is not a future` | The caller is not `async`, or the callee is not | [async.md](./resources/async.md) |
| Tasks stall or a test hangs, with no warning | A blocking call on a runtime thread | [async.md](./resources/async.md) |
| Bytes or messages go missing around `select!` | A future that is not cancel safe was dropped and recreated | [async.md](./resources/async.md) |
| `error: extern blocks must be unsafe`, or `unsafe attribute used without unsafe` | Edition 2021 habits on an edition 2024 crate | [edition-2024.md](./resources/edition-2024.md) |
| E0133 on `std::env::set_var` | It is unsafe on edition 2024 | [edition-2024.md](./resources/edition-2024.md) |
| ``expected identifier, found reserved keyword `gen` `` | `gen` is reserved on 2024. Write `r#gen`. | [edition-2024.md](./resources/edition-2024.md) |
| `let chains are only allowed in Rust 2024 or later` | A let chain in an edition 2021 crate | [edition-2024.md](./resources/edition-2024.md) |
| A deadlock or a drop order changed after an edition bump, with no error | `if let` and tail-expression temporaries drop earlier on 2024 | [edition-2024.md](./resources/edition-2024.md) |
| E0658 on `gen` blocks, `try` blocks, type alias `impl Trait`, `std::simd` | Still unstable on 1.100 | [std-replacements.md](./resources/std-replacements.md) |
| ``cannot find macro `assert_matches` in this scope`` | It needs `use std::assert_matches;` and Rust 1.96 | [std-replacements.md](./resources/std-replacements.md) |
| E0015 `cannot call non-const ... in statics` | A `static` needs a constant initializer. Use `LazyLock` (1.80) or `OnceLock` (1.70), by `rust-version`. | [std-replacements.md](./resources/std-replacements.md) |
| `cargo check --workspace` passes and `cargo check -p <crate>` fails | A sibling crate turned the feature on. Feature unification hid the missing entry. | [toolchain-and-lints.md](./resources/toolchain-and-lints.md) |
| ``lint group `pedantic` has the same priority (0) as a lint`` | A group and one of its lints in `[lints]` with no `priority = -1` on the group | [toolchain-and-lints.md](./resources/toolchain-and-lints.md) |
| `Blocking waiting for file lock on build directory` | Another cargo command is running. Wait. Do not kill it. | [verification.md](./resources/verification.md) |
| `running 0 tests` and exit code 0 | The test filter matched nothing | [verification.md](./resources/verification.md) |
| Clippy is green and a doc example is broken | Doc tests are not a target. `--all-targets` skips them. | [verification.md](./resources/verification.md) |
| E0432 on your own crate name in `tests/*.rs` | The crate has only a binary. Move the logic into `src/lib.rs`. | [testing.md](./resources/testing.md) |
| A test passes only with `--test-threads=1` | Tests share a file, a port, an environment variable or a static | [testing.md](./resources/testing.md) |

## Review checklist

- [ ] The project's own commands were used, and `edition`, `rust-version`, the toolchain and the dependencies were not changed as a side effect
- [ ] Every dependency call was read in the locked version, and every newer std API fits `rust-version`
- [ ] No `unwrap` outside tests and cases proven infallible, where the reason is written down (an `expect` message or `#[expect(clippy::unwrap_used, reason = "...")]`). No `let _ =`, `.ok()` or empty `Err` arm hides a failure that matters.
- [ ] Every new `clone` has a reason other than "the error went away". No `'static`, `Box::leak` or `unsafe` added to quiet a borrow error.
- [ ] Every `unsafe` block has a `// SAFETY:` comment, and every suppressed lint is `#[expect(..., reason = "...")]` on one item (`#[allow]` with the reason in a comment only where `rust-version` is below 1.81)
- [ ] No `todo!()`, `unimplemented!()` or "for now" code in the diff, and no test deleted, ignored or weakened to pass
- [ ] A bug fix has a test that failed before the fix
- [ ] `cargo fmt --check`, `cargo clippy --all-targets --config "build.warnings='deny'"` (or the project's own gate) and `cargo test` ran after the last edit, and doc tests ran
- [ ] No tool or toolchain was installed or downloaded unasked
- [ ] The report names every command with its result, the `rustc` version, what was skipped, and what was already failing
