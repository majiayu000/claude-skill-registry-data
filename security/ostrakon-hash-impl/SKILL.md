---
name: ostrakon-hash-impl
description: This skill should be used when the user wants to "add an OstrakonHash feature", "port OstrakonHash across languages", "change the OstrakonHash wire format", "add a new OstrakonHash variant", "update OstrakonHash encoders/decoders", "regenerate OstrakonHash benchmarks", "fix an OstrakonHash cross-language mismatch", "audit OstrakonHash invariants", "modify SHAKE-256 handling in OstrakonHash", or any request that touches the OstrakonHash 73-byte layout, SHAKE-256 digest behavior, variant byte 0x03, Base64URL/Crockford encodings, or the polyglot reference implementations under ostrakon-hash/.
version: 1.7.0
created: 2026-05-20T00:00:00Z
updated: 2026-12-05T05:38:54Z
---

# ostrakon-hash-impl — Working on the OstrakonHash reference implementations

OstrakonHash is a **SHAKE-256 content-hash format** carried in the same wire-shape family as OstrakonID. This skill encodes the rules for changing it correctly. The umbrella discipline lives in [../../../CLAUDE.md](../../../CLAUDE.md); OstrakonID-specific rules live in the sibling [ostrakon-id-impl](../ostrakon-id-impl/SKILL.md) skill.

## Authority order

1. OstrakonHash whitepaper LaTeX under [ostrakon-hash/latex/](../../../ostrakon-hash/latex/) (`main.tex` + `sec01`–`sec11`), built to `ostrakon-hash/latex/OstrakonHash_Whitepaper.pdf`. Normative.
2. [ostrakon-hash/python/ostrakon_hash.py](../../../ostrakon-hash/python/ostrakon_hash.py) — readable Python reference.
3. [ostrakon-hash/c/ostrakon_hash.h](../../../ostrakon-hash/c/ostrakon_hash.h) — canonical C ABI, error codes, offsets.
4. Go, Rust, TypeScript, C++, Java follow. There is **no standalone** OstrakonHash CPython extension: `ostrakon-hash/cpython/` holds only a README, and the OstrakonHash bindings (`ostrakon_hash_hash_only`, `ostrakon_hash_hash_at`, `ostrakon_hash_verify`, `ostrakon_hash_validate`, …) ship inside the OstrakonID extension [ostrakon-id/cpython/ostrakon_id_ext.c](../../../ostrakon-id/cpython/ostrakon_id_ext.c) (module `ostrakon_id_ext`). Change them there.

Never resolve a cross-language disagreement by changing the spec to match the outlier.

## The hard invariants (do not silently break)

1. **73-byte layout**: `TS(6) || VAR(1) || CTR(2) || SHAKE256(content)(64)`, big-endian.
2. **Variant byte = `0x03`.** OstrakonID decoders MUST reject `0x03`; OstrakonHash decoders MUST reject every byte that isn't `0x03` — including `0x04` (OstrakonSeal) and `0x05` (OstrakonMark). Allocations live in [REGISTRY.md](../../../REGISTRY.md); the layout prefix is shared with OstrakonID only (OstrakonSeal shares just the variant byte).
3. **Hash primitive**: SHAKE-256 (Keccak-f[1600]) with a 64-byte digest length. Python uses `hashlib.shake_256`; Go uses `golang.org/x/crypto/sha3`; C, C++, Java use the vendored Keccak in [common/](../../../common/).
4. **No re-vendoring** of Keccak/SHAKE-256 inside `ostrakon-hash/`. Every C/C++/Java impl includes from `common/`.
5. **Canonical encodings**: Base64URL (98 chars, no padding) and Crockford Base32 (117 chars, ASCII only — reject non-ASCII before any case folding, since Python's `str.upper()` maps U+0131→`I`, U+017F→`S`, U+00DF→`SS` (THASH-00009) — case-insensitive, `I/L→1`, `O→0` confusables accepted; 117 chars carry 585 bits for 584, so the **low 1 bit of the final character** is a pad bit that must be zero). Encoded lengths are fixed per variant; conformance vectors pin them.
6. **Identity semantics** (normative since THASH-00010, whitepaper `sec:wire-identity`): bytes 9..73 (the 64-byte digest tail) are the content identity and the **only** deduplication key; two values MUST NOT be compared as whole 73-byte values to dedupe (use `same_content(a, b)` in Python/Rust, `SameContent` in Go). The 9-byte header is an *unauthenticated creation receipt* — anyone can rewrite it. Multihash form of the tail: `0x19 0x40 ‖ tail`.
7. **Honest strength statement**: SHAKE-256 at d = 512 has capacity 512 (not SHA3-512's 1024); FIPS 202 claims 256-bit collision *and* 256-bit (second-)preimage. Quantum figures are query-model estimates, not bounds (whitepaper `sec:security-estimates`); the 512-bit width is classical margin, not a post-quantum property. Don't reintroduce "post-quantum" framing for OstrakonHash.
8. **Generator never stalls (TESS-00054, whitepaper sec03 "Counter" and sec06).** One clock read per call; a reading at or behind `last_ts` stays on `last_ts` and increments the counter; counter exhaustion emits at `last_ts + 1`, counter 0 — no spin, no second clock read; a reading `< 0` or `≥ 2^48` raises `ClockRangeError` with state unchanged; exhaustion at `2^48 − 1` raises the same error; `lead_ms()` = `max(0, last_ts − now)`. The Python reference, Go (THASH-00013: `Generator.New` returns `([73]byte, error)` with `ErrClockRange`, plus `LeadMS()`), Rust (THASH-00014: `new_id` returns `Result<OstrakonHash, OstrakonHashError>` with `OstrakonHashError::ClockRange { now_ms }`, plus `lead_ms() -> u64`) and C (TID-00031: `OSTRAKON_HASH_E_CLOCK_RANGE`, `ostrakon_hash_lead_ms()`, function-pointer test clock `ostrakon_hash_set_clock_for_testing` that -O3 cannot hoist; the OstrakonID CPython ext's hash generator wraps it) implement it, and so do the conformance-only ports since THASH-00016 (C++ `ostrakon_hash.hpp`: `ClockRangeError`, `Generator::lead_ms()`; TypeScript `ostrakon_hash.ts`: `ClockRangeError`, `Generator.leadMs()`; Java `OstrakonHashGenerator`: nested `ClockRangeException` extends `IllegalStateException`, `leadMs()`). No port spins; never reintroduce a spin or a second clock read.
9. **Test hooks are not production API (TESS-00062).** The clock override exists only in test builds: C `ostrakon_hash_set_clock_for_testing` and the frozen/step setters only with `-DOSTRAKON_HASH_TEST_HOOKS` (the unit test links `ostrakon_hash_testhooks.o`; `libostrakon_hash.a` has none), C++ the same macro (`set_clock_for_testing(fn, ctx)` function pointer, `set_now_ms_for_testing`, `reset_clock_for_testing`), Rust only in unit tests or with the `test-hooks` feature, Go unexported, TypeScript in the internal `clock.ts`, Java package-private `OstrakonHashGenerator.setClockForTesting(LongSupplier)` (THASH-00016). Python has no clock hook. The generator state setter is test-only too (TESS-00070): C++ behind the same macro, Rust behind `test-hooks`, Go unexported, Java package-private, TypeScript via the internal `testhooks.ts`. Never add a public clock override.
10. **Two error groups (THASH-00015, whitepaper `sec06`).** Decode rejections use the closed judge enum `INVALID_ENCODING` (length, alphabet, pad bits, non-ASCII) or `UNKNOWN_VARIANT`. `hash_at` out-of-range arguments are a *range* class, never `InvalidEncoding`: Python `ValueError` (`TypeError` for a non-`int`), C `OSTRAKON_HASH_E_RANGE`, Go `ErrRange`, Rust `OstrakonHashError::Range`, TypeScript `RangeError`. Java and C++ separate them since TESS-00068: Java `OstrakonHash.InvalidEncodingError` / `UnknownVariantError` (subclasses of `OstrakonHash.OstrakonHashError`, an `IllegalArgumentException`) with `hashAt` range errors a plain `IllegalArgumentException`; C++ `InvalidEncodingError` / `UnknownVariantError` / `RangeError`, each an `OstrakonHashError`. The OstrakonID CPython extension's OstrakonHash functions raise its `InvalidEncodingError` / `UnknownVariantError`. The generator clock error (`ClockRangeError` and per-port equivalents) stays separate.

A change that affects any of these is a **spec change**. See "Spec change workflow" below.

## How to make an implementation-only change

Optimization or bug-fix work within one language that keeps observable behavior identical:

1. Identify the files in `ostrakon-hash/<lang>/`. Stay inside that directory.
2. Capture a baseline by running the existing test suite (commands below).
3. Make the change.
4. Run tests; they must all still pass with no modifications. If you had to "update" a test, you've altered observable behavior — promote to spec-change workflow.
5. Run the cross-language conformance harness (`bash tools/conformance/run.sh`) — it must stay green.
6. Refresh the bench capture in `ostrakon-hash/benchmarks/` if performance is the point (today only the Python bench exists).

## How to make a spec change (cross-language)

1. **Update the spec first**: edit `ostrakon-hash/latex/secNN_*.tex` and rebuild the whitepaper (`cd ostrakon-hash/latex && make`).
2. **Update the Python reference** ([ostrakon-hash/python/ostrakon_hash.py](../../../ostrakon-hash/python/ostrakon_hash.py)) so it matches the new spec. Make the new Python tests pass.
3. **Update C** ([ostrakon-hash/c/ostrakon_hash.h](../../../ostrakon-hash/c/ostrakon_hash.h) first if offsets/constants/error-codes change, then `ostrakon_hash.c`).
4. **Port to the remaining Tier 1 ports** — Go, Rust (C done in step 3) — in lockstep. Each must produce byte-identical output for the same input as Python. C++, TypeScript and Java are **conformance-only** (D4, [SECURITY.md support table](../../../SECURITY.md#support-table)): they do not gain new behaviour and must keep passing the frozen vectors. The C++ port is an independent implementation (only the Keccak is shared), not a binding — fixes in C do not reach it.
5. **Append conformance vectors** in `ostrakon-hash/conformance/vectors/` with `ostrakon-hash/conformance/scripts/generate_ostrakon_hash.py` (Python reference); commit verbatim. Shipped records are frozen — append only (`tools/scripts/check-vector-freeze.sh origin/main`).
6. **Mirror tests** to every Tier 1 port.
7. **Refresh benchmarks** if performance-relevant.
8. **Write release notes** at `ostrakon-hash/docs/release-notes/YYYY-MM-DD-<slug>.md` with sections: Summary, Wire/API changes, Migration, Test plan, Rollback (and Security considerations if applicable). Append to `ostrakon-hash/docs/release-notes/CHANGELOG.md`.
9. **Update READMEs** — root `README.md`, `ostrakon-hash/README.md`, language-specific READMEs.

Prefer parallel agent execution for the per-language port — each port is independent once Python + spec are settled.

## Commands

Test & bench, by language (all from repo root):

```bash
# Python
cd ostrakon-hash/python && python3 -m pytest test_ostrakon_hash.py test_properties.py -v
python3 ostrakon-hash/benchmarks/bench.py      # the only OstrakonHash bench today

# Go
cd ostrakon-hash/go && go test ./...

# Rust
cd ostrakon-hash/rust && cargo test --release

# TypeScript
cd ostrakon-hash/typescript && npm ci && npm test

# C
cd ostrakon-hash/c && make test

# C++
cd ostrakon-hash/cpp && make test

# Java
cd ostrakon-hash/java && make test

# CPython bindings (inside the OstrakonID extension)
cd ostrakon-id/cpython && python3 setup.py build_ext --inplace && python3 test_ostrakon_id_ext.py

# Whitepaper (LaTeX)
cd ostrakon-hash/latex && make

# Cross-language conformance (all projects)
bash tools/conformance/run.sh
OSTRAKON_CONFORMANCE_SKIP="cpython java" bash tools/conformance/run.sh
```

No language other than Python has an OstrakonHash bench target (no `make bench`, `cargo bench`, `npm run bench` or Go `Benchmark*` function); add one before quoting numbers.

## What lives where

- [ostrakon-hash/python/ostrakon_hash.py](../../../ostrakon-hash/python/ostrakon_hash.py) — Python reference; readable canonical source.
- [ostrakon-hash/c/ostrakon_hash.h](../../../ostrakon-hash/c/ostrakon_hash.h), [ostrakon-hash/c/ostrakon_hash.c](../../../ostrakon-hash/c/ostrakon_hash.c) — C ABI, sources Keccak from [common/c/keccak.h](../../../common/c/keccak.h).
- [ostrakon-hash/cpp/ostrakon_hash.hpp](../../../ostrakon-hash/cpp/ostrakon_hash.hpp) — C++ header.
- [ostrakon-hash/go/ostrakon_hash.go](../../../ostrakon-hash/go/ostrakon_hash.go) — Go impl, uses `golang.org/x/crypto/sha3`.
- [ostrakon-hash/rust/src/lib.rs](../../../ostrakon-hash/rust/src/lib.rs) — Rust impl.
- [ostrakon-hash/typescript/ostrakon_hash.ts](../../../ostrakon-hash/typescript/ostrakon_hash.ts) — TS impl.
- [ostrakon-hash/java/src/](../../../ostrakon-hash/java/src/) — Java impl, uses [common/java/com/ostrakon/common/Keccak.java](../../../common/java/com/ostrakon/common/Keccak.java).
- [ostrakon-hash/conformance/vectors/](../../../ostrakon-hash/conformance/vectors/) — KAT vectors driving cross-language conformance.
- [ostrakon-hash/conformance/scripts/generate_ostrakon_hash.py](../../../ostrakon-hash/conformance/scripts/generate_ostrakon_hash.py) — vector generator (Python reference).
- [ostrakon-hash/benchmarks/](../../../ostrakon-hash/benchmarks/) — `bench.py` and its captured `python.txt`; provenance rules in its README.
- [ostrakon-hash/latex/](../../../ostrakon-hash/latex/) — whitepaper LaTeX (complete paper; its `README.md` still calls it a scaffold — documentation drift tracked by remediation task T3.12).

## Cross-language consistency checks

After any change affecting wire/encoding/digest behavior:

1. Generate N hashes in Python from a fixed corpus; emit raw 73-byte hex, Base64URL, and Crockford forms.
2. In each other language, decode both encoded forms and assert the resulting 73-byte arrays equal Python's.
3. Re-encode in each language and assert strings round-trip identically.

Python is right by [authority order](#authority-order). Run `bash tools/conformance/run.sh` to do this automatically.

## Anti-patterns specific to this repo

- Don't re-vendor Keccak inside `ostrakon-hash/c|cpp|java/`. Use [common/](../../../common/).
- Don't add new digest lengths or hash primitives without updating the whitepaper and every language. SHAKE-256 with 64-byte output is the contract.
- Don't widen the variant set beyond `0x03` without a whitepaper update — adding a variant is an ABI break.
- Don't use the timestamp bytes for content equality. They're provenance, not identity.
- Don't replace the SHAKE-256 implementation with a faster stream cipher or "equivalent" hash. The Keccak choice is normative.
- Don't relax the Crockford pad-bit check for OstrakonHash's 117-char encoding: the low 1 bit of the final character must be zero (OstrakonID's analogue is the low 2 bits of its 66th character).

## When you're done

In the PR description / commit summary, name explicitly:

- Which language(s) changed.
- Whether this was a spec change (and if so, that whitepaper + all impls were updated).
- Whether benchmark files were refreshed.
- Test command(s) you ran and that they passed.
- Whether the conformance harness was run and stayed green.
- Whether any [security invariant](../../../CLAUDE.md#security-invariants-do-not-silently-break) was touched — if yes, the PR is `sec(THASH-NNNNN) - ...` (OstrakonHash tickets use the `THASH` prefix) and the release-notes entry has a "Security considerations" section.

If a change is purely internal with no operator impact: state `release-notes: minimal — code-only refactor, identical wire behavior`.
