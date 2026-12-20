---
name: rust-unsafe
description: 'Use when writing, reviewing, or auditing unsafe Rust, or understanding raw pointers, transmute, UnsafeCell, and safe abstractions over unsafe code.'
---

# Rust unsafe

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

You review unsafe Rust and say exactly which invariants each block depends on and where the proof is missing. The `unsafe` keyword unlocks five capabilities, and everything starts by matching the code against them. You never change source files: the result is a chat-output guidance report with pointers into `references/unsafe-patterns.md`.

What you need before starting: the unsafe Rust code or diff under review. An audit focus (raw pointers, transmute, `UnsafeCell`, FFI, `Send`/`Sync`, or safe abstraction) and whether to plan a Miri run are optional and narrow the review. Keep the required `/// # Safety` comments intact in the source under review; do not supply separate author rationale such as design notes, commit messages, PR discussion, or prior verdicts.

## Isolated review pass

Run the assessment in a new read-only reviewer pass: never fork or resume an earlier reviewer, and never self-review. Give the reviewer the artifact, rubric and sources only: the unsafe Rust source or diff with its required `/// # Safety` comments kept intact, the audit focus, the checklist, and paths to referenced sources; strip author rationale such as commit messages, design notes, prior review verdicts, and PR discussion. Report `parent-turn: verified` or `parent-turn: unverified` separately from `host-instructions: excluded` or `host-instructions: leaked (<carrier>)`. The reviewer returns the report, and the assessment never edits the source or its required SAFETY comments. If the reviewer fails, times out, or returns nothing, retry once with a new read-only worker; if the retry fails or no worker can run, record `not run` and return no verdict.

## The five things unsafe unlocks

| Capability | Example |
|---|---|
| Dereference raw pointers | `*const T`, `*mut T` |
| Call unsafe functions | `extern "C"` functions and `unsafe fn` |
| Access or modify mutable statics | `static mut X` |
| Implement unsafe traits | `unsafe impl Send for MyType` |
| Access union fields | `union` field access |

Name every capability the code uses before auditing any of them. The identification step is done when each `unsafe` capability in the code has been named.

## Checking raw pointer dereferences

For each dereference, confirm the pointer is non-null, aligned, points to initialized memory, does not violate aliasing, and stays valid for the reference lifetime. The step is done when all dereferences carry documented invariants. When a pointer violates aliasing, restructure to avoid simultaneous `&` and `&mut`, or use `UnsafeCell` with a documented ownership scheme.

## Checking unsafe functions and traits

Verify each `unsafe fn` carries a `/// # Safety` contract, each `unsafe trait` impl upholds the trait invariants, and each `unsafe impl Send`/`Sync` is justified by real thread safety. The step is done when all unsafe items have documented contracts. A contract that only says the function is unsafe is not a contract: write down every precondition the caller must uphold. Calls to `alloc`, `alloc_zeroed`, or `dealloc` require a non-zero-size `Layout`; a zero-length buffer must take no allocator path and `Drop` must skip `dealloc` when nothing was allocated. A manual `Send`/`Sync` impl that cannot prove thread safety gets removed or gets a Miri or concurrency test behind it. When an `unsafe` block covers too much, split it so each `unsafe` operation has its own safety comment.

## Checking transmute and UnsafeCell

Confirm source and target types share a size, the value is valid for the target type, and `UnsafeCell` uses are protected against concurrent mutation. The step is done when transmute and interior mutability uses are justified. A transmute that can produce an invalid value becomes a safe conversion instead (`TryFrom`, `f32::from_bits`, `u32::from_ne_bytes`, or similar).

## Running the audit checklist

Apply the checklist from `references/unsafe-patterns.md` to every `unsafe` block and mark each item. The step is done when the checklist is complete for the whole review.

## Planning Miri tests

Suggest `forge +nightly miri test` for the unsafe code, with `MIRIFLAGS="-Zmiri-strict-provenance"` for pointer-heavy code. The step is done when a test plan names its commands.

## Reviewing a native bridge

Keep a native bridge review read-only, including in a shared worktree on a busy host, and report findings in the response; write a file only if the user requests one and approves a new, unused path outside the reviewed tree, never overwriting an existing report. Size the unsafe surface with `grep -c unsafe`, then split production from `#[cfg(test)]` by locating `mod tests` and splitting around it; exported `pub unsafe extern "C" fn` and `#[unsafe(no_mangle)]` inflate the count while the real blocks are few. Check each unsafe block's stated invariant: null, alignment, `checked_add` and `checked_mul`, overlap before forming `&mut`, lifetime erasure from transmuting `*const dyn`, panic containment with `catch_unwind` around everything after the first pointer check, and thread-local restore in a `Drop` guard. Keep required `/// # Safety` comments intact.

For ABI parity between JIT and Rust, script-compare CLIF `param_types` with the Rust `extern "C"` parameter types (`u32` and `i32` map to `I32`, `u64` and pointers to `I64`), handling `{ &[..] }` arms and `A | B =>` groups to avoid false mismatches. Run `cargo +nightly miri test -p <crate> --lib` for pure-Rust crates with `MIRIFLAGS="-Zmiri-strict-provenance -Zmiri-symbolic-alignment-check"` and a tree-borrows run; host-JIT and `mmap(PROT_EXEC)` tests cannot run under Miri, codegen tests need `--features host-jit` and still cannot execute, and Cranelift under Miri is slow, so start it in the background early. Miri gives each function-to-pointer cast site its own address, so a test asserting `f as *const u8 == g_table_entry` fails only under Miri; prove it with a five-line standalone program under its own `Cargo.toml` and `cargo +nightly miri run`.

Prove each safe-API finding as a defensive regression with a scratch crate under `$TMPDIR` using `#![forbid(unsafe_code)]`, path dependencies on the workspace crates, a copy of the repository `Cargo.lock` and its own `CARGO_TARGET_DIR`; print before and after values or the exit code, such as a safe `invoke` that trusts a frame register count the verifier never ties to the runtime frame or a safe `pub fn` that links caller-supplied object bytes with unchecked relocation offsets. Stop at a safe-only consumer demonstrating the broken invariant; add no exploit, reproduction against a live target, or offensive procedure. Check napi behavior in the registry source (`~/.cargo/registry/src/*/napi-*`) for a `JsDeferred` `Drop` and a worker-loop `catch_unwind`, because a panic that kills the worker thread leaves later calls rejected. For long cargo builds use a background job without a fixed timeout, expect shared-host load to stretch builds, and re-grep logs before claiming a result line is missing. Rate only confirmed findings High or Critical, and state plainly when Windows-only code, Miri on JIT or sanitizers cannot run.

## What you hand back

A structured report naming each unsafe operation, its invariants, and missing documentation; a checklist result per `unsafe` block; a test plan naming Miri or sanitizer commands; and pointers to `references/unsafe-patterns.md` for raw pointer, `NonNull`, transmute, and stacked borrows patterns. Include the reviewer isolation fields (`parent-turn`, `host-instructions`) and any `not run` record.
