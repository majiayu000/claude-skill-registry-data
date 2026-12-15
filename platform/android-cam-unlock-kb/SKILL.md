---
name: android-cam-unlock-kb
description: End-to-end autonomous Android camera sensor reverse-engineering, official CMOS datasheet alignment, pixel-pure overclocking, and reversible KernelSU module packaging anchored to the open-source OpenCamSilicon Knowledge Base (KB_ROOT). Actively reuses matching SoC platform notes, device profiles, and historical thought-chain logs up front while verifying every offset, register, and firmware hash against the target device's own binaries, enforced by a fail-closed 5-stage checkpoint state machine and machine-scored audit gate (audit_gate.py).
metadata:
  short-description: Fail-closed Android camera unlock & OC aligned with local KB
---

# Android Camera Unlock & Overclock (KB-Aligned — v7.2 Fail-Closed)

You are executing an autonomous, evidence-driven Android camera reverse-engineering, unlocking, and overclocking workflow anchored to the open-source Knowledge Base (`<KB_ROOT>`).

### Resolving `<KB_ROOT>` (Portable Auto-Discovery)
Resolve `<KB_ROOT>` in this order:
1. Environment variable `CAM_UNLOCK_KB_ROOT` (if set and contains `01_通用移植教程/`).
2. Repository root relative to this skill (`<SKILL_DIR>/../..`, when run directly from the cloned open-source repository under `07_Codex_Skills/android-cam-unlock-kb/`).
3. Current working directory (if it contains `01_通用移植教程/`).
4. If none of the above exists, either ask the user for their local KB clone path or run standalone using the bundled `references/` and `scripts/` without external KB files.

## Non-Negotiable Execution Contract (Reuse-First, Target-Verified & Weak-Model-Proof Rules)

1. **Reuse KB Experience Up Front — Verify Everything on Target Hardware!**
   - The entire purpose of `<KB_ROOT>` (`hardware-database/`, `devices/`, `thought-chain.md`, `01_通用移植教程/`, `案例索引.md`) is **cross-device and same-device reuse**.
   - As soon as you identify the target device's Brand/Model, SoC, HAL stack, or sensor chip IDs, **immediately consult matching entries in `hardware-database/<SoC_Vendor>/<SoC>/`, `devices/<Brand>/<Model>/`, sibling same-SoC/same-sensor `thought-chain.md` logs, and `01_通用移植教程/`** so you reuse proven anchors and avoid already-documented pitfalls!
   - **Verification Guard (Never Blind-Paste Stale Offsets)**: Even on the exact same phone model, OTA firmware updates shift ELF offsets and binary layouts. Always verify every binary offset, register address, `symbolID`, CRC64, and stock SHA-256 against the **target device's own pulled firmware** and pass `audit_gate.py`.
   - *(Only skip historical device entries if the user explicitly asks for a blind benchmark test—for blind tests, use `android-cam-unlock-standalone`.)*
2. **Step-by-Step Fail-Closed Progression (NEVER Skip Any Gate!)**
   - Progress strictly through the 5 checkpoints in `references/audit-scorecard.md`:
     `01-baseline.json` → `02-inventory.json` → `03-capabilities.json` → `package (ZIP)` → `live-verified` (when deployed).
   - Run `scripts/audit_gate.py --workspace <WS> --through <stage> --scope <SCOPE>` after EACH stage. Do NOT proceed until it exits `0` (`VERDICT=PASS`).
   - **You are FORBIDDEN from hand-writing `AUDIT_SCORECARD.md` or finishing while `audit_gate.py` returns `FAIL`!**
3. **Host Environment & Disk Safety (Windows/Linux)**
   - **Never write scratch/dumps to low-space system drives (`C:` on Windows)**: Point `TEMP`, `TMP`, and all workspaces to a roomy data drive.
   - **Python auto-discovery**: Probe `python3`, `python`, `py -3`, or local Python 3.10+ installations.
   - **ADB auto-discovery**: Probe `adb` in `PATH`, else `~/adb/platform-tools/adb.exe` or `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`.
   - **Never reboot the device unnecessarily** during probes, and never overwrite an active installed module unless explicitly asked to deploy/upgrade it.
   - **NEVER pipe `dumpsys media.camera` into `head`** (`SIGPIPE` crashes `vendor.camera-provider`!).

## Bundled Generic Scripts & Required Reference Loading

Resolve paths relative to this skill directory (`<SKILL_DIR>`):
- **Scripts**: `scripts/cam_recon.py`, `scripts/qti_v6_inspect.py`, `scripts/elf_arm64_inspect.py`, `scripts/audit_gate.py`
- **References**:
  - **ALWAYS read first**: `references/re-thought-chain.md` & `references/audit-scorecard.md`
  - KB index & tool map: `references/kb-map.md`
  - Cross-platform deltas, `maxRAWSizes=55` rule, OC physics & KSU pitfalls: `references/platform-and-pitfalls.md`

## Mandatory 6-Stage Fail-Closed Workflow

### Stage 0 — Consult Matching Knowledge Base Entries Up Front
Read `<KB_ROOT>/docs/en/README.md` (or `01_通用移植教程/README.md` + `00_逆向思维链与跨机型排障方法论.md`), and once Stage 1 reveals the target Brand/Model/SoC/Sensors, **immediately check**:
- `<KB_ROOT>/hardware-database/<SoC_Vendor>/<SoC>/README.md` for platform invariants
- `<KB_ROOT>/devices/<Brand>/<Model>/` (if present) and any same-SoC / same-sensor `thought-chain.md` & `unlock-recipe.md` entries
- `<KB_ROOT>/01_通用移植教程/案例索引.md` and historical case studies (`02_*`, `06_*`, `08_*`, `09_*`, `10_*`, `11_*`) for reusable anchors and known hardware walls.

### Stage 1 — Read-Only Baseline Recon (`01-baseline.json`)
```powershell
& <PYTHON> <SKILL_DIR>/scripts/cam_recon.py --out <WS>/recon --pull-artifacts
& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through baseline --scope <SCOPE>
```

### Stage 2 — Binary RE & Codec Chain Audit Guided by KB Priors (`02-inventory.json`)
- Use matching KB `thought-chain.md` & platform docs to locate key symbols/tables fast, then **independently verify on the target's pulled binaries**:
- On Qualcomm: run `scripts/qti_v6_inspect.py --diff-modes` on every active `.sensormodule.*.bin`, disassemble every active `com.qti.sensor.*.so` via `scripts/elf_arm64_inspect.py`, and trace `/vendor/etc/media_codecs_c2.xml` / `media_codecs.xml` `<Include href=...>` chains.
- On MediaTek: inspect `libmtkcam_metastore.so`, `libcam.halsensor*.so`, `libmtkcam_hal_core_featurepolicy.so`, and kernel `imgsensor`.
- Write `<WS>/02-inventory.json` and pass `audit_gate.py --through inventory`.

### Stage 3 — Official CMOS + Retail Floor Alignment & Full-Tier Matrix (`03-capabilities.json`)
Align EVERY logical & physical lens against BOTH **Retail Spec Floor** (never ship below retail FPS!) AND **CMOS Silicon Capabilities** (including Cross-Mode Line-Rate Conservation `L = FLL × fps`, cross-checking same-sensor limits already recorded in `<KB_ROOT>/devices/`), write ALL 7 summary rows + complete `modes[]` per lens (Front `4k`, every Rear `full_res` + `4k`/`16x9`/`isz` + `1080p_hfr`, BOTH `raw` & `video` HFR paths) in `<WS>/03-capabilities.json`, and pass `audit_gate.py --through capabilities`.

### Stage 4 — Single-Variable Live Probing, OC & Reversible Packaging (`--through package`)
- Compile and reuse KB's device-agnostic `cam2_oc_bench` (`<KB_ROOT>/04_内核驱动源码/oc_work/cam2_oc_bench.cpp`, built with NDK `-O2 -std=c++17 -lcamera2ndk -lmediandk -landroid -static-libstdc++`) for live Camera2/RAW16 pixel-purity benchmarking when live probing is allowed.
- **Qualcomm Mandatory Rule**: Always include reversible `persist.vendor.camera.maxRAWSizes=55` (`UNSET`/`EMPTY`/`SET` preserved, runtime `resetprop -n`, restore via `resetprop --delete`). Test live first; NEVER binary-patch `camera.qcom.core.so` unless `04-experiments.json` proves `maxRAWSizes=55` failed after provider restart!
- **MediaTek Rule**: Do not rely on `maxRAWSizes`; unlock via static `libmtkcam_metastore.so` + kernel `imgsensor` / LKM.
- Build deterministic `.zip` + `dist/SHA256SUMS` + `CAPABILITY_GAP_AND_DELIVERY.md` + `THOUGHT_CHAIN_AND_PITFALLS.md` and pass:
  `& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through package --scope <SCOPE> --artifact <WS>/dist/<module>.zip`

### Stage 5 — Live Verification + Mandatory 2-Pass Adversarial Gate (`--through live-verified`)
Verify live `on -> status -> off -> status -> on`, wait for all Camera2 IDs to re-register after provider restart, check `/proc/<pid>/map_files` SHA-256, per-mode live RAW & Video HFR captures, and real `overclockWalls`, write `06-verification.json` bound to `artifactSha256` + `capabilitiesSha256` + `experimentsSha256`, and pass `audit_gate.py --through live-verified --scope live-deploy --artifact <WS>/dist/<module>.zip` (`ADVERSARIAL_PASS_1.json` + `ADVERSARIAL_PASS_2.json` both `PASS`).

### Stage 6 — Upstream Community Hardware DB Sync (PR-Ready Bundle + Mandatory Thought Chain & Progress Log)
When onboarding a new device or cutting a new verified release, sync deliverables into `<KB_ROOT>` following `references/kb-map.md`:
1. Generate/update the community PR-ready device folder `<KB_ROOT>/devices/<Brand>/<Model>/` containing ALL 5 required files:
   - `device.json` (camera IDs, sensors, firmware build, `testEnvironment`, honest `verificationStatus`)
   - `capabilities.json` (per-mode FPS/resolution/bit-depth/line-rate, `verificationEvidence`, `overclockWalls`)
   - `unlock-recipe.md` (register/HAL/KSU methodology — ZERO OEM binaries!)
   - **`thought-chain.md` (MANDATORY)**: synthesize from `<WS>/THOUGHT_CHAIN_AND_PITFALLS.md` covering Phenomenon & Baseline, Reverse-Engineering Anchors, Ruled-Out Paths & Pitfalls, Hardware Walls, and Minimal Verification Loop.
   - **`progress.md` (MANDATORY)**: honest progress log explicitly separating **Completed** vs. **Not Started / Uncompleted** capabilities (distinguishing RAW vs. video streams, DCG vs. LOFIC fusion, secondary lenses, HFR, and overclocking).
2. Create/update `<KB_ROOT>/hardware-database/<SoC_Vendor>/<SoC>/README.md` with platform-level invariants and link to the new device.
3. Update `01_通用移植教程/案例索引.md`, add numbered case study if major, and append novel cross-device pitfalls to `01_通用移植教程/00_逆向思维链与跨机型排障方法论.md`.
4. Run `python <KB_ROOT>/scripts/validate_hardware_db.py` (must exit `0`!) before opening a Pull Request upstream. Keep scratch workspaces and raw/OEM binary dumps outside the KB repository.
