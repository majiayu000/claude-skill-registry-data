---
name: ostrakon-conformance
description: This skill should be used when the user wants to "run the conformance harness", "regenerate KAT vectors", "add a new conformance test", "debug a cross-language mismatch", "fix a failing conformance runner", "skip a language in conformance", "update conformance for a new variant", "add a hybrid_*.json vector", "flip a language to hybrid-supported", "add a seal encrypt record", "pin an upstream (ACVP / Wycheproof) vector", "run the canaries", or any task that touches tools/conformance/, the per-language runners, or the JSON KAT vectors under ostrakon-id/conformance/vectors/, ostrakon-hash/conformance/vectors/, and ostrakon-seal/conformance/vectors/.
version: 1.16.0
created: 2026-05-20T00:00:00Z
updated: 2026-12-07T01:00:00Z
---

# ostrakon-conformance — Cross-language KAT harness

The conformance harness is the single quality signal that catches polyglot drift. It's part of the merge gate: `.github/workflows/conformance.yml` runs only when dispatched by hand (owner rule: no automatic GitHub Actions, TESS-00081; dispatch it on the PR branch before merging), its `cross-language` job runs the full eight-language harness via `bash tools/check/all.sh harness` (blocking, no `continue-on-error`), and the `verdict` job — the one required check — aggregates it with lint, validators and every port's unit suite (TESS-00040) and should be the first thing you run when changing wire/encoding/generator behavior. See umbrella discipline in [../../../CLAUDE.md](../../../CLAUDE.md).

## Layout

- **Entrypoint**: [tools/conformance/run.sh](../../../tools/conformance/run.sh)
- **Judge (TESS-00061)**: [tools/conformance/judge.py](../../../tools/conformance/judge.py). For **every** OstrakonID/OstrakonHash runner — Python, Go and Rust (TESS-00061), C, C++, TypeScript, Java and CPython (TESS-00068); `judged_lang()` in `run.sh` — the runner only **reports** one line per record — `<name> ok <value>…`, `<name> err <CLASS> [why]` or `<name> unsupported <why>` — and `run.sh` pipes it through `judge.py records <vector>`, which owns the expected values and the closed error enum (`INVALID_ENCODING`, `UNKNOWN_VARIANT`, `HLC_DRIFT`; anything else is `err UNMAPPED` / `err HARNESS` and FAILs) and prints the PASS/FAIL/SKIP lines `run.sh` counts. A judged runner that prints PASS/FAIL/SKIP itself, reports a record twice, names an unknown record or omits one FAILs. The C, C++ and Java runners parse no JSON: `run.sh` pipes `judge.py feed <vector>` (one pre-parsed input line per record, `<name> <op> key=value…`, every string as the hex of its UTF-8 bytes, no expected value) into the runner invoked with `-` (`fed_lang()` in `run.sh`), so a missing key reaches the runner as a missing field and is reported `err HARNESS`, never a skipped comparison. The OstrakonMark runners (Python `python/mark_runner.py`, Rust `ostrakon_mark_runner`, Go `go/ostrakon_mark_runner` (TMARK-00017), TypeScript `typescript/mark_runner.ts`) report the same way to `judge.py mark-records`, whose rules live in `mark_judge.py` (closed enum: the 13 SPEC §10 codes; TMARK-00015). Seal runners keep their own path (the runner asserts `error_kind`; `encrypt` records go through `seal_encrypt_judge.py`), and so do the v2 draft ops. Pinned totals are checked by `judge.py totals verify|update` (the code stays in `expected.py`); `validator:conformance-judge` self-tests the judge.
- **Runners**: [tools/conformance/<lang>/](../../../tools/conformance/) — one per language: python (`python/python_runner.py`), c, cpp, go, rust, typescript, java, cpython (`cpython/conformance_runner.py`). OstrakonSeal has dedicated runners **only** for c (`c/ostrakon_seal_runner.c`), go (`go/ostrakon_seal_runner/`) and rust (`rust/src/bin/`); the Python runner handles seal ops itself. C++/TypeScript/Java/CPython ext have **no** ostrakon-seal runner, so the harness **skips** the OstrakonSeal vector directory for them (they run ostrakon-id/ostrakon-hash only). There is no Python-runner fallback for OstrakonSeal.
- **Vectors**:
  - OstrakonID: [ostrakon-id/conformance/vectors/](../../../ostrakon-id/conformance/vectors/)
    - `decode.json` — 41-byte hex → field decomposition
    - `encode_b64url.json`, `decode_b64url.json` — Base64URL round-trip
    - `encode_crockford.json`, `decode_crockford.json` — Crockford Base32 round-trip
    - `invalid.json` — malformed inputs, expected per-impl errors (includes OstrakonSeal `0x04` cross-rejection). Since TID-00024 it also carries non-ASCII Crockford records (U+0131, U+017F, U+00DF) in two shapes — 66 code points and 66 UTF-8 bytes — so both code-point-counting and byte-counting ports reach their character check. This file is written as **raw UTF-8** (`ensure_ascii=False`) because the C/C++ runners' minimal JSON scanners do not decode `\uXXXX`; runners must read it as UTF-8 (the Python runners pass `encoding="utf-8"`).
    - `hlc_overflow.json` — HLC counter saturation regression (PQID-00001, historical prefix)
    - `hlc_drift.json` — 60 s HLC drift-bound records (TESS-00009 / TP-043; the CPython runner SKIPs them, see `expected.json`)
    - `min_timestamp.json` — `MIN_TIMESTAMP_MS` helper vectors (PQID-00013, historical prefix)
  - OstrakonHash: [ostrakon-hash/conformance/vectors/](../../../ostrakon-hash/conformance/vectors/) — `tessera_hash_{decode,decode_b64,decode_crockford,encode_b64,encode_crockford,hash_only,verify,invalid}.json` (frozen pre-rename file names). Includes OstrakonSeal `0x04` cross-rejection in `tessera_hash_invalid.json`.
  - OstrakonSeal: [ostrakon-seal/conformance/vectors/](../../../ostrakon-seal/conformance/vectors/)
    - `decrypt.json` — KAT round-trip for suites 0x01/0x02
    - `ad_binding.json` — positive + negative AD binding
    - `peek_header.json` — structural header parsing
    - `invalid.json` — bad variant, bad suite, truncated, AD mismatch; TSEAL-00103 appended `variant_0x06_rejected` and a v2 draft-00 profile-`0x01` envelope through `peek_header` and `decrypt` (`UNKNOWN_VARIANT`; the envelope bytes are pinned verbatim in `generate.py`, whose `--check` asserts only structure and v1 rejection; a v2 draft test re-opens it); TSEAL-00067 appended one-bit flips in every envelope region for suite `0x02` (header CTR and first commit byte for `0x01`) and tampered seeds, all `DECRYPT_FAILED`
    - `commitment.json` — UtC tag KATs (TSEAL-00067 appended three records with a real 16-byte header). The runners' `utc_commit` op recomputes HMAC-SHA3-256 itself, so each port's **unit suite** also feeds every record to the library's own commitment function (Go `commitment_test.go`, Rust `commitment_tests.rs`, Java `testKATCommitment`, C `ostrakon_seal_test_utc_commit` under `OSTRAKON_SEAL_TEST_SEAMS`); see [ostrakon-seal/conformance/README.md](../../../ostrakon-seal/conformance/README.md#commitment-through-the-library-tseal-00067)
    - `min_timestamp.json` — shape-based helper vector
    - `kyberslash_regression.json` (1 record, append-only; file name historical) — functional ML-KEM decapsulation-rejection negative KAT; not KyberSlash coverage and nothing about timing (the timing-histogram gate was retired by TSEAL-00086, T7.8)
    - `hybrid_decrypt.json` (4 records) — KAT round-trip for hybrid suite `0x06`
    - `hybrid_ad_binding.json` (15 records) — hybrid AD binding positive + negative; TSEAL-00067 appended one-bit flips of `hybrid_positive_a` in every region and two tampered seeds (ML-KEM `d` bit, X25519 scalar bit), all `DECRYPT_FAILED`
    - `hybrid_peek_header.json` (1 record) — hybrid header parse
    - `key_interchange.json` (9 records, TSEAL-00056) — seed → public key (0x01/0x02/0x06), one seed-only envelope every port must open, `BAD_KEY` for expanded-only keys and for a seed paired with a foreign public key (TSEAL-00067 added a hybrid seed with a foreign X25519 half), the 86-byte seed-only PKCS#8. Not a `hybrid_*` file: every seal runner must handle its suite-`0x06` records. Runners load private keys from `private_key_seed_hex`; the expanded `private_key_hex` is legacy material
    - `key_id.json` (5 records, TSEAL-00058) — key identifier `SHA-384("ostrakon key id v1" ‖ suite ‖ pk)` for `0x01`, `0x02` (same pk, different id) and `0x06`, the `UNKNOWN_SUITE` rejection (`key_id_should_fail`) and the AD routing-hint recipe end to end (`key_id_route`). Consumed by the Python, Go and Rust seal runners; the **C runner SKIPs every record by op (`key_id`, `key_id_should_fail`, `key_id_route`)** (C is conformance-only and has no key-id API), and `expected.json` allow-lists those SKIPs
    - `encrypt.json` (18 records) and `hybrid_encrypt.json` (12 records, a `hybrid_*` file; TSEAL-00067 added ML-KEM coefficients equal to q at the first and last position to both, `BAD_KEY`) — TSEAL-00063 encrypt direction, **inputs only**. Op `encrypt`: the seal runner encrypts the record twice through its port's public API with fresh OS randomness and prints only `ENC <name> <env1> <env2>`; `run.sh` pipes that output into [tools/conformance/seal_encrypt_judge.py](../../../tools/conformance/seal_encrypt_judge.py), which checks every header field against the inputs, exact length and on-wire AD, distinct KEM ciphertexts (and X25519 ephemerals for `0x06`) and a Python-reference decrypt of both envelopes. Op `encrypt_should_fail`: the runner must refuse with the record's error class — `BAD_KEY` (suite/key mismatch, ML-KEM-1024 coefficient ≥ q, low-order X25519 half), `UNKNOWN_SUITE` or `INVALID_LEN`. A runner must never accept injected encapsulation randomness
    - `upstream_import.json` (52 records, TESS-00053) — Wycheproof key-import cases derived from [tools/upstream-vectors/](../../../tools/upstream-vectors/) by `generate.py`: ops `keypair_from_seed`, `encrypt_should_fail` (`BAD_KEY`: unreduced or wrong-length ML-KEM keys, low-order X25519 recipient halves), `decrypt_should_fail` (low-order X25519 ephemeral → `DECRYPT_FAILED`) and `private_key_import_should_fail` (`BAD_KEY`). Consumed by the Python, C, Go and Rust seal runners; frozen like every shipped vector
    - `unit/encrypt_kat.json` (6 records, op `encrypt_kat`) — byte-exact encrypt KATs with fixed KEM randomness and X25519 ephemeral. **Not harness input** (`run.sh` does not read `unit/`); replayed only through private test seams in the Python, Go, Rust and C unit suites and by `generate.py --check`
  - OstrakonSeal v2 **draft** (TSEAL-00070): [ostrakon-seal/conformance/vectors-v2-draft/](../../../ostrakon-seal/conformance/vectors-v2-draft/) — `keys`, `seal`, `open`, `open_should_fail` (structural/limit negatives, tamper matrix via `envelope_segments`, profile/key mismatch, padding, signer), `inspect`, `rewrap`, `padme`, `upstream_hpke` (Wycheproof `hpke_mlkem1024_encap` keys), `epoch` (epoch bundles, TSEAL-00078: expired, not-yet-valid, wrong-identity and tampered bundles, epoch opens, re-wrap to an archive key), written by `ostrakon-seal/conformance/scripts/generate_v2_draft.py` (`--check` is `validator:seal-v2-draft-vectors`; regeneration re-seals, so whole-file diffs are expected; `--write --append` keeps shipped records byte for byte and appends new ones, and since TSEAL-00111 refuses, writing nothing, when a kept record drifts from two independent generations — deterministic values, fixed envelopes, `envelope_segments` cut points and literal deltas exactly, random values by type and length — or the result fails the Python runner; self-test `matrix:seal-v2-draft-append`, CI job `seal-v2-matrix`). `signed_kat.json` (TSEAL-00077, V2.7) is harness input but **not** written by that script: byte-exact signed envelopes and the forwarded-, stripped- and swapped-signature rejects come from the Rust `#[cfg(test)]` seam `v2::derand` (SHA-512 stream for every random draw, ML-DSA-87 `rnd = 0^32`; `cargo test --lib signed_kat` fails on drift, `OSTRAKON_SEAL_V2_WRITE_SIGNED_KAT=1` rewrites), its signatures are recomputed by Go's `go/v2/signed_kat_test.go`, and `--check` runs the Python runner over it. The seam must stay `cfg(test)`-only: putting `derand` behind a Cargo feature (`test-hooks` included) is forbidden, because it would make fixed randomness runner-reachable (TSEAL-00063). **Unfrozen** until V2.12: `check_vector_freeze.py` matches only `conformance/vectors/`, so the sibling draft directory is never compared, and moving a frozen file into it is a removal and fails; the pins live in the `"_draft"` section of `expected.json`, which `check-expected-growth.sh` holds to no-shrink since TSEAL-00103 unless a `[[draft_shrink]]` entry in `tools/conformance/freeze-exceptions.toml` names the (language, file), a decision and a reason (a language may drop out only if all its files are listed; only an entry that is new against the base ref's `freeze-exceptions.toml` excuses a shrink, and a new entry whose pin did not shrink fails as stale; an entry already present at the base excuses nothing and only warns, so `main` compared with itself stays green). `run.sh` feeds the top level to the seal runners listed in `v2_draft_supported()` — **Python, Go and Rust** (TSEAL-00073; the fifteen `v2_*` ops, plus six `v2_epoch_*` ops in Python and Go since TSEAL-00078, in `tools/conformance/python/seal_v2_ops.py`, `tools/conformance/go/ostrakon_seal_runner/v2.go` and `tools/conformance/rust/src/seal_v2.rs`, each on its port's public v2 API, judging themselves). Go passes every draft record; the Rust runner SKIPs the profile-`0x02` records (the library returns `Unsupported`, TSEAL-00069), the 47-byte signer-kid record (the Rust API types a kid `[u8; 48]`) and every `epoch.json` record (Rust epoch support is a follow-up), names allow-listed in the `"_draft"` section of `expected.json`. **Cross-port matrix** [tools/conformance/seal_v2_matrix.py](../../../tools/conformance/seal_v2_matrix.py): each seal runner's `--v2-seal <cases.json>` mode seals the `v2_seal_open` cases of `seal.json` (profile `0x02` in Python, Go, Rust and, since TSEAL-00114, C; TSEAL-00103), twice, with the file key, salt and every HPKE_ENC required to differ (sealer freshness) (printing `SEALED <name> <hex>`), and every port opens every sealer's envelopes as `v2_open` records whose expectations come from the Python reference, never from the sealer (4 × 4 cells). `bash tools/check/all.sh matrix` runs it (`matrix:seal-v2`) plus the Go ↔ Python interop test with `OSTRAKON_SEAL_V2_INTEROP=require` (`matrix:seal-v2-go-interop`); CI job `seal-v2-matrix`, wired into `verdict`, on every dispatch of the gate (manual-only, TESS-00081).github/`. `unit/seal_kat.json` is not harness input: byte-exact sealing KATs replayed only through the Python module-private seams.
  - OstrakonMark: [ostrakon-mark/conformance/vectors/](../../../ostrakon-mark/conformance/vectors/) — spec v0.2 files `context`, `kmac`, `allocate`, `pattern`, `score`, `false_match`, `ff1`, `text`, `invalid`, generated by the Python reference `python/gen_vectors.py` (TMARK-00009; set completed by TMARK-00012, T4.7; pre-1.0, rewritable until spec v0.2 is accepted, T4.11) and replayed in full by the Python, Rust (TMARK-00010), Go (TMARK-00017) and TypeScript (TMARK-00011) suites; the v0 `*_v0.json` files were deleted in TMARK-00010. They are in the harness since TMARK-00015 (T4.8): `run.sh` lists the directory in `VECTOR_DIRS` and feeds it to the languages with a mark runner (`mark_runner_cmd()`: Python, Rust, Go (TMARK-00017, T4.10), TypeScript; C, C++, Java and CPython skip it), with totals pinned per language and file in `expected.json` (the Rust runner's three and the Go runner's two `unsupported` `invalid.json` records are allow-listed). They stay rewritable: `[[unfrozen]]` in `tools/conformance/freeze-exceptions.toml` exempts them from the freeze check and `expected.py grow` ignores their pins, until T4.11. The statistical Python tests are marked `slow` and run in the `all.sh` stage `slow` (CI job `mark-slow`).
- **Agent guard-rail (TESS-00043)**: the committed [.claude/settings.json](../../settings.json) denies the Edit/Write/NotebookEdit tools on `/*/conformance/vectors/**`. Append records by running the project's generator script, never by hand-editing a vector file. The rule binds only Claude's file tools, not shell commands; `tools/scripts/check-vector-freeze.sh` and the `verdict` merge gate in `conformance.yml` remain the controls.
- **Generators** (Python reference; default is a dry run, `--write` rewrites, records are append-only): [ostrakon-id/conformance/scripts/generate.py](../../../ostrakon-id/conformance/scripts/generate.py), [ostrakon-hash/conformance/scripts/generate_ostrakon_hash.py](../../../ostrakon-hash/conformance/scripts/generate_ostrakon_hash.py), [ostrakon-seal/conformance/scripts/generate.py](../../../ostrakon-seal/conformance/scripts/generate.py) (`--check` verifies the shipped seal files; `tools/check/all.sh` runs it as `validator:seal-generator`).
- **Upstream vector subsets (TESS-00053)**: [tools/upstream-vectors/](../../../tools/upstream-vectors/) — NIST ACVP-Server and C2SP Wycheproof files pinned by commit and SHA-256 in `manifest.json`, with the derived subsets in `data/`. `validator:upstream-vectors` (`python3 -I -B tools/upstream-vectors/extract.py --verify`) re-checks them offline; `common/c` (`make -C common/c kat`), `common/java` (`unit:java:common`), the seal `upstream_import.json`, the v2 draft Python, Go and Rust payload tests (Wycheproof chunked encryption), the Python and Rust v2 HPKE tests and the draft `upstream_hpke.json` (Wycheproof `hpke_mlkem1024_decrypt` / `_encap`; the encap subset keeps every field, the draft generator reads only `pkRm`) consume them, and since TSEAL-00113 the IETF draft-ietf-hpke-pq-05 KEM `0x0051` vector (`hpkewg/hpke-pq` at tag `draft-ietf-hpke-pq-05`, `hpke-pq-mlkem1024-p384.txt`; `--verify` re-checks its HPKE key schedule with the stdlib) feeds the Python, Go and Rust v2 unit tests and two profile-`0x02` records of `upstream_hpke.json`. Moving a pin: first change `commit` and `sha256` in `manifest.json`, then `--fetch` into a fresh empty directory, `--from DIR --write`, re-run `make -C common/c kat` and `make -C common/java test`, then regenerate the seal vectors (new records only).
- **Canaries (TESS-00052)**: [tools/invariants/](../../../tools/invariants/) — `canaries.toml` lists one anchored mutant per (project, Tier 1 port, invariant), including 47 OstrakonSeal v2 canaries over 12 v2 invariants in the Python, Go, Rust and C v2 code (TSEAL-00103) with the tests or vectors that must kill it; several killers run conformance vectors through a runner (`invalid.json`, `tessera_hash_verify.json`, seal `invalid.json`). `all.sh canaries` (CI job `canaries`) runs them for Python, Go, Rust and C; `validator:canary-manifest` (`run_canaries.py --check`) fails when an anchor no longer matches. When you move code or rename a vector file a canary names, update `canaries.toml` in the same PR.
- **Schema docs**: [ostrakon-id/conformance/README.md](../../../ostrakon-id/conformance/README.md), [ostrakon-seal/conformance/README.md](../../../ostrakon-seal/conformance/README.md), [tools/conformance/README.md](../../../tools/conformance/README.md).

## Hybrid suite `0x06` skip logic

`tools/conformance/run.sh` filters `hybrid_*.json` vector files per language via [`hybrid_supported()`](../../../tools/conformance/run.sh):

```bash
# as in run.sh (comments added here): python TSEAL-00021, rust TSEAL-00028, go TSEAL-00029, c TSEAL-00030
hybrid_supported() {
    case "$1" in
        python) return 0 ;;
        rust)   return 0 ;;
        go)     return 0 ;;
        c)      return 0 ;;
        *)      return 1 ;;
    esac
}
```

C++, TypeScript and the CPython ext implement hybrid at library level (TSEAL-00031/00032/00034) but have no seal runner, so the harness skips every seal vector for them; their own unit suites consume `hybrid_*.json`. Java (TSEAL-00033, not planned: Java is conformance-only, see [docs/NOT-DOING.md](../../../docs/NOT-DOING.md)) has no hybrid and must reject suite `0x06` as `UNKNOWN_SUITE`. When adding a language to the harness hybrid contract: (1) implement hybrid in the language, (2) update the language's conformance runner to accept 96-byte seeds (the standard runners hard-coded `len(seed) != 64`), (3) flip the language's `hybrid_supported()` entry, (4) re-pin with `OSTRAKON_CONFORMANCE_UPDATE_EXPECTED=1` and check that the only `expected.json` change is the new `hybrid_*.json` entries for that language (four files since TSEAL-00063 added `hybrid_encrypt.json`, which also needs the runner's `encrypt` / `encrypt_should_fail` ops).

## Expected totals (pinned, not prose)

The harness pins its own totals in [`tools/conformance/expected.json`](../../../tools/conformance/expected.json) (TESS-00035): per language and vector file, the exact PASS and SKIP counts and the `skip_ids` allow-list. `run.sh` fails when a count differs, a SKIP is not allow-listed, a runner SKIPs an unknown op, or a vector file is unpinned/missing. Do **not** write PASS totals into docs, skills or whitepapers — point at the harness output or `expected.json`.

C++, TypeScript, Java, CPython ext have no ostrakon-seal runner, so they **skip the OstrakonSeal vector directory entirely** (they run ostrakon-id/ostrakon-hash only). Only python/c/go/rust run OstrakonSeal conformance.

After appending vectors: `OSTRAKON_CONFORMANCE_UPDATE_EXPECTED=1 bash tools/conformance/run.sh`, review the `expected.json` diff (only the new records' files should move, and only upward), commit it with the vectors. `tools/scripts/check-expected-growth.sh <base>` (run by `conformance.yml` when it is dispatched) rejects any pin that shrinks.

## Run it

```bash
# Full harness (8 languages × 3 projects: ostrakon-id + ostrakon-hash + ostrakon-seal)
bash tools/conformance/run.sh

# Skip slow toolchains locally — useful when CPython ext or Java JDK isn't installed
OSTRAKON_CONFORMANCE_SKIP="cpython java" bash tools/conformance/run.sh

# Per-language manual run (Python shown; prints PASS/FAIL/SKIP <name> per record)
python3 tools/conformance/python/python_runner.py ostrakon-id/conformance/vectors/decode.json
```

Exit code 0 = all languages green and every count matches `expected.json`. 1 = a runner failed or a pin mismatched (`EXPECTED MISMATCH` / `UNKNOWN OP` lines name the language, file and records). 2 = a build failed (the build log is printed on stderr). Each run uses a private `mktemp -d` work directory, so concurrent runs are safe.

## When to update vectors

You **regenerate vectors** when:

- A new variant byte is allocated (allocation table: security invariant 3 in [../../../CLAUDE.md](../../../CLAUDE.md#security-invariants-do-not-silently-break)).
- A new encoding length / form is added.
- An error message or error-code mapping changes for `invalid.json`.
- A new property is being asserted (e.g., monotonicity under a specific clock pattern).

You **don't** regenerate when fixing a per-language bug that brings an outlier back to the spec — the vectors are already right; the outlier was wrong.

### Regeneration workflow

1. Land the change in the Python reference first (`ostrakon-id/python/ostrakon_id.py` or `ostrakon-hash/python/ostrakon_hash.py`).
2. Use the Python reference to emit the new records with the project's generator (see **Generators** above): dry run first, then `--write`. Regeneration may only **append** records or add files.
3. Commit the regenerated JSON **verbatim** — don't reformat. Vector files are byte-pinned by design. Then run `bash tools/scripts/check-vector-freeze.sh` before committing (base = merge-base with `origin/main`; `--last-tag` for releases). It keys records by project + file stem + `name` (dict-shaped files by top-level member), so moving a file inside its project's `vectors/` tree is fine but editing, reshaping or removing a record fails. Removal needs an `[[exception]]` with a decision link in `tools/conformance/freeze-exceptions.toml`; edits are never exempt (withdraw + append under a new name). OstrakonMark is `[[unfrozen]]` (pre-1.0) until spec v0.2 is accepted (T4.11). Self-test: `bash tools/scripts/tests/test-check-vector-freeze.sh`.
4. Run `bash tools/conformance/run.sh` until all languages pass against the new vectors.
5. Re-pin the totals: `OSTRAKON_CONFORMANCE_UPDATE_EXPECTED=1 bash tools/conformance/run.sh`, then commit `tools/conformance/expected.json` with the vectors (pins may only grow).
6. If a language can't pass without a port: do the port. Don't widen the vector to accept the outlier's output.

## When to add a new vector

For any bug fix or new feature: add at least one positive and one negative KAT entry that would have caught the bug. Specifically:

- **Variant byte work** → entry in `invalid.json` for each newly-reserved byte (OstrakonID and OstrakonHash decoders both).
- **Encoding work** → entry in the relevant encode/decode file with the exact string and 41/73-byte payload.
- **Generator work (timing, locking, drift)** → entry in `hlc_overflow.json` or a new file documented in the conformance README.
- **Helper functions** (`min_timestamp` style) → dedicated vector file, indexed in the conformance README.
- **OstrakonSeal encrypt behaviour** → an `encrypt` record (inputs only; the judge checks the output) or an `encrypt_should_fail` record in `encrypt.json` / `hybrid_encrypt.json`. Byte-exact encrypt output belongs in `unit/encrypt_kat.json`, never in a harness file.
- **Upstream-derived cases** → change the subset rule in `tools/upstream-vectors/extract.py`, re-derive, then append through `generate.py`.

## Schema reminder

Each vector file is a JSON array of records. Field names vary by op; the common ones (comments are annotations, not JSON):

```json
{
  "name": "unique within the file; the freeze check keys records by it",
  "op": "decode | encode_b64url | encode_crockford | validate_invalid | decrypt | ...",
  "input_hex": "...",          // binary input
  "input_str": "...",          // encoded-string input
  "input_kind": "binary_hex | b64 | crockford",   // validate_invalid records
  "expected": { },             // decode: field decomposition
  "expected_str": "...",       // encode ops
  "expected_error": "UnknownVariant | InvalidEncoding | ...",   // OstrakonID/OstrakonHash negatives
  "error_kind": "DECRYPT_FAILED | BAD_KEY | UNKNOWN_SUITE | ..." // OstrakonSeal negatives
}
```

For every OstrakonID/OstrakonHash runner `judge.py` compares the reported error class with the record's `expected_error` / `expects_error` through the closed enum (TESS-00061 for Python, Go and Rust; TESS-00068 for C, C++, TypeScript, Java and CPython, closing `harness-core-4` and T7.1); a library error the runner cannot map is `err UNMAPPED` and FAILs. The seal runners assert `error_kind`.

**Runners report, the library decides (TESS-00058).** A runner hands every input to the library under test and reports what came back; it never decides a reject itself. Binary reject records go to the port's binary entry point with the bytes as given (C++ `ostrakon_id::from_bytes(data, n)` / OstrakonHash `from_bytes`, TypeScript `decode()`, Java constructors, CPython `validate()` / `ostrakon_hash_validate()`), with no runner-side length or variant test; text-form reject records go to the text decoder alone, never chained into `decode()`; a missing record key is a FAIL, never a skipped comparison; the CPython runner exits 2 unless the compiled `ostrakon_id_ext` is loaded. The one exception is the C runner, which still pre-checks lengths because the C ABI takes fixed-size buffers with no length argument. Do not add runner-side checks back. Detail: [tools/conformance/README.md](../../../tools/conformance/README.md#runners-report-the-library-decides-tess-00058).

OstrakonHash op-name strings in the `op` field are `tessera_hash_*` (e.g. `tessera_hash_decode`, `tessera_hash_encode_b64`); these must match the dispatch keys in every runner exactly. The op names and the `tessera_hash_*.json` vector file names keep their pre-rename prefix on purpose: they are frozen vector content (TESS-00039 renamed the project to Ostrakon but moved vector files only with their directory, byte-identical). `tools/scripts/check-vector-freeze.sh` maps the old project directories to the new ones (the `[[project_move]]` entries in `tools/conformance/freeze-exceptions.toml`) when the base ref predates the move. Refer to [ostrakon-id/conformance/README.md](../../../ostrakon-id/conformance/README.md) for the authoritative schema.

## Debugging a red runner

1. `bash tools/conformance/run.sh 2>&1 | tee "${TMPDIR:-/tmp}/conf.$$.log"`
2. Find the first failing record — `run.sh` prints `[<lang>] <file>:` followed by the `FAIL <name> <detail>` lines (from `judge.py` for every OstrakonID/OstrakonHash run — run `<runner> <vector> | python3 tools/conformance/judge.py records <vector>` by hand, or `python3 tools/conformance/judge.py feed <vector> | <c|cpp|java runner> - | python3 tools/conformance/judge.py records <vector>` for the fed runners, to see the raw report next to the verdict; from `judge.py mark-records` for the OstrakonMark runs; otherwise from the runner itself; the Python seal runner's detail is `got=<x> want=<y>`); `HARD FAILURE`, `COUNT MISMATCH`, `UNKNOWN OP` and `EXPECTED MISMATCH` lines name a structural problem instead.
3. Open the offending vector. Compare against the Python reference output for the same input.
4. If Python disagrees with a shipped vector: the reference has regressed — fix Python. Shipped records are frozen; never regenerate them to match new output.
5. If Python matches the vector but another language disagrees: fix that language. Per the authority order in [../../../CLAUDE.md](../../../CLAUDE.md#authority-order-when-sources-disagree), Python is right.
6. After the fix, re-run the full harness — don't trust a single-language pass.

## Skipping locally

`OSTRAKON_CONFORMANCE_SKIP="lang1 lang2 ..."` — space-separated language ids matching subdirs of `tools/conformance/`. Useful when:

- CPython extension isn't built (`cpython`).
- Java toolchain not installed (`java`).
- TypeScript deps not installed (`typescript`).

**CI skip shape.** `.github/workflows/conformance.yml` runs the harness with **no** skips: all eight languages, blocking (TESS-00040 removed the old alpha step and the `continue-on-error` full-8 step). Never add `OSTRAKON_CONFORMANCE_SKIP` to CI; a language that cannot be green yet goes in `tools/check/known_red.txt` with a ticket and an expiry. Locally, `OSTRAKON_CONFORMANCE_SKIP` or `bash tools/check/all.sh --langs "python go" harness` narrow a quick loop. Unknown skip tokens produce a WARNING. The summary table has a SKIP column (doc pseudo-records + records a runner cannot execute).

## When you're done

In the PR / commit summary, name:

- Vector files touched (path + brief).
- New positive/negative records added.
- Output of `bash tools/conformance/run.sh` (paste the green tail).
- Whether the Python reference was the source of the new vectors (it should be).
- That `tools/scripts/check-vector-freeze.sh origin/main` passed.

Ticket prefixes: `TID` (OstrakonID), `THASH` (OstrakonHash), `TSEAL` (OstrakonSeal), `TMARK` (OstrakonMark), `TESS` (harness, CI, cross-project). The commit-msg hook (`.githooks/commit-msg`) rejects any other prefix.

If a PR changes vectors but doesn't touch Python first, that's a process bug — block on it.
