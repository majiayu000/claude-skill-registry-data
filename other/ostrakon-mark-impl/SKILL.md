---
name: ostrakon-mark-impl
description: This skill should be used when the user wants to "add an OstrakonMark feature", "port OstrakonMark across languages", "change the OstrakonMark wire format", "add an OstrakonMark profile", "regenerate OstrakonMark vectors", "fix an OstrakonMark cross-language mismatch", "audit OstrakonMark invariants", "work on the TesseraMark redesign", "implement spec v0.2 / Tardos scoring", "touch KMAC256 or FF1 in OstrakonMark", "add the OstrakonMark Go port", or any request that touches variant byte 0x05, the 16-byte mark record, profiles TM24–TM64, the keyed check/binding tags, the A/B segment channel, accusation or false-match math, or the polyglot implementations under ostrakon-mark/.
version: 1.7.0
created: 2026-12-04T00:00:00Z
updated: 2026-12-06T12:00:00Z
---

# ostrakon-mark-impl — Working on OstrakonMark (variant `0x05`)

OstrakonMark (formerly TesseraMark) is a **keyed compact forensic mark**: a 24–64-bit keyed
permutation of a per-asset allocation index, carried in a low-bandwidth A/B channel, with a keyed
check tag, a server-side binding tag and a 16-byte storage record under variant byte `0x05`. It is
the family's **first keyed format**. It is **experimental and pre-1.0**: the project
[CLAUDE.md](../../../ostrakon-mark/CLAUDE.md) is authoritative for its status and invariants. The
umbrella discipline is in [../../../CLAUDE.md](../../../CLAUDE.md).

## Read first

1. [ostrakon-mark/CLAUDE.md](../../../ostrakon-mark/CLAUDE.md): status, invariants, dependencies,
   commands.
2. [docs/decisions/2026-12-04-tesseramark-admission.md](../../../docs/decisions/2026-12-04-tesseramark-admission.md):
   conditional admission, the Phase 4 conditions, D7 = option A.
3. [docs/remediation-plan-2026-12-04.md](../../../docs/remediation-plan-2026-12-04.md) Phase 4
   (T4.1–T4.11). Find the task your change belongs to.
4. [ostrakon-mark/SPEC.md](../../../ostrakon-mark/SPEC.md) (v0.2 draft, the target; implemented by
   the Python reference since TMARK-00009, the Rust port since TMARK-00010 and the TypeScript port
   since TMARK-00011), [docs/spec-v0.md](../../../ostrakon-mark/docs/spec-v0.md) (v0, history: no
   port implements it) and [RATIONALE.md](../../../ostrakon-mark/RATIONALE.md).

## Rules that override habit

- **Never present a decode or score as evidence.** The **Python reference implements spec v0.2**
  ([SPEC.md](../../../ostrakon-mark/SPEC.md), TMARK-00004 design, TMARK-00009 code: profile MS40
  `0x06`, PRP MODE `0x01` KMAC256 Feistel / `0x02` FF1-AES-256, per-session pattern, scoring only,
  the v0.2 record and text form) and no longer contains the v0 codec. The **Rust (TMARK-00010), Go
  (TMARK-00017) and TypeScript (TMARK-00011) ports implement v0.2 too**, byte-identical on every v0.2
  vector; no port
  implements v0 ([docs/spec-v0.md](../../../ostrakon-mark/docs/spec-v0.md), history only), whose §5.2
  accusation bound is invalid (`mark-design-0`) and whose §4.4 whitening allows one-cycle re-stamping
  (`mark-design-1`). [python/test_v0_flaws.py](../../../ostrakon-mark/python/test_v0_flaws.py) has
  flipped: its three properties (one-cycle re-stamp, repeated-cycle calibration, two-colluder
  tracing) run against the real v0.2 reference through `V02Scheme` and pass; any new scheme or
  profile gets an adapter there and must pass the same contract. A v0.2 `Score` with
  `accusable=True` is still not an accusation (SPEC §5.5 is suspended). The Go port (T4.10,
  TMARK-00017) runs the same three properties in `go/flaws_test.go`. The v0.2 two-colluder guarantee (§5.4.1) holds only when every segment of a window fixed in advance is
  read; selective erasure of agreed segments is a stated residual (§8). Do not
  remove the experimental banners from `SPEC.md` or `README.md`, and do not write docs, examples or
  APIs that call a v0 decode an accusation. The banners come off only at the T4.11 exit.
- **D7 = option A is decided.** v0.2 uses per-session Tardos-family patterns, decodes only by
  scoring candidates, and uses `min(1, N · P[Bin(L_cov, 1/2) ≥ j])` (floor `N/2^L`) over
  independent segments. There is no keyless direct decode and no locator layer. Do not propose
  option B, and do not extend the v0 direct decode (spec-v0 §5.1) or whitening (spec-v0 §4.4).
- **D12 is decided.** Python is the complete reference. Rust and Go are Tier 1 (Go landed in T4.10,
  TMARK-00017).
  TypeScript is conformance-only.
- **Do not publish.** Keep `publish = false` (Rust) and `"private": true` (npm), add no Python
  packaging, and create no tag, until Phase 4 exits and the owner items D1/D2/D3 and counsel's
  export determination are closed.
- **Frozen wire labels.** `"TesseraMark v1"`, `"TesseraMark v1 asset key"`,
  `"TesseraMark v1 subkey"` and `"TesseraMark v1 asset tag"` keep the old name on purpose. Never
  rename them.
- **Constant time.** Keyed tags are secret-correlated. Compare them in constant time (umbrella
  invariant 2). Spec v0.2 has no check tag: its only keyed tag is the 256-bit binding tag, verified
  only through `verify_binding` in every port — Python `Mark.verify_binding` (`hmac.compare_digest`,
  TMARK-00009), Rust `Mark::verify_binding` (`ct_eq` with `black_box`, TMARK-00010), TypeScript
  `Mark.verifyBinding` (`node:crypto` `timingSafeEqual`, TMARK-00011), Go `(*Mark).VerifyBinding`
  (`crypto/subtle.ConstantTimeCompare`, TMARK-00017). The v0 check-tag functions
  (`split_word` / `verify_check` / `splitWord`, TMARK-00006/7/8) are gone with v0. Never compare a keyed tag with `==`.
- **Dependencies.** KMAC256 comes from cSHAKE: Rust `sha3` 0.10; Python takes SHAKE256 from
  stdlib `hashlib` and cSHAKE256/KMAC256 from the minimal in-tree sponge
  [python/kmac.py](../../../ostrakon-mark/python/kmac.py), a recorded exception (TMARK-00005:
  neither `hashlib` nor `cryptography` exposes cSHAKE; the permutation is checked against
  `hashlib.shake_256` at import); TypeScript uses its own `keccak.ts`; Go uses stdlib `crypto/sha3` `NewCSHAKE256` (TMARK-00017).
  FF1 uses AES-256 (Rust `aes` 0.9, Python `cryptography` >= 51, `node:crypto`, Go `crypto/aes`).
  Any other crypto source is a `sec(...)` change to umbrella invariant 7.
- **Vectors are pre-1.0 until spec v0.2 is accepted.** `ostrakon-mark/conformance/vectors/` may still be rewritten,
  and this is the only directory in the repo where that is allowed (TMARK-00009 rewrote it for
  v0.2; T4.7, TMARK-00012, completed the set). It becomes append-only like every other project when
  v0.2 is accepted at the Phase 4 exit (T4.11), which also removes its `[[unfrozen]]` entry. Regenerate with the generator.
  Never edit by hand. The v0.2 files carry the plain names; the last v0 files (`*_v0.json`) were
  deleted in TMARK-00010 once no suite read them, and `test_ostrakon_mark.py` fails if one
  reappears.

## Workflow for a change

1. Name the Phase 4 task (T4.x) and the ticket (`TMARK-NNNNN`). Primitive, tag-comparison,
   accusation-math and record changes are `sec(TMARK-…)`.
2. Spec first: edit [SPEC.md](../../../ostrakon-mark/SPEC.md) and the matching
   `ostrakon-mark/latex/sec*.tex` in the same PR (whitepaper, TMARK-00013, T4.9). No TeX toolchain?
   Rebuild with `gh workflow run latex.yml --ref <branch>` and commit `latex/OstrakonMark_Whitepaper.pdf`,
   or say "PDF rebuild pending".
3. Python reference next ([python/ostrakon_mark.py](../../../ostrakon-mark/python/ostrakon_mark.py)).
4. Port to Rust, Go and TypeScript in lockstep. All three are on v0.2 (TMARK-00010, TMARK-00017,
   TMARK-00011) and replay every v0.2 vector file.
5. Regenerate vectors: `cd ostrakon-mark/python && python3 -B gen_vectors.py` writes every v0.2
   file (`context`, `kmac`, `allocate`, `pattern`, `score`, `false_match`, `ff1`, `text`, `invalid` — at
   least one record per SPEC §10 code plus decoder-order, text-form, record-string and range negatives, each `error` produced by replaying the record through
   `gen_vectors.apply_op`). The Python reference is the only generator (TMARK-00005 removed the
   Rust FF1 example); `test_ostrakon_mark.py` fails when a committed file differs from the
   generator output.
6. Run all four suites, then the harness, which covers OstrakonMark since TMARK-00015 (T4.8: Python, Rust,
   Go (TMARK-00017) and TypeScript mark runners report, `judge.py mark-records` decides;
   `bash tools/conformance/run.sh python rust go typescript`).
   After a vector rewrite, re-pin with `OSTRAKON_CONFORMANCE_UPDATE_EXPECTED=1`. `unit:python:ostrakon-mark` deselects the
   statistical tests marked `slow`; `bash tools/check/all.sh --langs python slow` runs them (CI job `mark-slow`):

   ```bash
   cargo test -p ostrakon-mark
   (cd ostrakon-mark/go && go vet ./... && go test -race -count=1 ./...)
   (cd ostrakon-mark/typescript && npm ci && npm test)
   (cd ostrakon-mark/python && python3 -B -m unittest test_ostrakon_mark test_v0_flaws)   # ~1 CPU-minute + ~15 s; all must pass (no expected failures)
   ```

7. Write the release note in
   [ostrakon-mark/docs/release-notes/](../../../ostrakon-mark/docs/release-notes/CHANGELOG.md) and
   add a CHANGELOG line. Update `ostrakon-mark/CLAUDE.md` and this skill (refresh `updated:`) when a
   fact they state changes.
8. Cross-cutting: compose with [ostrakon-conformance](../ostrakon-conformance/SKILL.md) (vectors,
   harness since T4.8 / TMARK-00015) and [ostrakon-security](../ostrakon-security/SKILL.md) (keyed tags, accusation
   math, dependencies).

## Known gaps (do not mistake for design)

| Gap | Fixed by |
|-----|----------|
| Invalid accusation bound, one-cycle re-stamping, TM32 misses `< 1e-9` at `N = 1e6`, PRP mode/epoch not in the record | T4.3: closed in the design by SPEC v0.2 (TMARK-00004), in the Python reference by TMARK-00009 (`test_v0_flaws.py` flipped) and in the Rust and TypeScript ports by TMARK-00010 and TMARK-00011 |
| "FIPS mode" below SP 800-185 / 800-38G limits | T4.4: term dropped in SPEC v0.2 §2; FF1 is MODE `0x02` with SP 800-38G limits (§4.2) |
| Variable-time tag comparison, no `verify_binding`, unchecked ranges/arithmetic, divergent text grammar, zeroisation claim, §6 string encodings unimplemented | T4.5: closed in every existing port — Rust (TMARK-00006), TypeScript (TMARK-00007) and Python (TMARK-00008) — and carried into v0.2 by TMARK-00009/10/11, which follow the v0.2 text-form grammar in [SPEC.md](../../../ostrakon-mark/SPEC.md) §7. Only Rust makes a (scoped) zeroisation claim; Python and TypeScript make none |
| Python lacks FF1 and `false_match_probability`; re-vendored `keccak.py`; `ff1.json` generated from Rust | T4.6: closed by TMARK-00005 (Python is the complete reference; `kmac.py` replaces `keccak.py`; every vector file, including `ff1.json` and `false_match.json`, comes from `gen_vectors.py`) |
| Missing negative vectors, bare JSON numbers above 2^53, vectors not frozen | T4.7: first step done for the v0.2 files by TMARK-00009 (every SPEC §10 code has a negative vector; values that can exceed 2^53 are decimal strings; `context.json` is named records); Rust and TypeScript consume every v0.2 record (TMARK-00010/11); set completed by TMARK-00012 (`text.json`, more negatives, a multi-block KMAC KAT, no bare JSON number ≥ 2^53). The freeze itself waits for v0.2 acceptance (T4.11) |
| Not in `tools/conformance/run.sh`, `expected.json` or CI | T4.8: done by TMARK-00015 (mark runners for Python, Rust and TypeScript judged by `judge.py mark-records`; pins in `expected.json`; `slow` stage and `mark-slow` CI job) |
| No whitepaper | T4.9: done by TMARK-00013 (`ostrakon-mark/latex/`, built by `latex.yml`) |
| No Go port | T4.10: done by TMARK-00017 (`ostrakon-mark/go/`, stdlib only; Go mark runner in the harness) |
