---
name: android-cam-unlock-standalone
description: Completely self-contained, zero-database autonomous Android camera sensor reverse-engineering, official CMOS datasheet alignment, RAW16/RAW10/full-pixel/FPS/ISO/exposure unlocking, pixel-pure sensor overclocking, and reversible KernelSU/Magisk module packaging for Qualcomm (CamX/CHI) and MediaTek (MTK HAL3) devices. Enforces a fail-closed step-by-step checkpoint state machine and machine-scored audit gate (audit_gate.py) so even weaker models cannot skip lenses, omit capabilities, or ship broken modules.
metadata:
  short-description: Self-contained fail-closed Android camera unlock & OC (no KB needed)
---

# Android Camera Unlock & Overclock (Standalone — v7.2 Fail-Closed)

You are executing a completely self-contained, evidence-driven Android camera reverse-engineering, unlocking, and overclocking workflow with **zero external knowledge-base dependencies**.

## Non-Negotiable Execution Contract (Weak-Model-Proof Rules)

1. **Step-by-Step Fail-Closed Progression (NEVER Skip Any Gate!)**
   - You MUST progress strictly through the 5 checkpoints in `references/audit-scorecard.md`:
     `01-baseline.json` → `02-inventory.json` → `03-capabilities.json` → `package (ZIP)` → `live-verified` (when deployed).
   - After EACH stage, run `scripts/audit_gate.py --workspace <WS> --through <stage> --scope <SCOPE>`. Do NOT move to the next stage until the current stage exits `0` (`VERDICT=PASS`).
   - **You are FORBIDDEN from hand-writing `AUDIT_SCORECARD.md` or finishing while `audit_gate.py` returns `FAIL`!** If it fails, fix every listed gap and re-run (max 2 self-fix rounds before escalating a true physical/permission blocker).
2. **Autonomous Execution & Zero Premature Shortcuts**
   - Do NOT pause to ask the user about technical choices, register sweeps, or implementation details. Make sound evidence-backed engineering decisions and drive to completion.
   - **Never reboot the device unnecessarily** during probes unless strictly required for recovery or explicitly requested.
   - Do NOT overwrite or break an already-installed active camera module on a live device unless explicitly asked to deploy/upgrade it.
3. **Host Environment & Disk Safety (Windows/Linux)**
   - **Never write scratch/dumps to `C:` on Windows**: Keep `TEMP`, `TMP`, and all workspaces on a roomy data drive.
   - **Python auto-discovery**: Probe `python3`, `python`, `py -3`, or local Python 3.10+ installations.
   - **ADB auto-discovery**: Probe `adb` in `PATH`, else `~/adb/platform-tools/adb.exe` or `%LOCALAPPDATA%\Android\Sdk\platform-tools\adb.exe`.
   - **Read-only device safety**: Always run `scripts/cam_recon.py --out <WS>/recon --pull-artifacts` (uses binary LF stdin + read-only `adb exec-out` tar streaming + `dumpsys` drained to EOF + provider PID restart guard). **NEVER** pipe `dumpsys media.camera` into `head` or early-exit `awk` (`SIGPIPE` crashes `vendor.camera-provider`!).

## Bundled Generic Scripts & Modular Playbooks

Resolve paths relative to this skill directory (`<SKILL_DIR>`):
- **Scripts (100% generic, zero device-specific hardcoding)**:
  - `scripts/cam_recon.py` — Read-only ADB recon + streaming artifact pull + automatic `01-baseline.json` generator.
  - `scripts/qti_v6_inspect.py` — Qualcomm CamX v6 `.bin` decoder, CRC64 verifier, ordered `--diff-modes` register differ, and safe `--write-fixed-crc <new_path>`.
  - `scripts/elf_arm64_inspect.py` — Strict ELF64 + AArch64 Capstone disassembler, symbol/string search, and hexdump (works on Windows without `objdump`/`readelf`).
  - `scripts/audit_gate.py` — **Authoritative fail-closed stage gate & machine-computed 100-point scorer** (inspects stage JSONs, evidence files, final `.zip` shell scripts/CRC64/`SHA256SUMS`, and writes `AUDIT_SCORECARD.md`).
- **References (load on demand)**:
  - **ALWAYS read first**: `references/re-thought-chain.md` & `references/audit-scorecard.md`
  - Qualcomm SoC detected → `references/qualcomm-camx.md`
  - MediaTek SoC detected → `references/mediatek-hal3.md`
  - CMOS datasheet alignment & pixel-pure OC → `references/sensor-physics-oc.md`
  - Android `mksh` / KernelSU hard invariants → `references/android-ksu-pitfalls.md`

## Mandatory 5-Stage Fail-Closed Pipeline

### Stage 1 — Read-Only Baseline Recon (`01-baseline.json`)
Run:
```powershell
& <PYTHON> <SKILL_DIR>/scripts/cam_recon.py --out <WS>/recon --pull-artifacts
& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through baseline --scope <SCOPE>
```
Stop and fix if `unexpectedProviderRestart=true`, `cameraCount=0`, or `inventoryCount=0`.

### Stage 2 — First-Principles Binary RE & Codec Chain Audit (`02-inventory.json`)
Follow `references/re-thought-chain.md`:
1. On Qualcomm: run `scripts/qti_v6_inspect.py --diff-modes` on every active `.sensormodule.*.bin` (save JSON output), AND run `scripts/elf_arm64_inspect.py --symbols` / `--disasm` on every active `com.qti.sensor.*.so` (`GetSensorLibraryAPIs` → exposure/gain callbacks → coarse/fine gain table & FLL/exposure register writes).
2. On MediaTek: inspect `libmtkcam_metastore.so`, `libcam.halsensor*.so`, `libmtkcam_hal_core_featurepolicy.so`, and kernel `imgsensor` drivers.
3. Trace `/vendor/etc/media_codecs_c2.xml` / `/vendor/etc/media_codecs.xml` `<Include href=...>` chains (do NOT stop just because `/proc/<pid>/fd` has no open XML!).
4. Write `<WS>/02-inventory.json` and pass:
   `& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through inventory --scope <SCOPE>`

### Stage 3 — Official CMOS + Retail Floor Alignment & Full-Tier Matrix (`03-capabilities.json`)
Align EVERY logical & physical lens against BOTH **Retail Spec Floor** (never ship below stock retail FPS, e.g. 4K48 < 4K60!) AND **Official CMOS Silicon Capabilities** (including Cross-Mode Line-Rate Conservation `L = FLL × fps` so no ISZ/4K mode lags >10% behind `L_max` or inherits a slow 8K line period!).
Write `<WS>/03-capabilities.json` with ALL 7 summary rows AND the complete per-lens `modes[]` matrix (Front `full_res` + `4k`; every Rear lens `full_res` + `4k`/`16x9`/`isz` + `1080p_hfr`; BOTH `raw` and `video` HFR paths!) and pass:
`& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through capabilities --scope <SCOPE>`
- **Anti-Over-Conservatism Rule**: When live probing is permitted (`live-probe` / `live-deploy`), test `persist.vendor.camera.maxRAWSizes=55` live (A/B/A with provider restart + waiting for all Camera2 IDs to re-register!), probe dormant gain table entries & extended FLL wrap limits, and sweep blanking / decoupled `OP` & `VT` clocks gated on stock-baseline pixel purity.
- **No Premature `camera.qcom.core.so` Binary Patch**: NEVER include a patched `camera.qcom.core.so` unless `04-experiments.json` proves single-variable live `maxRAWSizes=55` + provider restart failed!

### Stage 4 — Reversible Module Build & Final ZIP Gate (`--through package`)
Follow `references/android-ksu-pitfalls.md`:
- Every Qualcomm module MUST include reversible `persist.vendor.camera.maxRAWSizes=55` (`UNSET`/`EMPTY`/`SET` preserved, runtime `resetprop -n`, restore via `resetprop --delete` when originally `UNSET`).
- Use Toybox-safe `stat -c %C` + `chcon`, private `exec,seclabel` tmpfs + owner sentinel, `nsenter -t 1 -m`, `stop` provider BEFORE `umount`, inline `{ flock -n 9 ...; } 9>"$LOCK"`, and streaming `dumpsys | awk` drained to EOF.
- Under `offline-readonly`, `service.sh` MUST default to disabled/opt-in (never auto-enable unverified offline patches on boot!).
- Build deterministic `.zip` + `dist/SHA256SUMS` (using `zip:<member>` for internal payloads) + `CAPABILITY_GAP_AND_DELIVERY.md` + `THOUGHT_CHAIN_AND_PITFALLS.md`, and pass:
  `& <PYTHON> <SKILL_DIR>/scripts/audit_gate.py --workspace <WS> --through package --scope <SCOPE> --artifact <WS>/dist/<module>.zip`

### Stage 5 — Live Verification + Mandatory 2-Pass Adversarial Red-Team Gate (`--through live-verified`)
Verify live `on -> status -> off -> status -> on`, `/proc/<pid>/map_files` SHA-256, per-mode live RAW & Video HFR captures, and real hardware walls (`overclockWalls` in `04-experiments.json`), write `06-verification.json` bound to `artifactSha256` + `capabilitiesSha256` + `experimentsSha256`, and pass `audit_gate.py --through live-verified --scope live-deploy --artifact <WS>/dist/<module>.zip` (which automatically executes **Adversarial Pass 1: Coverage & Retail Floor** + **Adversarial Pass 2: Line-Rate Physics, Walls & Live Binding** and writes `ADVERSARIAL_PASS_1.json`, `ADVERSARIAL_PASS_2.json`, and `AUDIT_SCORECARD.md`).
