---
name: appleworm-firmware-leads
description: >
  Generate APPLEWORM leads from a newly-staged Apple IPSW by extracting/decrypting
  firmware artifacts (dyld_shared_cache, kernelcache, iBoot, SEP, SPTM/TXM,
  RestoreRamDisk, selected daemons) and scanning for hardcoded private keys,
  dev/test/local trust roots, and high-value trust-boundary symbols.  Static
  secrets are HOLD until a runtime artifact proves the trust path is still
  reachable.
---

# APPLEWORM firmware lead generation

## Trigger

Use this skill when:

- A new `.ipsw` restore bundle lands in `work/<platform>_firmware/`.
- `variant-autostage.sh` reaches the firmware-leads step.
- You have an explicit `--ipsw` path and want to seed the hunter with
  evidence-backed static leads.

## Invariant

Production firmware should not ship private signing keys, unexpired dev/test
trust roots, or local-signing functions that bypass Apple's server-attestation
boundary.  When these artifacts are present in publicly downloadable firmware,
they are **leads**, not findings, until reachability is proven at runtime.

## Workflow

1. **Recall memory** before touching the firmware:
   ```bash
   appleworm-mem recall
   ```

2. **Run the module** either through the Go activity or the stage script:
   ```bash
   # Preferred: let the stage script handle extraction + scanning + memory
   bash work/appleworm_firmware_module/scripts/stage_firmware.sh \
     --ipsw work/ios-26.5.2-fs/iPhone17,1_26.5.2_23F84_Restore.ipsw \
     --platform ios \
     --build 23F84
   ```
   or from a hunter agent:
   ```javascript
   await activities.GenerateFirmwareStaticLeads({
     ipsw_path: "work/ios-26.5.2-fs/iPhone17,1_26.5.2_23F84_Restore.ipsw",
     platform: "ios",
     build: "23F84",
   });
   ```

3. **Inspect the summary**:
   ```bash
   cat work/variant-firmware-static-leads/ios_23F84_summary.json
   ```

4. **Inspect each lead manifest** under `work/leads/fsl_ios_23F84_*/`.

## AEA1 decryption

If the IPSW contains AEA1-encrypted DMGs, provide a pem-db:

```bash
bash work/appleworm_firmware_module/scripts/stage_firmware.sh \
  --ipsw work/ios-26.5.2-fs/iPhone17,1_26.5.2_23F84_Restore.ipsw \
  --platform ios --build 23F84 \
  --pem-db data/intel/ios_fcs_keys.json
```

If you do not have a pem-db, the script will attempt `ipsw extract --fcs-key`
to extract bundled fcs-key PEMs.  Build a reusable pem-db by collecting those
PEMs into a JSON object mapping AEA file ID → base64 PEM.

## High-value targets

The scanner looks for:

- **Private keys**: PEM/DER/PKCS#12 markers anywhere in firmware or filesystem.
- **Certificates**: especially subjects/issuers containing `TEST`, `DEV`,
  `LOCAL`, `FDR-LOCAL`, `FDR-LOCAL-V1`, `FDR-CA1-ROOT-LOCAL`, `UCRT`,
  `Raptor`, `VMHost`, `Attestation`, `Activation`, `fdr-dev@group.apple.com`.
- **Trust-boundary symbols/strings**:
  - `AMFDRCryptoCreateLocalSigned*`
  - `evaluateBAATrust*`
  - `DeviceIdentityProcessVMRequest`
  - `humb.apple.com`
  - `fdr-dev@group.apple.com`
  - `FDR-LOCAL`, `FDR-LOCAL-V1`, `FDR-CA1-ROOT-LOCAL`

## Reachability gate (mandatory)

A static extraction is **HOLD**.  Do not promote it without one of:

- A crash/panic IPS in a distinct victim process that accepted attacker-forged
  data signed with the leaked key.
- A dtrace/kernel-log line showing the privileged side verified and accepted a
  locally-signed certificate or signature.
- A captured observable side-effect such as restore/activation proceeding with a
  `FDR-LOCAL`-signed CSR when it should have rejected it.

When the module emits a lead, it records:

```bash
appleworm-mem observe \
  -surface <platform>-firmware \
  -strategy firmware-static-lead \
  -outcome hold \
  -novel \
  -evidence work/leads/fsl_<platform>_<build>_*/manifest.json \
  -note "reachability gate: static key/cert/symbol in <build>; HOLD pending runtime trust-path proof"
```

If you later obtain a runtime acceptance proof:

```bash
appleworm-mem promote -format firmware-secret -file <artifact>
appleworm-mem learn \
  -surface <platform>-firmware \
  -claim "<platform> <build> ships <artifact>; trust path proven by <proof>" \
  -validated -reward 5
```

## Known walls

- **Expired certificates** — record, but not active trust material.
- **Already-public keys** — do not resubmit.
- **Test roots with no production consumer** — downgrade to info/low.
- **SEPOS / iBoot code unreachable without a BootROM primitive** — context only.
- **Duplicates across slices** — deduplicated by SPKI SHA-256.

## When to stop

Stop static extraction and move to runtime proof when you have a concrete key +
certificate pair or a trust-boundary symbol with a plausible production
consumer.  Do not keep scanning wider filesystem patterns hoping for more of the
same material; the asymmetry is server-attested vs local/dev signing — chase
that boundary.
