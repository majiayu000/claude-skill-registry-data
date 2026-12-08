---
name: ostrakon-security
description: This skill should be used when the user wants to "do a security review", "audit ostrakon for vulnerabilities", "check CSPRNG usage", "review variant byte handling", "audit HLC drift handling", "check for timing side-channels", "review supply-chain dependencies", "review FFI boundaries", "audit Crockford decode for malleability", "assess post-quantum claims", "audit OstrakonSeal", "review the UtC commitment construction", "audit the hybrid suite 0x06", "review ML-KEM-1024 library choices", "audit OstrakonMark tag comparisons", "check the constant-time evidence", "run the canaries", or any security-focused review, threat-model question, or hardening request that spans OstrakonID, OstrakonHash, OstrakonSeal and/or OstrakonMark in the ostrakon monorepo.
version: 1.13.0
created: 2026-05-20T00:00:00Z
updated: 2026-12-06T23:30:00Z
---

# ostrakon-security — Security review and hardening playbook

This skill is the reference for security-relevant work that spans the ostrakon monorepo: OstrakonID, OstrakonHash, **OstrakonSeal**, `common/`, and the cross-language conformance harness. The umbrella discipline lives in [../../../CLAUDE.md](../../../CLAUDE.md); per-project mechanics live in [ostrakon-id-impl](../ostrakon-id-impl/SKILL.md), [ostrakon-hash-impl](../ostrakon-hash-impl/SKILL.md), and [ostrakon-seal-impl](../ostrakon-seal-impl/SKILL.md).

## Threat model in one paragraph

OstrakonID is a 41-byte sortable identifier whose only security claims (unguessability, collision margin) come from a 256-bit OS-CSPRNG random tail; it makes no post-quantum claim (Grover/BHT have no oracle against a random ID) and does not make records unforgeable (TID-00025). OstrakonHash is a 73-byte content hash anchored on SHAKE-256 (Keccak-f[1600]); its 512-bit tail is classical margin (256-bit collision and preimage claims under FIPS 202), not a post-quantum property, the tail alone is the content identity, and its 9-byte header is an unauthenticated receipt (THASH-00010). Both formats are **public artifacts** — assume an attacker sees every byte, can replay them, and controls peers in HLC time-sync exchanges. The format is *not* a credential and carries no secret. The security goals are: (a) unguessability of the random tail in OstrakonID, (b) collision resistance of SHAKE-256 in OstrakonHash, (c) malleability resistance of both wire-form encodings, and (d) monotonicity protection in HLC under bounded peer drift.

OstrakonSeal is a different threat model: the envelope **carries a confidential payload**. Attacker is computationally bounded by IND-CCA2 of ML-KEM-1024 (FIPS 203) and AEAD confidentiality/integrity, sees every byte on the wire, controls delivery, has a decryption oracle on *other* ciphertexts under the same recipient key, may flip suite/variant bytes, and may attempt multi-recipient AEAD-key confusion (mitigated by the 32-byte UtC commitment tag). The recipient's long-term ML-KEM private key (and the X25519 half for hybrid `0x06`) is custody scope of the decapsulator contract (TSEAL-00059; whitepaper §11), not the core wire spec; OstrakonSeal ships no keyfile, plugin or CLI (TSEAL-00062). **Residual risk explicitly accepted for suites `0x01`/`0x02`:** Module-LWE structural break ⇒ confidentiality loss with no classical fallback. **Suite `0x06`** (X25519 + ML-KEM-1024, v1.2) is the opt-in alternative that adds a classical safety net. See [ostrakon-seal/docs/security-audit-v1.2.md](../../../ostrakon-seal/docs/security-audit-v1.2.md) for the full threat-model checklist + known-attacks table.

OstrakonMark (variant `0x05`, ticket prefix `TMARK`) is keyed: a server-held key derives a per-asset code and KMAC256 check/binding tags, so tag comparisons are secret-correlated (see checklist item 5). Its spec is [ostrakon-mark/SPEC.md](../../../ostrakon-mark/SPEC.md); it is experimental, outside the conformance harness, and its design is being reworked (remediation plan Phase 4). A dedicated OstrakonMark skill is tracked separately (TMARK-00003).

## Review checklist

Run this list end-to-end when asked for a security review. Each item maps to a code surface — verify by reading the file, not by trusting memory.

### 1. Randomness — OS CSPRNG only

OstrakonID's 32-byte random tail must come from:

| Language | Required source |
|----------|-----------------|
| Python | `os.urandom` / `secrets.token_bytes` |
| C | `getrandom(2)` (Linux) / `getentropy(3)` (BSD/macOS) / `BCryptGenRandom` (Windows) |
| C++ | OS CSPRNG via `<random>` device backed by `/dev/urandom` or platform equivalent |
| Go | `crypto/rand.Read` |
| Rust | `rand::rngs::OsRng` or `getrandom` crate |
| TypeScript | `crypto.getRandomValues` (browser/node webcrypto) |
| Java | `java.security.SecureRandom` (NativePRNG / Windows-PRNG) |
| CPython ext | `getrandom` / `BCryptGenRandom` |

**Anti-patterns to flag**: `rand()`, `Math.random()`, `java.util.Random`, `rand::thread_rng()` without OsRng backing, any "fast PRNG" with non-CSPRNG seeding, any fallback that swallows a CSPRNG failure and returns synthesized bytes.

**Mechanical ban (TESS-00052).** `python3 -B tools/invariants/check_csprng_apis.py` (`validator:csprng-apis`, with `--self-test`) fails on userspace-PRNG APIs (`random`, `math/rand`, `thread_rng`, `rand()`, `Math.random`, `java.util.Random`, …) in every tracked source file of every port. Test, fuzz and simulation files that need a seeded PRNG are listed in [tools/invariants/csprng-allowlist.txt](../../../tools/invariants/csprng-allowlist.txt), each with a reason; a stale entry fails. Widening the allow-list is a `sec(...)` change. The `csprng-not-constant` canaries (below) prove each OstrakonID Tier 1 port has a test that catches a constant tail.

### 2. Variant byte discipline

Every Ostrakon format shares the variant byte namespace (offset 6); the allocations are in [REGISTRY.md](../../../REGISTRY.md) and `python3 -B tools/registry/test_variant_registry.py` sweeps all 256 values through every Python decode entry point against it. Verify:

- `0x00` rejected by every decoder. `0xFF` rejected by every decoder.
- OstrakonID accepts only `0x01` (Standard) and `0x02` (HLC).
- OstrakonHash accepts only `0x03`.
- OstrakonSeal accepts only `0x04`.
- `0x05` is **OstrakonMark** (keyed forensic mark, 16-byte storage record, never embedded); the ID, hash and seal decoders reject it.
- Every other byte rejected with the appropriate per-language error (`OSTRAKON_ID_E_UNKNOWN_VARIANT`, `OSTRAKON_HASH_E_UNKNOWN_VARIANT`).
- Cross-rejection: each project's decoders reject every byte another project owns.

Grep `ostrakon-id/`, `ostrakon-hash/`, `ostrakon-seal/`, and the conformance vectors (`invalid.json`, `tessera_hash_invalid.json`) to confirm.

### 3. Crockford 2-bit guard

A 66-char Crockford string carries 330 bits for a 328-bit (41-byte) value. The 2 surplus bits are the **stream-trailing pad bits — the low 2 bits of the final character** — and must be zero (security invariant 4). Confirm every language's Crockford decoder rejects a final character whose low 2 bits are non-zero (C: `OSTRAKON_ID_E_PADDING_BITS`; Python: `InvalidEncoding: ... non-zero padding bits`). The first character's high bits carry timestamp data and are *not* the guard: replacing the first character of a valid ID with `Z` still decodes. OstrakonHash uses 117 chars (585 bits for 584): the guard is the **low 1 bit of the final character**.

### 4. HLC drift bound

`HLC_MAX_DRIFT_MS = 60_000`. For OstrakonID HLC:

- Local clock + 60s lower bound and upper bound for accepting a peer's HLC.
- `HLCDriftError` (or per-language equivalent) when out of bounds.
- **No clamping**, no silent normalization.
- `HLCGenerator` MUST be internally locked (atomic (l, c) RMW); `StandardGenerator` MUST NOT be (deliberate). Per-port mechanism in [ostrakon-id/README.md § Locking per port](../../../ostrakon-id/README.md#locking-per-port) (TID-00032: C striped library mutex, verified under TSan by `test_hlc.c`; C++ locks `set_max_drift_ms` too; module default HLC generators are process-wide).
- An observed ID must carry variant `0x02` (TID-00032); any other byte is an unknown-variant error before the drift check. `HLC_MAX_DRIFT_MS` is exported by every port.
- **Test hooks (TESS-00062).** Clock overrides exist only in test builds in every port (C/C++ `OSTRAKON_{ID,HASH}_TEST_HOOKS`, `OSTRAKON_SEAL_TEST_SEAMS`; Rust `test-hooks` feature; Go build tag `ostrakon_testhooks` or unexported; Java package-private; TypeScript internal `clock.ts`; Python seal `_set_now_ms_for_testing`), and both CPython extensions export only `PyInit_*` (`-fvisibility=hidden`, so `ostrakon_csprng` binds locally). Flag any new public clock or RNG override, or an extension that exports library symbols. Generator state setters (`set_state_for_testing` and kin) follow the same mechanisms since TESS-00070 (TypeScript keys them by an unexported symbol reached through the internal `testhooks.ts`; C and Python have none); flag any public setter.
- **Never stall (TESS-00054).** Every OstrakonID and OstrakonHash generator in every port reads the clock once per call and borrows `last_ts + 1` on counter exhaustion (C++, TypeScript and Java since TID-00034 / THASH-00016); flag any `while now <= last_ts` loop or second clock read. The OstrakonSeal sender context follows the same rule in every port since TSEAL-00087 (Python, TypeScript and Java before it; Go `ErrClockRange`/`LeadMS()`, Rust `Error::ClockRange`/`lead_ms()`, C borrows `last_ts + 1` and returns `OSTRAKON_SEAL_E_CLOCK_RANGE`, with C++ and the CPython ext mapping it); flag any port that returns the retired `OSTRAKON_SEAL_E_CTR_EXHAUSTED` or adopts a pre-1970 reading.

### 5. Constant-time discipline

OstrakonMark (`0x05`, experimental) is the family's first keyed variant. Its KMAC256 check tag and binding tag are secret-correlated and MUST be compared in constant time in every port. Remediation T4.5 is closed in every existing port and carried into v0.2: every port (Python TMARK-00009, Rust TMARK-00010, TypeScript TMARK-00011) implements spec v0.2, which has no check tag; its only keyed tag, the 256-bit binding tag, is compared by `verify_binding` in constant time (Python `hmac.compare_digest`, Rust `ct_eq` with `black_box`, TypeScript `node:crypto` `timingSafeEqual`). Flag any new variable-time tag comparison, including in the future Go port (T4.10) (see [ostrakon-mark-impl](../ostrakon-mark-impl/SKILL.md)). OstrakonID/OstrakonHash/OstrakonSeal wire fields are not secret-correlated, but check that no equality comparison short-circuits on per-byte mismatch in code paths that might be reused for MAC/keyed variants. Also flag any `memcmp`-style early exit.

### 6. Supply-chain hygiene

Verify dependency manifests:

- `ostrakon-id/rust/Cargo.toml`, `ostrakon-hash/rust/Cargo.toml` — no new crypto crates beyond `getrandom`. Audit `cargo tree`.
- `ostrakon-id/go/go.mod`, `ostrakon-hash/go/go.mod` — SHAKE-256 comes from `golang.org/x/crypto/sha3` (stdlib-adjacent, vetted), nothing else.
- `ostrakon-id/typescript/package.json`, `ostrakon-hash/typescript/package.json` — no `npm` packages providing crypto; rely on platform `crypto.getRandomValues` and a vetted SHAKE-256 (if not native).
- `ostrakon-id/python/`, `ostrakon-hash/python/` — no runtime dependencies (`dependencies = []` in `pyproject.toml`); SHAKE-256 from stdlib `hashlib`.
- `ostrakon-id/java/`, `ostrakon-hash/java/` — Maven (`pom.xml`, built via the `Makefile`); SHAKE-256 from `common/java/com/ostrakon/common/Keccak.java`, not BouncyCastle.
- `ostrakon-mark/` — Rust `sha3` 0.10 (KMAC256 via cSHAKE) and `aes` (FF1); TypeScript carries its own Keccak (`keccak.ts`); Python takes SHAKE256 from `hashlib`, cSHAKE256/KMAC256 from the minimal sponge `python/kmac.py` (recorded exception, TMARK-00005: no stdlib or `cryptography` cSHAKE) and FF1 AES from `cryptography` >= 51. All are listed in security invariant 7.

Flag any new transitive dep that touches randomness, parsing, or network.

**Automation (TESS-00065, [docs/supply-chain.md](../../../docs/supply-chain.md)).** `bash tools/check/all.sh advisories` runs [tools/scripts/check-advisories.sh](../../../tools/scripts/check-advisories.sh) (pip-audit, cargo audit, govulncheck, npm audit over every committed lockfile; blocking `advisories` job). An accepted advisory needs an entry in [tools/check/advisory-ignores.txt](../../../tools/check/advisory-ignores.txt) with a ticket, an expiry and why it is unreachable or unfixable. `bash tools/scripts/check-latest.sh` lists every pin, lock, toolchain and action behind its newest release (non-blocking `latest` job, which also runs the suites on the newest releases). Dependency refreshes are manual (TESS-00082, no Dependabot): a refresh that moves an invariant-7 source is a `sec(...)` change (update invariant 7, release note with Security considerations).

### 7. FFI and unsafe code

- **Rust**: grep for `unsafe`. Expectation: zero in `ostrakon-id/rust/src` and `ostrakon-hash/rust/src`.
- **Go**: grep for `cgo` / `import "C"`. Expectation: none.
- **CPython extension**: builds with `-Wall -Wextra` (no `-Werror`) and is **not** warning-free today: gcc reports `-Wcast-function-type` on the `METH_VARARGS | METH_KEYWORDS` table entries, `-Wmissing-field-initializers` on `PyModuleDef` and a `_POSIX_C_SOURCE` redefinition from `pyconfig.h` (the seal extension shows the same cast warnings). Treat a *new* warning as a finding. Hand-verify pointer arithmetic against `ostrakon_id_fast.py` semantics.
- **C/C++**: no VLA in security-relevant decoders; bounds-check every offset against the 41/73-byte layout constant.

### 8. Conformance vectors

KAT vectors are the regression net. Verify:

- `ostrakon-id/conformance/vectors/invalid.json` covers: short/long inputs, bad variant bytes (each reserved range), bad Crockford characters, non-zero Crockford pad bits in the final character (record `crockford_overflow` — the frozen name predates the wording fix; its last character is `1`), non-ASCII Crockford input, Base64URL non-zero pad bits, Base64URL non-URL-safe alphabet.
- `ostrakon-hash/conformance/vectors/tessera_hash_invalid.json` covers the analogous OstrakonHash negatives.
- `ostrakon-id/conformance/vectors/hlc_overflow.json` exercises counter saturation; `hlc_drift.json` pins the 60 s drift bound (the CPython runner SKIPs it — see `tools/conformance/expected.json`).

Add missing negative vectors as part of any security PR.

### 9. Whitepaper coherence

After a security-relevant change, re-read the affected section of the whitepaper LaTeX (`ostrakon-id/latex/secNN_*.tex`, `ostrakon-hash/latex/`, or `ostrakon-seal/latex/secNN_*.tex`) and confirm it still matches the code. If the spec lags the code, the spec is the bug — but a "security fix" that diverges from the spec without a spec update is itself a bug.

### 10. OstrakonSeal-specific checks

Touching `ostrakon-seal/`? Run this OstrakonSeal block in addition to 1–9 above.

- **Suite byte rejection.** Decoders accept only `0x01` and `0x02` (pure PQ). Hybrid-capable ports additionally accept `0x06`: Python, Rust, Go, C (harness-enforced via [tools/conformance/run.sh:hybrid_supported()](../../../tools/conformance/run.sh)) and C++, TypeScript, CPython ext (library-level, proven by each port's in-suite test against the frozen `hybrid_*.json` vectors; they have no seal runner). Any other suite byte → `UNKNOWN_SUITE`. **Java** (TSEAL-00033, not planned: Java is conformance-only, see [docs/NOT-DOING.md](../../../docs/NOT-DOING.md)) is the only port that MUST still reject `0x06` as `UNKNOWN_SUITE` (pinned by `testSuite0x06HybridRejected` in `OstrakonSealTest.java`).
- **Single DecryptionError class.** All authentication-class failures (bad AEAD tag, bad commit tag, bad KEM ciphertext, AD mismatch, derived nonce mismatch) map to one error code in every language. Structural errors (truncation, unknown variant/suite, suite/key mismatch) ARE distinguishable and that's fine — they don't touch secret-correlated bytes.
- **Constant-time decrypt rule (TSEAL-00064, whitepaper §9).** Every authentication-class check (KEM implicit-reject, nonce, AD, UtC commitment, AEAD tag) runs on every call that reaches decapsulation and feeds one bitwise verdict, the only secret-derived value the code branches on; secret-derived values are compared in constant time. Structural errors return early; there is **no** synthetic-key AEAD verify on structural failures and the timing pad is no longer required. Flag any early return or `memcmp` on a secret-derived value. **Evidence:** only C (and C++/CPython, which wrap it) has evidence that can fail — `bash tools/ct/memcheck.sh` (Valgrind Memcheck with the shared secrets marked undefined; two planted leaks in `open_after_kem` must be reported or the run fails; callgrind counts across eight failure classes within 0.5 % at 1 KiB and 1 MiB). It needs Valgrind, so it runs in the manual `ct-evidence` job of `ostrakon-seal.yml`, not in `all.sh`; run it locally when reviewing a C decrypt change. Rust and Go follow the rule unmeasured; Python, TypeScript and Java are **not verified constant-time** — a doc that says otherwise is an overclaim.
- **UtC commitment tag present.** Every envelope carries the 32-byte `HMAC-SHA3-256(K_commit, header ‖ KEM_CT ‖ AD ‖ AEAD_CT)` tail, including hybrid `0x06`.
- **Deterministic AEAD nonce.** Derived from `K_session` via `HKDF-Expand(prk, "pqcrypt v1 aead n", 12)` (the label is a frozen v1 wire tag — not a rebrandable name). Never random. For hybrid, `K_session` is the SHAKE-256 combiner output (fresh per envelope).
- **Suite/key consistency check at API boundary.** `encrypt()` MUST reject `pub.suite != suite`; `decrypt()` MUST reject `priv.suite != header.suite`. Either is `BadKey`-class.
- **No "Kyber" in public API.** Grep: `rg -n '\bKyber\b' ostrakon-seal/{python,c,go,rust,typescript,java,cpython}/{*.py,*.h,*.c,*.go,*.rs,*.ts,*.java}` should return nothing in user-facing identifiers. Use `ML-KEM-1024`. Hybrid surface uses `X25519` and `ML-KEM-1024` only; never "Curve25519" / "ECDH" in user-facing names.
- **ML-KEM library version pin per language.** Verify against the table in [../ostrakon-seal-impl/SKILL.md](../ostrakon-seal-impl/SKILL.md). Current pins: **OpenSSL 3.5+ `EVP_PKEY` ML-KEM (encapsulate/decapsulate)** for C (NOT mlkem-native), **RustCrypto `ml-kem` 0.3** for Rust, **Go 1.27 stdlib `crypto/mlkem`**, **`cryptography >= 51`** for Python (TSEAL-00055; seed-only private keys, import-time backend check; `kyber-py >= 1.2.0` and `pycryptodome >= 4.7.0` are generator-only, and the reference module must expose no seeding hook — flag any public `set_drbg_seed`-style entry point), **SunJCE JEP 452** for Java (NOT BouncyCastle; since TSEAL-00079 every JCA object comes from a named provider object, `SunJCE` or `SUN`, checked to be the JDK's own class, HMAC-SHA3-256 is written over `SUN`'s SHA3-256, and the OS CSPRNG is named explicitly — residual: SunJCE's ML-KEM looks up SHA3-256/SHA3-512 by name internally, recorded by a unit test), **`@noble/post-quantum` 0.7.1** for TS. Hybrid X25519 pins: **`x25519-dalek` 3** (Rust), **stdlib `crypto/ecdh`** (Go), **`cryptography`** (Python), **OpenSSL 3.5+ `EVP_PKEY_X25519`** (C, and therefore the C++ and CPython ports that wrap it), **`@noble/curves`** (TypeScript, exact pin in `package.json`).
- **KyberSlash posture.** `kyberslash_regression.json` (file name historical) ships one append-only negative KAT record that tests functional ML-KEM decapsulation rejection only — it is not KyberSlash coverage and asserts nothing about timing. The mitigation is the pinned post-patch ML-KEM libraries. The timing-histogram gate is **retired** (TSEAL-00086, T7.8): `tools/scripts/timing-histogram.py` no longer runs in `conformance.yml`, only as a diagnostic in the manual `ostrakon-seal.yml` `timing-histogram` job, and no doc may call it a mitigation; the evidence that can fail is `tools/ct/memcheck.sh` for the C family.
- **Hybrid combiner integrity (suite `0x06`).** The combiner is fixed: `K_session = SHAKE-256("pqcrypt v1 hybrid combiner" ‖ ss_mlkem ‖ x_ss ‖ ml_kem_ct ‖ x_eph_pk, 32)` (the label is a frozen v1 wire tag — not a rebrandable name). Verify by grepping for the exact label string in each hybrid-capable implementation (Python, Rust, Go, C, TypeScript; C++ and the CPython ext reach it through the C source); flipping the order is a polyglot KAT break.
- **Side-channel disclaimer present and unchanged.** [ostrakon-seal/docs/side-channel-disclaimer.md](../../../ostrakon-seal/docs/side-channel-disclaimer.md) is normative. v1 mitigates software timing only — not power, EM, DVFS (Hertzbleed), prefetcher (GoFetch). Any PR that relaxes this is a security-claim change requiring whitepaper update.
- **No key-on-disk surface (TSEAL-00062, D5).** The plugin protocol, the keyfile format and the CLI are deleted. Flag any PR that reintroduces a keyfile, a passphrase-wrapped key, a plugin or a CLI in `ostrakon-seal/`; custody goes through the decapsulator contract, and a failing custodian is the custody-failure class, never `DecryptionError`.
- **Invalid recipient keys are `BadKey` (TSEAL-00063, TESS-00053).** `encrypt()` must refuse a wrong-length key, an ML-KEM-1024 key with a coefficient ≥ q, and under `0x06` a low-order X25519 half (all-zero shared secret), with `BadKey`; a low-order X25519 ephemeral inside an envelope is `DecryptionError`. Pinned by `upstream_import.json` (Wycheproof) and the `encrypt_should_fail` records.
- **No derandomisation hook (TSEAL-00063).** No exported or runner-reachable symbol may fix ML-KEM encapsulation randomness or the X25519 ephemeral; byte-exact encrypt KATs (`conformance/vectors/unit/encrypt_kat.json`) go through private test seams only. With fixed randomness, timestamp and counter, two plaintexts share key and nonce. The v2 signed-envelope KATs (`vectors-v2-draft/signed_kat.json`, TSEAL-00077) come from the Rust `#[cfg(test)]` seam `v2::derand`, beside the Python `unit/seal_kat.json` seams; flag any change that puts `derand` behind a Cargo feature (`test-hooks` included) or makes it reachable from a runner.
- **v2 is draft (TSEAL-00061).** [ostrakon-seal/SPEC-v2.md](../../../ostrakon-seal/SPEC-v2.md) is a draft spec; its code is draft in six ports — the unpackaged Python reference `ostrakon-seal/python/ostrakon_seal_v2.py` (TSEAL-00065), the Go port `ostrakon-seal/go/v2/` (TSEAL-00068, stdlib only) and the Rust port `ostrakon_seal::v2` (TSEAL-00069; profile `0x02` since TSEAL-00097), plus the profile-`0x01` ports in C (TSEAL-00094), TypeScript (TSEAL-00095; profile `0x02` too since TSEAL-00115, P-384 from the pinned `@noble/curves`, allow-listed in `tools/scripts/pq-invariant-allowlist.txt`) and Java (TSEAL-00096, JDK 25+; profile `0x02` too since TSEAL-00116, the P-384 half from the JDK's SunEC only — review point: the seed's P-384 public key comes from SunEC's own key-pair generator fed exactly the derived scalar and checked fail-closed, so the port does no P-384 arithmetic on secrets), all v2 Tier 1 for profile `0x01` under TSEAL-00093 — none verified constant-time; random-access opening exists in every v2 port: Python, Go and Rust (TSEAL-00099), TypeScript (TSEAL-00105), C (TSEAL-00104) and Java (TSEAL-00106); all three implement epoch bundles (Python and Go TSEAL-00078, Rust TSEAL-00082 for profile `0x01`: epoch seeds are fresh OS-CSPRNG draws, never derived — flag any derivation; bundles are verified against pinned identity keys, any failure `BadKey`); draft, unfrozen vectors are in `ostrakon-seal/conformance/vectors-v2-draft/` (TSEAL-00070). Security-argument issue I2 (a hostile P-384 point reaching a custodian) matters only where decapsulator identities exist: Go and Python (TSEAL-00081, `Identity.from_decapsulator`) validate the point before any custodian call, and so does Rust since TSEAL-00097 (profile `0x02` and `Identity::from_decapsulator`). Audit a new v2 pin (Rust `ml-dsa` =0.1.2 exact, dev-only `miniz_oxide` =0.9.1) as a `sec(...)` change to invariant 7. The composition argument for external review is `ostrakon-seal/docs/v2-security-argument.md` (TSEAL-00066, non-normative); variant `0x06` is draft in [REGISTRY.md](../../../REGISTRY.md) and every released decoder rejects it. Reject any doc that presents v2 properties (forward secrecy via epoch keys, ML-DSA signer, 64-byte header MAC) as shipped.
- **C-family randomness (TSEAL-00093, `seal-c-family-13`).** OpenSSL's default DRBG, seeded and reseeded from the OS, satisfies CLAUDE.md invariant 1 for the C library and the C++ and CPython ports over it. In the C family, long-term secret material (ML-KEM seeds, ML-DSA seeds, X25519 scalars, the v2 file key and epoch seeds) MUST be drawn with `RAND_priv_bytes`; other randomness with `RAND_bytes`. Check every direct draw in `ostrakon-seal/c/` — and in the coming C v2 port — against that split; flag a `RAND_bytes` draw of a secret, a project-written PRNG, a DRBG not seeded from the OS, or a silent fallback.
- **Claims stay inside what v1 provides (TSEAL-00054).** Reject any document text that (a) calls `kyber-py` audited or constant-time (its own README says educational, not constant-time, not for cryptographic use); (b) claims CNSA 2.0 compliance for any v1 suite (HKDF and UtC use SHA3-256, outside CNSA 2.0) or calls a deployment FIPS-compliant because its algorithms are NIST-specified (only a validated module in approved mode counts — at most C on a validated OpenSSL); (c) states *harvest-now, decrypt-later* resistance without its two conditions (ML-KEM-1024 unbroken, recipient key never exposed — v1 has **no forward secrecy**); (d) implies an envelope authenticates its sender (v1 has **no sender authentication**); (e) calls OstrakonSeal the only format with pure-PQ + key commitment. References: [forward-secrecy.md](../../../ostrakon-seal/docs/forward-secrecy.md), [hpke-pq-comparison.md](../../../ostrakon-seal/docs/hpke-pq-comparison.md), [fips-deployment.md](../../../ostrakon-seal/docs/fips-deployment.md).
- **Line-by-line review record.** The v1 Go and Rust ports had one at `bd174d6` (TSEAL-00080, [ostrakon-seal/docs/reviews/](../../../ostrakon-seal/docs/reviews/)), done by an AI agent session separate from the code's authors — **not** a human review or external audit; never describe it as one. No other port has had one ([SECURITY.md support table](../../../SECURITY.md#support-table)).
- **Internal audit doc current.** [ostrakon-seal/docs/security-audit-v1.2.md](../../../ostrakon-seal/docs/security-audit-v1.2.md) is the canonical threat-model checklist + known-attacks table. Refresh after any v1.x release with security-relevant content (TSEAL-00025 shape).

### 11. Post-quantum safety (CLAUDE.md invariant 9)

Every feature must stay post-quantum safe: no claimed property breakable by a quantum computer, now or retroactively. Check the five rules:

1. **Key establishment / confidentiality via ML-KEM** (alone or hybrid). No classical-only key exchange where secret material travels — including any example or helper that talks to a KMS (it must refuse unless the session negotiated an ML-KEM TLS group, remediation TPQ.3). The Python examples in `ostrakon-seal/examples/kms/` (TSEAL-00081) do this and accept pure ML-KEM groups (`MLKEM1024`, `MLKEM768`) as well as hybrid ones — a deliberate widening of the plan's "hybrid" wording; `MLKEM512` is refused. Two limits, stated plainly: (1) a pure ML-KEM group drops the classical half, so if ML-KEM were broken by classical means a hybrid session would still hold and a pure one would not; (2) the `*768` groups are NIST category 3, below the category 5 this format targets, so a custody hop over one of them is the weakest link for that key. They are accepted because the KMS endpoints that exist today mostly negotiate `X25519MLKEM768`; requiring a category-5 group would make every example refuse every real endpoint. The examples offer only `SecP384r1MLKEM1024:X25519MLKEM768`.
2. **Authenticity via ML-DSA** (alone or hybrid). A classical signature (ECDSA, Ed25519, RSA) is acceptable only beside a post-quantum one. Flag any doc that recommends a classical-only signer as sufficient. Release artefacts: `release.yml` signs `SHA256SUMS` with ML-DSA-87 through `tools/release/pqsign` (Go stdlib `crypto/mldsa`, TESS-00072, TPQ.4) beside the classical attestations; the key is owner-held and not generated yet, so the step skips with a warning until the secret exists — never claim a release is post-quantum signed before `tools/release/keys/release-mldsa87.pub.pem` is committed ([docs/release-signing.md](../../../docs/release-signing.md)).
3. **Symmetric keys are 256-bit.** No AES-128/192, KMAC128, 3DES, RC4; no key constant or key buffer below 32 bytes; minimum-key-length checks (e.g. OstrakonMark `MIN_KEY_LEN = 32`, `SHORT_KEY`) stay at 32.
4. **Collision-resistant hash outputs ≥ 256 bits**, with the NIST category stated (OstrakonSeal's 32-byte commitment is category 2 — stated, not hidden).
5. **Random identifiers ≥ 256 bits from the OS CSPRNG** (see item 1).

Run the mechanical guard and its self-test:

```bash
bash tools/scripts/check-pq-invariant.sh              # whole tree; exit 1 on any violation
bash tools/scripts/check-pq-invariant.sh --self-test  # proves the guard can fail
```

Classical tokens are permitted only by file + token in [tools/scripts/pq-invariant-allowlist.txt](../../../tools/scripts/pq-invariant-allowlist.txt) — today OstrakonSeal hybrid suite `0x06` code, tests, benches, generator and runners, plus the P-384 half of the v2 draft profile `0x02` (MLKEM1024-P384) in `ostrakon-seal/python/ostrakon_seal_v2.py` and its tests (TSEAL-00065; P-384 only), the Go v2 port's `sealv2.go`, `seal.go`, `decapsulator.go`, `decapsulator_test.go`, `interop_test.go` and `testdata/py_interop.py` (TSEAL-00068; `p-?384`, plus `ecdh` where the key exchanger appears), the draft vector generator `generate_v2_draft.py` (TSEAL-00070), P-384 name tokens in the Rust v2 files that refuse `0x02` (four from TSEAL-00069, plus `v2/epoch.rs` and `tests/v2_epoch.rs`, TSEAL-00082), the Rust v1 `hygiene_tests.rs` (`x25519` tokens, TSEAL-00085: zeroize checks for the hybrid secrets) and the TSEAL-00081 entries — `python/test_ostrakon_seal_v2_decapsulator.py` and the KMS examples `examples/kms/aws_kms.py` (P-384 custodian beside ML-KEM-1024) and `examples/kms/test_kms_examples.py` (which also names `x25519`/`secp384r1` only as classical TLS groups the channel check must refuse). `check-pq-invariant.sh` warns on a stale entry (one that matches nothing). A PR that adds or widens an entry is `sec(...)`: confirm the classical half sits beside ML-KEM (or ML-DSA) in the same construction, and that the entry's token ERE is no wider than the file needs. The guard is lexical: also read new dependencies (manifests and lockfiles) for curve or RSA libraries pulled in transitively.

Finally, re-read the [per-feature post-quantum statement](../../../SECURITY.md#post-quantum-statement-per-feature) in `SECURITY.md`. If a change moves a property, a security level or an assumption, update that row in the same PR. "Quantum-safe" or "quantum-resistant" without a named property and level is an overclaim (remediation T3.4).

### 12. Canary mutants (TESS-00052)

A security invariant counts as tested only if breaking it turns something red. [tools/invariants/canaries.toml](../../../tools/invariants/canaries.toml) holds one anchored mutant per (project, Tier 1 port, invariant) — `variant-rejection`, `csprng-not-constant`, `full-digest-verify`, `commitment-check`, `encrypt-suite-key`, `single-error-class` — with the tests or vectors that must kill it and what a kill does **not** show. `all.sh canaries` (CI job `canaries`, counted by `verdict`) applies each mutant in a scratch copy and requires a listed killer to fail; `validator:canary-manifest` checks the manifest and anchors statically. When reviewing a change to a guarded code path, confirm the anchors still match and the killers still exist; when adding an invariant test to a Tier 1 port, consider a new canary. Conformance-only ports (C++, TypeScript, Java) are not canaried. See [tools/invariants/README.md](../../../tools/invariants/README.md).

## Workflow for a security-relevant change

1. **Tag the PR `sec(<TICKET>)`** and reference the affected section of this checklist.
2. **Add a "Security considerations" section** to the project's release-notes entry. Describe what an attacker could do before the fix and what they can't do after.
3. **Add or strengthen conformance vectors** to pin the new behavior (especially negative cases).
4. **Run `bash tools/conformance/run.sh`** and confirm green across all languages.
5. **Update the whitepaper** if the change is normative; the LaTeX edit is part of the same PR.
6. **Do not auto-merge.** Request explicit review.

## Useful commands

```bash
# Fast scan for the most common anti-patterns
rg -n 'Math\.random|java\.util\.Random|rand\(\)\b|thread_rng\(\)' ostrakon-id ostrakon-hash ostrakon-seal
rg -n 'unsafe\s*[{(]'        ostrakon-id/rust ostrakon-hash/rust ostrakon-seal/rust
rg -n 'import\s+"C"'         ostrakon-id/go  ostrakon-hash/go  ostrakon-seal/go
rg -n 'cgo'                   ostrakon-id     ostrakon-hash    ostrakon-seal

# Userspace-PRNG ban (validator:csprng-apis) and canary mutants (Tier 1 ports)
python3 -B tools/invariants/check_csprng_apis.py --self-test && python3 -B tools/invariants/check_csprng_apis.py
python3 -B tools/invariants/run_canaries.py --check
bash tools/check/all.sh --langs "python go rust c" canaries

# OstrakonSeal C constant-time evidence (needs Valgrind + OpenSSL 3.5+)
bash tools/ct/memcheck.sh

# Post-quantum invariant 9: classical public-key use only in allow-listed hybrid paths; no key < 32 bytes
bash tools/scripts/check-pq-invariant.sh && bash tools/scripts/check-pq-invariant.sh --self-test

# Confirm the Crockford final-character pad-bit guard exists per language (OstrakonID/OstrakonHash only; OstrakonSeal is binary)
# Expect a hit in every port's decoder: OstrakonID python/c/cpp/go/rust/typescript/java/cpython,
# OstrakonHash python/c/cpp/go/rust/typescript/java. The Rust OstrakonID guard says "overflow bits"
# (ostrakon-id/rust/src/lib.rs, `Crockford overflow bits set`), not "padding".
rg -n -i 'padding.?bits|pad bits|PADDING_BITS|overflow bits'  ostrakon-id ostrakon-hash

# Confirm HLC drift constant and error path
rg -n 'HLC_MAX_DRIFT_MS|HLCDriftError'    ostrakon-id

# OstrakonSeal: "Kyber" naming MUST NOT leak into public APIs (kyber-py as a dep name is OK)
rg -n '\bKyber\b' ostrakon-seal/{python,c,go,rust,typescript,java,cpython}/{*.py,*.h,*.c,*.go,*.rs,*.ts,*.java} 2>/dev/null | rg -v '^\s*#|//|\\*'

# OstrakonSeal: single DecryptionError class (no per-cause splitting)
rg -n 'DecryptionError|DECRYPT_FAILED|ErrDecrypt|DecryptFailed' ostrakon-seal

# OstrakonSeal: hybrid combiner label MUST be identical across hybrid-capable languages
rg -n 'pqcrypt v1 hybrid combiner' ostrakon-seal/{python,rust,go,c,typescript}

# OstrakonSeal: confirm suite-byte rejection is symmetric (0x00-0x05 except 0x01/0x02; 0x07+; hybrid-capable also accepts 0x06)
rg -n 'UNKNOWN_SUITE|ErrUnknownSuite|UnknownSuite|unknown suite' ostrakon-seal

# OstrakonSeal: hybrid-supported language matrix in the harness (Python/Rust/Go/C; C++/TS/CPython are library-level only)
grep -A 6 'hybrid_supported()' tools/conformance/run.sh

# Run the cross-language gate (OstrakonSeal v1.x alpha quick loop)
OSTRAKON_CONFORMANCE_SKIP="cpp typescript java cpython" bash tools/conformance/run.sh
# Full gate (all 8 languages × all 3 projects)
bash tools/conformance/run.sh
```

## When you're done

Produce a written report with sections:

1. **Scope** — which files reviewed.
2. **Findings** — one bullet per finding, with file:line and severity (info/low/med/high/crit).
3. **Recommendations** — concrete patches, not abstract advice.
4. **Vectors added** — list new KAT entries.
5. **Verification** — paste the conformance harness exit status.

If the review surfaces zero findings, say so explicitly with the list of checked items so future-you knows the surface was covered.
