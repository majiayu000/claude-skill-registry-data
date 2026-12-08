---
name: ostrakon-id-impl
description: This skill should be used when the user wants to "add an OstrakonID feature", "port OstrakonID across languages", "change the OstrakonID wire format", "modify the HLC drift bound", "add a new variant byte", "update OstrakonID encoders/decoders", "regenerate OstrakonID benchmarks", "fix an OstrakonID cross-language mismatch", "audit OstrakonID invariants", or any request that touches generator semantics, encodings (Base64URL/Crockford), variant bytes, HLC behavior, or the 41-byte layout across the polyglot reference implementations under ostrakon-id/.
version: 1.7.0
created: 2026-05-19T13:18:49Z
updated: 2026-12-05T05:38:54Z
---

# ostrakon-id-impl — Working on the OstrakonID reference implementations

OstrakonID is a **spec-first, polyglot** repository: one wire format, many implementations. This skill encodes the rules for changing it correctly.

## Authority order

When sources disagree, resolve in this order:

1. `ostrakon-id/latex/OstrakonID_Whitepaper.pdf` and its `ostrakon-id/latex/` LaTeX source — normative spec.
2. `ostrakon-id/python/ostrakon_id.py` — readable reference. Defines API shape and semantics.
3. `ostrakon-id/c/ostrakon_id.h` — defines the canonical C ABI and the per-field offsets.
4. Other languages (Go, Rust, TS, C++, Java, CPython ext) follow.

Never resolve a cross-language disagreement by changing the spec to match the outlier.

## The invariants (do not silently break)

1. **41-byte layout**: `TS(6) || VAR(1) || CTR(2) || RAND(32)`, big-endian. Offsets are baked into `ostrakon_id.h` macros and asserted by every test suite.
2. **Variants**: `0x01` = Standard, `0x02` = HLC. Any other byte → decode error — including `0x03` (OstrakonHash), `0x04` (OstrakonSeal) and `0x05` (OstrakonMark). Allocation table: [REGISTRY.md](../../../REGISTRY.md) (adding a variant = edit there + spec + cross-rejection vectors everywhere).
3. **Encodings**: Base64URL = 55 chars, no padding. Crockford Base32 = 66 chars, case-insensitive on decode (ASCII-only — reject non-ASCII before folding, TID-00024), `I/L→1`, `O→0` confusables accepted. 66 chars carry 330 bits for 328: the 2 stream-trailing pad bits — **the low 2 bits of the final character** — must be zero (the first character's high bits are timestamp data, not the guard).
4. **Locking** (per-port table: [ostrakon-id/README.md § Locking per port](../../../ostrakon-id/README.md#locking-per-port), TID-00032):
   - `StandardGenerator` — **not** internally locked. Per-thread or wrap externally.
   - `HLCGenerator` — **must** be internally locked. Atomic (l, c) RMW. C holds a striped library mutex chosen by the generator's address for the whole RMW (the struct is ABI and has no lock field; `make -C ostrakon-id/c test` runs `test_hlc.c` under TSan); C++ also locks `set_max_drift_ms`; Rust enforces it with `&mut self`. The module-level default HLC generator is process-wide in every port that has one (C, C++ and Java have no module default) (Rust's was thread-local before TID-00032).
5. **HLC drift bound**: `HLC_MAX_DRIFT_MS = 60_000`, exported by every port (TID-00032). Peer HLC > 60s ahead of local physical clock → hard error, never a clamp. An observed ID must carry variant `0x02`: any other byte (Standard `0x01` included) is an unknown-variant error raised before the drift check, `(l, c)` unchanged (TID-00032; bare `(l, c)` APIs in C++/Java have no byte to check). Decision D6: observing `(pt+60000, 0xFFFF)` is accepted and emits `(pt+60001, 0)`; do not "fix" it by clamping.
6. **Standard generator never stalls (TESS-00054, whitepaper sec03 part 2).** Read the clock **once** per call; a reading later than `last_ts` becomes the timestamp, a reading at or behind it stays on `last_ts` (never backward, never blocks); counter exhaustion emits at `last_ts + 1` with the counter reseeded to a random byte (0–255, the same randomized offset a new millisecond gets; it does not reset to 0), without consulting the clock — no spin, no second read; a reading `< 0` or `≥ 2^48` raises `ClockRangeError` with state unchanged, and exhaustion at `2^48 − 1` raises the same error; `lead_ms()` = `max(0, last_ts − now)` lets callers alarm. No resync or strict-mode policy. The Python reference (`ostrakon_id.py`, `ostrakon_id_fast.py`), Go (TID-00029: `ErrClockRange`, `MaxTimestampMS`, `LeadMS()`), Rust (TID-00030: `Error::ClockRange { now_ms }`, `StandardGenerator::lead_ms()`, `OstrakonId::try_new()`; `OstrakonId::new()` panics on either error) and C (TID-00031: `OSTRAKON_ID_E_CLOCK_RANGE`, `OSTRAKON_ID_MAX_TIMESTAMP_MS`, `ostrakon_id_std_lead_ms()`, function-pointer test clock `ostrakon_id_set_clock_for_testing` that -O3 cannot hoist; the CPython ext wraps the C generator and maps the error to `OstrakonIdError`) implement it; so do the conformance-only ports since TID-00034 (C++ `ClockRangeError`, `kMaxTimestampMs`, `StandardGenerator::lead_ms()`, test hook `set_clock_for_testing(fn, ctx)` under `OSTRAKON_ID_TEST_HOOKS`; TypeScript `ClockRangeError`, `MAX_TIMESTAMP_MS`, `leadMs()`, `standardLeadMs()`; Java `StandardGenerator.ClockRangeError`, `OstrakonId.MAX_TIMESTAMP_MS`, `leadMs()`, package-private `setClockForTesting(LongSupplier)`). No port spins any more — never reintroduce a `while now <= last_ts` loop. The C and C++ HLC generators map a pre-1970 reading to 0; the remaining HLC clock-range rules are T8.2.
7. **Test hooks are not production API (TESS-00062).** Clock overrides exist only in test builds: C `ostrakon_id_set_clock_for_testing` / `ostrakon_id_set_now_ms_for_testing` only with `-DOSTRAKON_ID_TEST_HOOKS` (unit tests and the C conformance runner; `libostrakon_id.a` has none), C++ the same macro, Rust behind the `test-hooks` Cargo feature, Go `SetNowMSForTesting` only with `-tags ostrakon_testhooks` (in-package tests use `setNowMSForTesting`), Java package-private, TypeScript in the internal `clock.ts` outside the package `exports`. The CPython extension is built with `-fvisibility=hidden` and exports only `PyInit_ostrakon_id_ext`. Never add a public clock or RNG override. Generator state setters follow the same mechanisms since TESS-00070: Rust `set_state_for_testing` behind `test-hooks`, Go `SetHLCStateForTesting` only with `-tags ostrakon_testhooks`, C++ `set_state_for_testing` under the macro, Java `setStateForTesting` package-private (the runner calls it reflectively), TypeScript `setStateForTesting(g, a, b)` from the internal `testhooks.ts`; C and Python have none.
8. **Java follows the same contract (TID-00033).** Decode errors are `OstrakonId.InvalidEncodingError` / `OstrakonId.UnknownVariantError` under `OstrakonId.OstrakonIdError` (an `IllegalArgumentException`); `HLCGenerator(0)` means the 60 000 ms default; `bytesNoCopy()` is package-private (use `toBytes()`); generators take no caller-supplied `SecureRandom` and always draw from a fresh platform `SecureRandom`.

A change that needs to alter any of these is a **spec change**, not an implementation change. See "Spec change workflow" below.

## How to make an implementation-only change

For optimization or bug-fix work within one language that keeps observable behavior identical:

1. Identify the file(s) in `ostrakon-id/<lang>/`. Stay inside that directory.
2. Run the existing test suite first to capture baseline (see commands below).
3. Make the change.
4. Run tests; they must all still pass with no modifications. If a test "needed updating" to accept your change, you've altered observable behavior — promote to spec-change workflow.
5. If benches are meaningful for the change, refresh `ostrakon-id/benchmarks/<lang>.txt`.

## How to make a spec change (cross-language)

1. **Update the spec first**: edit `ostrakon-id/latex/secNN_*.tex` (the only whitepaper source; the DOCX pipeline was retired in TESS-00045), rebuild the whitepaper.
2. **Update the Python reference** (`ostrakon-id/python/ostrakon_id.py`) so it matches the new spec. Make the new tests pass.
3. **Update C** (`ostrakon-id/c/ostrakon_id.h` first if any constants/offsets change, then `ostrakon_id.c`).
4. **Port to the remaining Tier 1 ports** — Go, Rust (C done in step 3). Each must produce byte-identical output for the same input as Python. C++, TypeScript, Java and the CPython ext are **conformance-only** (D4, [SECURITY.md support table](../../../SECURITY.md#support-table)): they do not gain new behaviour and must keep passing the frozen vectors. The C++ port is an independent header-only implementation, not a binding — fixes in C do not reach it.
5. **Mirror tests** to every Tier 1 port. The required coverage list lives in [ostrakon-id/python/test_ostrakon_id.py](../../../ostrakon-id/python/test_ostrakon_id.py) — match it.
6. **Refresh benchmarks** if the change is performance-relevant.
7. **Update root README and `ostrakon-id/README.md`** if any user-visible API or constant changed.

Prefer parallel agent execution for the per-language port — each language port is independent once the spec + Python ref are settled.

## Commands

Test & bench, by language (all from repo root):

```
# Python
cd ostrakon-id/python && python3 -m pytest test_ostrakon_id.py -v
cd ostrakon-id/python && python bench.py

# Go
cd ostrakon-id/go && go test ./...
cd ostrakon-id/go && go test -bench=.

# Rust
cd ostrakon-id/rust && cargo test --release
cd ostrakon-id/rust && cargo run --release --bin bench   # bench is a [[bin]] target; `cargo bench` runs nothing

# TypeScript
cd ostrakon-id/typescript && npm install && npm test
cd ostrakon-id/typescript && npm run bench

# C
cd ostrakon-id/c && make test
cd ostrakon-id/c && make bench

# C++
cd ostrakon-id/cpp && make test
cd ostrakon-id/cpp && make bench

# Java
cd ostrakon-id/java && make test
cd ostrakon-id/java && make bench

# CPython extension (matches ostrakon_id_fast.py, not ostrakon_id.py)
cd ostrakon-id/cpython && python3 setup.py build_ext --inplace && python3 test_ostrakon_id_ext.py
cd ostrakon-id/cpython && python bench_ostrakon_id_ext.py

# Whitepaper (LaTeX)
cd ostrakon-id/latex && make
```

Single-test invocations:

- Python: `python3 -m pytest ostrakon-id/python/test_ostrakon_id.py::TestName::test_method -v`
- Go: `cd ostrakon-id/go && go test -run TestName ./...`
- Rust: `cd ostrakon-id/rust && cargo test --release test_name -- --nocapture`

## Cross-language consistency checks

When you finish a change that affects wire/encoding/generator behavior, verify cross-language consistency by generating an OstrakonID in one language and decoding it in another. The simplest check:

1. Generate N OstrakonIDs in Python; write Base64URL + Crockford forms to a file.
2. Read that file in each other language; decode both forms; assert the resulting 41-byte arrays match.
3. Re-encode each and assert the strings round-trip identically.

If any language disagrees, that language is wrong — Python (matching the spec) is right.

## What lives where

- `ostrakon-id/python/ostrakon_id.py` — reference, prioritizes clarity.
- `ostrakon-id/python/ostrakon_id_fast.py` — optimized; the CPython C extension mirrors **this** file's API.
- `ostrakon-id/c/ostrakon_id.h` — canonical C ABI, the source of truth for offsets and error codes.
- `ostrakon-id/benchmarks/<lang>.txt` — checked-in bench output, one per language (`bench.py`, `collision.py` and `methodology.md` live there too).
- `ostrakon-id/conformance/scripts/generate.py` — regenerates the KAT vectors from the Python reference (append-only; see the ostrakon-conformance skill).
- `ostrakon-id/docs/` — non-normative notes (`positioning.md`, `hlc-interop.md`) and the release notes (`release-notes/`). The DOCX pipeline that used to live here was retired in TESS-00045.
- `ostrakon-id/latex/` — LaTeX source for the typeset whitepaper.
- `ostrakon-id/latex/OstrakonID_Whitepaper.pdf` — the published artifact (root single-project copies are gitignored).

## Anti-patterns specific to this repo

- Don't add internal locking to `StandardGenerator`. It is deliberate; see the `StandardGenerator` docstring in `ostrakon-id/python/ostrakon_id.py`.
- Don't "fix" the random-step counter increment to be `+1`. It's `1 + (rand & 0x0F)` on purpose, to make counter values opaque to outside observers.
- Don't relax the Crockford pad-bit check. A 66-char Crockford string carries 330 bits for a 328-bit value; the low 2 bits of the final character must be zero or the input is a non-canonical second spelling of a 41-byte OstrakonID. Don't "fix" a decoder to test the first character's high bits instead — those carry timestamp data.
- Don't replace `os.urandom` / `getrandom` / OS-CSRNG calls with a userspace PRNG, even a fast one. The 256-bit random tail is what makes OstrakonIDs unguessable and gives the collision margin (OstrakonID makes no post-quantum claim — TID-00025; collision figures come from `ostrakon-id/benchmarks/collision.py`, never hand-edited).
- Don't widen the variant set without a whitepaper update. New variants are not free — they are an ABI break.

## When you're done

In the PR description / commit summary, name explicitly:

- Which language(s) changed.
- Whether this was a spec change (and if so, that the whitepaper and all impls were updated).
- Whether benchmark files were refreshed.
- Test command(s) you ran and that they passed.

Commit and PR titles use the `TID-NNNNN` ticket prefix (`<type>(TID-NNNNN) - <description>`); cross-project work uses `TESS-NNNNN`.

If a change is purely internal with no operator impact: state `release-notes: minimal — code-only refactor, identical wire behavior`.
