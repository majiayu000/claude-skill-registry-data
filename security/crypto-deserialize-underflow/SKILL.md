---
name: crypto-deserialize-underflow
description: Hunt the corecrypto FHE/cche attacker-count underflow class. A 32-bit subtract on an attacker-controlled count or per-element array value (nmoduli, skip_lsbs[]) with no bound check on the deserialize/decompose entry, while a sibling compose entry HAS the gate. The asymmetry is the bug. Yields arbitrary heap read, controlled-pointer write, and an ASLR-slide leak. Reach is CryptoKitPrivate -> CipherML -> Apple Intelligence / PCC consumers.
---

# crypto-deserialize-underflow

2026-06-29 status update (OE90000000000020 -> OE9000000000016): treat existing cche nmoduli / skip_lsbs harness artifacts as self-corruption evidence, not submission proof. Apple closed the nmoduli `[FLAG]` ticket as duplicate and reiterated that current demos show a process corrupting its own memory with no security boundary crossed. Keep this skill for variant hunting and caller-trace work, but do not submit cche deserialize/decompose underflow variants unless a real Apple consumer or privileged service receives attacker-controlled bytes across a boundary and the Gate-0 artifact fires in that victim process. Fake/shaped in-process cche contexts and same-process/SIP-disabled target-flag captures stay HOLD/NEG.

Real, submitted bug class. Two tickets filed 2026-05-23 against apple/corecrypto (commit 9612a95, "2026/05 Release"), both with runtime IPS artifacts on stock macOS 26.5 25F71 SIP-on. This skill is grounded ONLY in that work. Quote the real function names and file:line below; do not invent new ones.

Workspace: `0day-hunt/corecrypto_audit/corecrypto/` + `0day-hunt/corecrypto_audit/FINDINGS.md`.

## 1. The invariant (one line)

A homomorphic-encryption deserializer takes an attacker-controlled count (`nmoduli`) or a per-element array value (`skip_lsbs[i]`) off the wire, feeds it into a 32-bit subtract (`rv += stride * (dims->nmoduli - nmoduli)` or `log2_qi - skip_lsb`) with no upper-bound check, the subtract underflows to ~2^30 to 2^32, and the result indexes a context/ptext array -> wild pointer that is later read (arbitrary heap read) or written through (controlled-pointer write). A SIBLING function in the same family (`compose`) DOES have the bound gate. That asymmetry is the entire finding.

## 2. Where it recurs: derive the siblings, don't hardcode

The bug lives in the deserialize and decompose entry points; the fix lives only in compose. To find every instance, work the differential mechanically:

Step A: find the underflowing subtracts. Grep the cche / ccpolyzp_po2cyc source for 32-bit subtracts on a count or per-element value that flows into a stride multiply or array index:
```bash
cd 0day-hunt/corecrypto_audit/corecrypto
grep -rn 'nmoduli' cche/ ccpolyzp_po2cyc/ | grep -E '\-\s*nmoduli|nmoduli\s*-'
grep -rn 'log2_qi\|skip_lsb\|cc_ceiling' cche/src/cche_compose.c
grep -rn 'dims->nmoduli - nmoduli' ccpolyzp_po2cyc/
```

The two confirmed underflow leaves:
- `ccpolyzp_po2cyc/corecrypto/ccpolyzp_po2cyc_ctx_chain.h:82-90`: `rv += stride * (dims->nmoduli - nmoduli)`. The "guard" on line 86 is `cc_assert(nmoduli > 0 && nmoduli <= dims->nmoduli)` which is a release no-op (cc_assert compiles out in production; never trust it as a gate).
- `cche/src/cche_compose.c:30`: `return cc_ceiling(log2_qi - skip_lsb, log2_t);` uint32 subtract, no bound, accumulated by `decompose_nptexts_internal` at `cche_compose.c:33-49`.

Step B: find which ENTRY points reach each leaf, and which ones gate. The same leaf is called from a gated entry and ungated entries. Map them:

Ungated deserialize entries (vulnerable, take `uint32_t nmoduli` with NO bound check then pass to `cche_param_ctx_ciphertext_context_specific(param_ctx, nmoduli)`):
- `cche/src/cche_serialization.c:201-219` -> `cche_deserialize_ciphertext_coeff`
- `cche/src/cche_serialization.c:221-238` -> `cche_deserialize_ciphertext_eval`
- plus the `seeded_coeff` / `seeded_eval` siblings (same pattern)
- pass-through: `cche/corecrypto/cche_param_ctx.h:131-136` -> `ccpolyzp_po2cyc_ctx_chain_context_const(chain, nmoduli)`

Ungated decompose entries (vulnerable, consume attacker `skip_lsbs[]` with no per-element bound):
- `_cche_ciphertext_coeff_decompose` (vaddr 0x1802b9bdc in 26.5 DSC): only an equality gate, NO shift gate
- `_cche_ciphertext_coeff_decompose_nptexts` (vaddr 0x18029_14cc)

Gated entry (the differential, has the bound the others lack):
- `_cche_ciphertext_coeff_compose` (vaddr 0x1802b9928): has nmoduli + shift gates.

Step C: confirm at disasm, not just source. For each candidate entry, disasm and check for a `bl _cche_param_ctx_*_nmoduli` accessor or a `cc_require_or_return(... <= ..., CCERR_PARAMETER)` upstream of the bug. Absence on deserialize/decompose + presence on compose = live instance. Use `otool -tV` on the slim arm64e libcorecrypto, or `ipsw dyld macho` stub resolution against the DSC.

## 3. Controlling field

- nmoduli bug: the scalar `uint32_t nmoduli` argument to `cche_deserialize_ciphertext_{coeff,eval,seeded_coeff,seeded_eval}`. Attacker sets `nmoduli > chain->dims.nmoduli` (with standard params `key_ctx_nmoduli = 4`, any value 5..0xffffffff). The subtract `dims->nmoduli - nmoduli` underflows; multiplied by `stride = ccpolyzp_po2cyc_ctx_nof_n(degree)` cc_units gives a wild offset within ~2^45 bytes of base. The wild pointer is stored in the ctext and later dereferenced for `ctx->dims.degree`, `ctx->dims.nmoduli`, and per-rns moduli pointers -> arbitrary heap read.
- skip_lsbs bug: the per-element values of the `skip_lsbs[]` array consumed by decompose. Each `skip_lsbs[i]` larger than `log2(qi)` (about 27 to 30 for standard params; value 100 trivially works) makes `log2_qi - skip_lsb` underflow to ~2^30, accumulated per slot, producing a wild `nptexts` index. Decompose then walks `ptexts[idx]` past the array end and stores through it.

## 4. The differential (the whole finding)

`cche/src/cche_compose.c:71` HAS:
```c
cc_require_or_return(nmoduli <= cche_param_ctx_key_ctx_nmoduli(param_ctx), CCERR_PARAMETER);
```
Apple added this bound on the compose entry. The deserialize entries (`cche_serialization.c:201`, `:221`, + seeded) and the decompose entries do NOT have it. Same author, same family, same release: the gate exists on one sibling and is missing on the others. When you write the report, lead with this asymmetry: it proves the bound is intentional and the omission is the defect, not a "by design no-check API". Fix for skip_lsbs: clamp each `skip_lsbs[i] <= ccpolyzp_po2cyc_ceil_log2_uint64(qi[i])` before expansion (the compose-style gate, applied per element). Fix for nmoduli: add the same `cc_require_or_return(nmoduli <= ...)` gate to each deserialize entry.

## 5. Reach + the honest wire-format caveat

Static import chain (traced 2026-05-23/24 on macOS DSC):
- `_cche_deserialize_ciphertext_coeff` / `_seeded` exported in `libcorecrypto.dylib`; one direct importer: `/System/Library/PrivateFrameworks/CryptoKitPrivate.framework/.../CryptoKitPrivate` (arm64e).
- CryptoKitPrivate consumers: `NetworkServiceProxy`, `MessageProtection`, `CipherML`, `libnwswifttls`.
- `CipherML.framework` consumers: `BusinessChatService`, `DocumentUnderstandingClient`, `SpotlightKnowledgeDaemon`, `VisualLookUp`, `WebContentRestrictions`: Apple Intelligence / Private Cloud Compute user-data services that send and receive FHE ciphertexts over HTTPS. SpotlightKnowledgeDaemon also takes XPC from sandboxed apps.
- Swift surface exposes the controlling fields directly: type descriptor decodes as `(polys: Array<Int>, skipLsbs: Array<Int>, correctionFactor: UInt64)` = fields of `HE.SerializedCiphertext`. Caller chain reaches `PIR.KeywordPirClient.decrypt(replies: [[HE.SerializedCiphertext]], keyword: Foundation.Data)`. The skip_lsbs wrapper helper (vaddr 0x23f8da440) builds the uint32 array from a Swift `Array<Int>` validating only `high bit not set` + `high 32 bits zero` (accepts 0..0xFFFFFFFF), so no upper bound vs log2(qi), so `skipLsbs = [100, ...]` passes and triggers the underflow.

Server->client model: a compromised PCC server (or a network MITM if PCC transport is not authenticated end-to-end) returns a `HE.SerializedCiphertext` with `skipLsbs > 30`; the Apple Intelligence client deserializes via `KeywordPirClient.decrypt` -> underflow -> controlled-pointer write on the client.

Honest caveat (state it in the report, do not paper over it): confirming the wire format actually carries attacker-controlled `nmoduli` / `skip_lsbs` from a server->client path requires Apple-internal verification of the PIR reply schema and the PCC transport.
- For the nmoduli scalar bug on macOS: REACH IS CLOSED. Self-verified disasm of all 22 CryptoKitPrivate call sites shows the nmoduli register slot is set by a baked-in `mov w{4,5}, #0x1` immediate; zero wire-decoded paths, zero `_cche_param_ctx_*_nmoduli` accessor calls upstream. On macOS the nmoduli bug is a Tier-C source-code bug-class with no demonstrated runtime reach. Say so if Apple asks.
- For the skip_lsbs decompose bug: reach is concrete on macOS via `PIR.KeywordPirClient.decrypt` (helper builds the array with no upper bound), but the SERVER->CLIENT delivery of a malicious `skipLsbs` still depends on the PCC transport / PIR reply schema, which is the closed-source piece.
- iOS 26.5.2 (23F84, iPhone17,1 arm64e DSC) CHECKED 2026-07-10 — iOS is IDENTICAL to macOS, opens nothing. Caller-trace on iOS CryptoKitPrivate: the three `_cche_deserialize_ciphertext_coeff` call sites (0x1c3399718/918/964) all do `mov w4, #0x1` (arg4=nmoduli; arg3 confirmed = param_ctx from the leaf prologue) — nmoduli hardcoded, so **nmoduli reach is CLOSED on iOS too and macOS is the confirmed ceiling; do not re-hunt nmoduli on iOS**. The skip_lsbs decompose leaf (`_cche_ciphertext_coeff_decompose_nptexts`, one call site 0x1c33684e4) is reachable via `KeywordPirClient.decrypt` -> `sub_1c3368418`, which validates each `skipLsbs[i]` only for sign-bit-clear + high-32-zero — no clamp, same defect as macOS. Delivery is walled two ways (disasm/filesystem-verified, see [[verdict-cche-coeff-compose-flag-selfsource-rejected]]): (a) network = pinned PegasusKit/OHTTP to `gateway-oblivious.apple.com` (CipherML does zero crypto config verification, trusts transport); (b) local XPC = `com.apple.private.ciphermld.allow` entitlement gate on `CMLXPCServer.shouldAcceptNewConnection` (airtight, no fail-open). The injectable XPC method `decryptPIRResponse(_ response: Data…)` IS exposed on both platforms (correcting any "response is server-only" claim), but every entitled holder (14, incl. WebKit.Networking/mediaanalysisd-via-VisualLookUp/frauddefensed) feeds only the QUERY with the RESPONSE pinned-fetched. Breaking it needs a SEPARATE primitive (PegasusKit pinning bypass), not this lead.

Do not overclaim "full RCE / Tier-S confirmed". The write primitive is proven at runtime; the server->client delivery is not, and you must not assert it as fact.

## 6. VERIFY: runtime artifact (GATE-0)

The IPS with the sentinel/wild FAR from a standalone cche harness is exploit-development evidence only. It is not a Gate-0 submission artifact unless `procName` is a distinct Apple victim/consumer that received attacker-controlled input across a real boundary. Reproduce the harness to understand the primitive; ship only a boundary-crossing victim artifact.

nmoduli arbitrary-read PoC: `0day-hunt/corecrypto_audit/poc_cche_runtime.c` links system `libcorecrypto.dylib` from `/usr/lib/system/`, sets up a valid `param_ctx` with `CCHE_PREDEFINED_ENCRYPTION_PARAMS_N_4096_LOGQ_27_28_28_LOGT_4` (`key_ctx_nmoduli = 4`), then calls `cche_deserialize_ciphertext_coeff` with attacker `nmoduli`. Build `clang -O0 -g`, no entitlements, no frameworks, run without args.
- `nmoduli in {5, 6, 100, 0xffff, 0x10000000, 0xffffffff}` -> SIGSEGV / EXC_BAD_ACCESS, FAR spanning the address space (e.g. `nmoduli=5 -> FAR=0x38b078bfc7a0`; one captured run: FAR `0x38b2f8483ae8` ~62 TiB, PC at `cche_deserialize_ciphertext_coeff+356`).
- The no-crash oracle proves the read primitive: `nmoduli=0xfffffffe` lands the wild pointer at MAPPED memory and the function returns `rv=-7` with NO crash = the read succeeded. Sweep nmoduli, recover the stride (14504 observed), plant an oracle, and a clean return = arbitrary heap read at the chosen offset. This (not just the crash) is the read-primitive proof.

skip_lsbs controlled-write PoC: `0day-hunt/corecrypto_audit/cche_decompose_workdir/poc_cche_decompose_crash.c` (+ `poc_cche_decompose.c`, `poc_cche_compose.c`): the write leaf is `_cche_ciphertext_coeff_decompose+288` = vaddr 0x1802b9cfc, instruction `str x0, [x22]` where `x22 = ptexts[ptext_poly_idx]` (attacker pointer) and `x0 = plain_ctx` (deterministic library pointer). IPS captured: EXC_BAD_ACCESS / SIGSEGV / KERN_INVALID_ADDRESS at FAR `0xdeadbeef00000000` (planted sentinel), six attacker-controlled FARs across runs. It also leaks a `pctx+0xe2e8` heap pointer = ASLR slide.

Section 9d classification (apply it before you call it a write):
- Sentinel FAR (e.g. `0xdeadbeef00000000`) in a controllable location = controlled-pointer write (non-NULL, attacker-where, deterministic-what). Tier-A/B.
- FAR = 0x0 would be a NULL-deref DoS (NEG), not this bug; the decompose FARs are the planted sentinel, confirming attacker controls the `where`.
- For the nmoduli read: a clean `rv=-7` return on a mapped wild pointer is the read confirmation; the crash IPS is the upper/lower-bound confirmation that the pointer is genuinely wild.

Run each PoC twice in a clean shell; confirm the FAR matches the planted sentinel / the predicted stride.

## 7. Impact / tier

- nmoduli: arbitrary heap read (wild cipher_ctx pointer dereferenced for degree/nmoduli/moduli fields). Tier-A info-leak IF a consumer wire-decodes nmoduli; Tier-C on macOS today (hardcoded `#0x1`).
- skip_lsbs decompose: controlled-pointer write (`str x0,[attacker_ptr]`) + ASLR-slide leak (`pctx+0xe2e8` heap pointer). Per section 9d this is stronger than DoS: attacker-controlled `where`, deterministic `what`. Tier-A/S server->client IF the PIR reply delivers a malicious `skipLsbs` (reach concrete to `KeywordPirClient.decrypt`; transport delivery is the open piece).

## 8. Known walls (do not overclaim)

- PCC transport auth is Apple-side. Whether a server (or MITM) can actually deliver a malicious `nmoduli` / `skipLsbs` to the client depends on the closed-source PCC transport and PIR reply schema. The runtime write primitive is proven; the off-device delivery is NOT. Do not state full RCE.
- macOS nmoduli reach is closed: all 22 CryptoKitPrivate call sites bake `mov w{4,5},#0x1`. The nmoduli ticket's honest ceiling on macOS is "Tier-C source-code bug-class, no runtime reach". Only the iOS DSC could change this.
- `cc_assert` is a release no-op: `ccpolyzp_po2cyc_ctx_chain.h:86` looks guarded but isn't. Never cite a `cc_assert` as a defense; only `cc_require_or_return` survives to production.
- No-consumer siblings are NEG, even with a real disasm-level bug + crash IPS:
  - `ccpolyzp_po2cyc_bytes_to_coeffs` OR-gate OOB heap write: confirmed SIGBUS FAR `0x10261c000` on 26.5, but ZERO importers of `_cche_bytes_to_coeffs`. NOGO (`ccpolyzp_bytes_to_coeffs_NOGO.md`).
  - `cche_galois_key_load` / `cche_relin_key_load` uint32 wrap: `galois_key.c:296/:312` wrap real, but ZERO importers, and the wrap needs `ngalois_elts ~ 2.86e9` -> ~41 years to drain the uniqueness loop. `relin_key.c:183` uses 64-bit math (immune). NOGO (`cche_galois_relin_NOGO.md`).
  - `ccsigma_mfi.c:84` transcript wrap: smallest bypass `transcript_size = 2^64 - 67` always faults the stack guard before the partial-overwrite primitive, AND zero shipped consumers. NOGO (`ccsigma_mfi_NOGO.md`).
  Lesson: a clean crash IPS does not save a no-reach finding. Run `dyld_info -imports -all_dyld_cache | grep _<symbol>` first; no importer = NEG, hold it.

## appleworm-mem loop

- Each new sibling instance (a deserialize/decompose entry missing the compose gate) gets its own memory entry as it lands: the entry function name + `file:line` of the subtract, the gated-compose counterpart, the disasm vaddr, and the captured FAR. Update `project_corecrypto_audit.md` immediately, not at session end.
- Before re-hunting any cche function, check the NOGO list above (`bytes_to_coeffs`, `galois/relin_key_load`, `ccsigma_mfi`, `ccz`, `ccnistkdf`); do not re-investigate without a concrete shipped consumer.
- When reach status changes (e.g. an iOS DSC shows a wire-decoded nmoduli, or Apple comments on a ticket), log the verbatim response + new tier in `project_apple_bounty.md` and cross-link from the corecrypto memory.
- If a ticket comment asks "what's the reach", the addendum is pre-staged: CKP stub `0x23f92924c -> _cche_ciphertext_coeff_decompose_nptexts`, helper `0x23f8da440` (builds skip_lsbs with no upper bound), caller chain to `PIR.KeywordPirClient.decrypt`, Swift type `HE.SerializedCiphertext.skipLsbs: Array<Int>` is server-provided, plus a fake-PIR-server reply demonstrating the same FAR signature end-to-end.
