---
name: firmware-static-leads
description: >
  Generate APPLEWORM leads from decrypted Apple firmware (IPSW, SystemCryptex, RecoveryOS,
  iBoot, SEP, SPTM, TXM) by scanning for hardcoded private keys, suspicious certificates,
  dev/test/local trust roots, and high-value trust-boundary symbols. Use when a new
  iOS/iPadOS/macOS firmware lands or when a decrypted firmware tree is available.
  Static secrets are HOLD until a runtime artifact proves a trust path still accepts them.
---

# Firmware static leads — secrets and trust artifacts in Apple firmware

## Trigger

A new IPSW / restore bundle / firmware update is staged, or you have a decrypted
firmware tree (mounted SystemCryptex/RecoveryOS, extracted `dyld_shared_cache`
slices, iBoot, SEP, SPTM, TXM).

## Invariant

Production firmware should not ship private signing keys, unexpired dev/test trust
roots, or local-signing functions that bypass Apple's server-attestation boundary.
When these artifacts are present in publicly downloadable firmware, they are leads
until proven unreachable or already hardened.

## Derive-don't-hardcode

Do not carry a fixed list of keys or cert names. Derive targets every time:

1. Enumerate firmware inputs from `data/intel/<platform>_variant_targets.json` or an
   explicit `--ipsw` / `--firmware-root` path.
2. Walk candidate binaries:
   - `dyld_shared_cache_arm64e.*`
   - `iBoot*`, `sep-firmware*`, `sptm*`, `txm*`
   - Any decrypted APFS volume mounted from the IPSW.
3. Scan for PEM private-key markers (`-----BEGIN .* PRIVATE KEY-----`) and PEM/DER
   X.509 certificates.
4. Parse every certificate subject/issuer for keywords: `TEST`, `DEV`, `LOCAL`,
   `FDR-LOCAL`, `ROOT`, `UCRT`, `Raptor`, `VMHost`, `Attestation`, `Activation`.
5. Grep symbols and strings for trust-boundary functions:
   - `AMFDRCryptoCreateLocalSigned*`
   - `evaluateBAATrust*`, `DeviceIdentityProcessVMRequest`
   - `humb.apple.com`, `fdr-dev@group.apple.com`
   - `FDR-LOCAL`, `FDR-LOCAL-V1`, `FDR-CA1-ROOT-LOCAL`
6. Verify every extracted private key against every extracted certificate by public-key
   equality. A key without a matching cert is still recorded, but confidence is lower.
7. Run the same Capstone ring-desync / length-trust idiom scanner from
   `work/bootrom_pattern_hunt/extract_ring_patterns.py` against raw firmware slices.

## Gated-vs-ungated differential

The security decision is: **server-attested signing vs local/dev signing**. Production
paths should require Apple's server (BAA/FDR-OTA). A locally-trusted dev/test key or a
function named `CreateLocalSigned*` that can run in production is the asymmetry.

## Trigger surface / reach

Static artifacts in firmware do NOT prove reach. They prove the *material* exists.
Reach must be shown separately:

- The key/cert is loaded by a production code path (symbol/string evidence).
- A signature generated with the extracted private key is accepted by a real restore,
  recovery, activation, or SEPOS/iBoot verification flow.
- For mutable firmware (iBoot/SEP where patchable), a code path can be reached during
  normal boot or restore.

### Binary inspection admission

Filesystem extraction is allowed to contain resource-only bundle directories. Never
infer that a bundle executable exists from a key/certificate path or bundle name.
Before local binary inspection, require both `test -f "$candidate"` and `file
"$candidate"` identifying a Mach-O. Do not run `strings`, `otool`, `nm`, or
`codesign` on a synthesized or missing executable path; that failure is
`invalid-command`, not reachability evidence.

When the executable is absent but the staged build has a dyld shared cache, resolve
the exact install-name/image there and inspect it with bounded `ipsw dyld` commands
(`ipsw dyld macho`/`symaddr`, then bounded disassembly or single-image extraction).
If neither a regular Mach-O nor an exact cache image exists, record
`consumer-binary-absent` and stop binary reach claims while preserving the static
artifact lead.

## Gate-0 Verify (mandatory)

A static key/credential leak is **HOLD** until you have one of:

- A crash/panic IPS in a distinct victim process that accepted attacker-forged data
  signed with the leaked key.
- A dtrace/kernel-log line showing the privileged side verified and accepted a
  locally-signed certificate or signature.
- A captured observable side-effect: e.g., restore/activation proceeds with a
  FDR-LOCAL-signed CSR when it should have rejected it.

Do not submit static extraction alone. Apple has hardened some FDR-LOCAL paths
(iOS 26.3 activation); the leak is still reportable but the submission must include
a clear extraction PoC, the trust path audited, and a runtime proof-of-acceptance
where possible.

## Known walls

- **Expired certificates** — record them, but they are not active trust material.
- **Already-public keys** — e.g., usbliter8-class published material; do not resubmit.
- **Test roots never loaded in production** — if the symbol/string search shows no
  production consumer, downgrade to info/low.
- **SEPOS / iBoot code unreachable without BootROM primitive** — the material exists
  but exploitation requires a separate SecureROM bug; treat as context, not a ready lead.
- **Duplicates across slices** — the same key/cert may appear in multiple
  `dyld_shared_cache` slices; deduplicate by SHA-256 of the public key.

## The appleworm-mem loop

Before a firmware scan:
```bash
appleworm-mem recall
```

After emitting leads:
```bash
appleworm-mem observe -surface <platform>-firmware -strategy firmware-static-lead \
  -outcome signal -novel -evidence work/leads/fsl_<key>/manifest.json \
  -note "firmware-secret: <description>; HOLD pending runtime trust-path proof"
```

If a runtime acceptance proof is later obtained:
```bash
appleworm-mem promote -format firmware-secret -file <artifact>
appleworm-mem learn -surface <platform>-firmware \
  -claim "<platform> <build> ships <artifact>; trust path proven by <artifact>" \
  -validated -reward 5
```

## Tooling

- `scripts/firmware-static-lead-generator.py` — scan an IPSW or firmware tree and
  emit APPLEWORM lead manifests.
- `scripts/variant-firmware-static-leads.sh` — autostage wrapper that runs the
  generator for each platform.
- These are wired into `scripts/variant-autostage.sh`.
