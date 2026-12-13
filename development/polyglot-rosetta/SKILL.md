---
name: polyglot-rosetta
description: "Use when compiling, benchmarking, or synthesizing multi-language systems code across C17, Rust, Zig, Go, TypeScript, WebAssembly (.wasm), Lean 4, and Python with cross-language parity verification and zero-stub native execution."
---

# Polyglot Rosetta — Tower of Babel Native + Wasm Engine

`polyglot-rosetta` operationalizes the **Tower of Babel** multi-language systems architecture directly inside `apex-skills`. Instead of emitting `unimplemented!()` stubs or limiting execution to a single interpreter, it detects host compilers, builds cached native binaries into `$HOME/.cache/apex-skills/bin`, executes real **C17, Rust, Zig, Go, TypeScript+WebAssembly, and Python** kernels side-by-side, checks **Lean 4** formal proof artifacts when installed, and proves bit-level cross-language numerical & cryptographic parity.

## The Prime Directive

```
MATCH EVERY WORKLOAD TO ITS OPTIMAL COMPILED LANGUAGE AND PROVE CROSS-LANGUAGE PARITY (E0)
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- Benchmarking or accelerating numerical, cryptographic, or concurrent workloads across C17, Rust, Zig, Go, TypeScript/WebAssembly, and Python.
- Detecting installed native compilers/runtimes on a host before selecting an execution floor.
- Synthesizing real, compilable, non-stub polyglot code and verifying compilation live.
- Auditing Lean 4 formal receipt invariants alongside runtime kernels.

**Skip:**
- Single-line documentation edits that do not involve multi-language execution or compilation.

## The Protocol

1. Run `python3 scripts/run.py detect` to inventory live compilers (`rustc`, `gcc`, `clang`, `go`, `zig`, `node`, `lean`, `python3`).
2. Run `python3 scripts/run.py benchmark --orbit-days 30` to compile (into writable cache), execute all available language floors, and verify cross-language FFT, symplectic energy conservation, and SHA-256 parity.
3. Run `python3 scripts/run.py synthesize --algo <symplectic|fft|bounded_add> --lang <rust|c|zig|go|ts|python> --compile` to emit and live-compile verified non-stub target code.

## Executable Commands (Portable, Native-First)

```bash
python3 scripts/run.py detect
python3 scripts/run.py benchmark --orbit-days 30
python3 scripts/run.py synthesize --algo bounded_add --lang rust --compile
python3 scripts/run.py synthesize --algo bounded_add --lang c --compile
python3 scripts/run.py synthesize --algo bounded_add --lang go --compile
python3 scripts/run.py synthesize --algo bounded_add --lang zig --compile
python3 scripts/run.py synthesize --algo bounded_add --lang ts --compile
```

## Polyglot Floor Matrix

| Floor | Language / Runtime | Role in `apex-skills` | Cache / Transfer Strategy |
|---|---|---|---|
| Native Compute | C17 (`gcc`/`clang -O3`) | Symplectic N-body, 1D FDTD wave, Radix-2 FFT | Compiles on-demand to `$HOME/.cache/apex-skills/bin` |
| Native Systems & Crypto | Rust (`rustc -O`, pure `std`) | Zero-crate FIPS 180-4 SHA-256, symplectic & FFT | Zero Cargo network deps; compiles offline |
| Native Fast / Wasm | Zig (`zig -O ReleaseFast`) | Ultra-low-latency numeric/crypto + `wasm32` emitter | Emits native binary + 1.4 KiB portable `.wasm` |
| Native Concurrency | Go (`go build`, stdlib) | Goroutine worker-pool secret/entropy & SHA-256/512 | Compiles offline with zero third-party modules |
| Portable Sandbox | TypeScript + WebAssembly (`node`) | Sandboxed `.wasm` symplectic kernel + TS FFT/crypto | Runs identically across OS/CPU with zero compiler |
| Formal Proofs | Lean 4 (`receipt_invariants.lean`) | Monotonicity & transitivity theorems for receipt chains | Verified when `lean` is present; explicit blocker otherwise |
| Universal Fallback | Python 3 stdlib (`apex-runtime`) | Full scientific/memory/legal baseline everywhere | Guaranteed execution even on minimal hosts |

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "Pure Python is good enough for everything" | Compiled C17, Rust, and Zig run numerical and cryptographic kernels orders of magnitude faster with identical invariants. |
| "Native code breaks portability on transfer" | Shipping zero-dep source + precompiled `.wasm` + `$HOME/.cache` on-demand builds gives native speed AND zero-breakage transfer. |
| "Stub functions with `unimplemented!()` count as synthesis" | Every synthesized target must compile cleanly and pass behavioral assertions. |
| "Missing `lean` means we can mark formal proofs passed" | Report missing toolchains explicitly as `BLOCKED_TOOLCHAIN_MISSING`; never fake a green light. |
| "Compiling inside the skill folder is fine" | Deployed skill folders are read-only SHA-256 locked; always compile into `$HOME/.cache/apex-skills/bin`. |

## Guardrails

**Never:**
- Write compiled artifacts or cache files inside read-only deployed skill directories.
- Synthesize `unimplemented!()` or `TODO` stubs.
- Report a toolchain check as passed when the binary was not found.

**Always:**
- Compile into `$XDG_CACHE_HOME/apex-skills/bin` (default `$HOME/.cache/apex-skills/bin`) keyed by source SHA-256.
- Verify numerical and cryptographic parity across every executed language floor.

## Connections

- `apex-runtime`: hosts the native C17 and Rust compute/crypto kernels alongside the Python scientific baseline.
- `apex-compute-web-growth`: hosts the native Zig kernel, TypeScript runner, and portable `apex_kernel.wasm`.
- `apex-cloud-security`: hosts the concurrent Go secret/hash scanner.
- `apex-orchestration-continuity`: hosts the Lean 4 formal receipt monotonicity proof module.
