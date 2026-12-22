---
name: android-cam-offline-atlas
description: 当用户要求提取、解析或离线逆向手机「传感器模式表 / 相机模式表 / 固件模式表」、下载或解包手机 OTA 固件（小米 / vivo / OPPO / 一加 / 华为 / 荣耀 / 红米 / 三星）查全镜头分辨率/帧率/模拟增益/ISO/2x和4x ISZ/DCG/LOFIC 时**必须第一时间触发本技能**。Baby-proof, low-context workflow for extracting verified Android/HarmonyOS offline camera sensor mode atlases (HTML, Markdown, JSON, thought-chain, progress) from OTA URLs, local OTA .zip files, or unpacked firmware folders (`com.qti.sensormodule.*.bin` / `com.qti.sensor.*.so` / MTK `imgsensor*.ko`).
metadata:
  short-description: 离线固件全镜头传感器模式表与 DCG/ISZ/LOFIC 逆向（支持查包/本地zip/解包/渲染）
---

# Card 1: Offline Sensor Mode Atlas — Router Card (Read This First)

You are generating an **offline camera sensor mode atlas** from an unpacked firmware folder (`<INPUT_DIR>`) into a clean output workspace (`<WORK_DIR>`).

## 7 Iron Rules (NEVER Break These)

1. **NEVER read other live-ADB / KernelSU / overclock tutorials** during an offline atlas task. Only read the single Card routed below + `references/card-4-sensor-hdr-dictionary.md`.
2. **NEVER hand-write throwaway `probe1.py .. probe20.py` scripts** or regex-search raw numbers like `8192` or `0x5002` across `.bin` files. Always run `scripts/ocs_atlas.py` first. If a small helper script is ever needed, edit ONE single script in place — NEVER spawn `probe2.py`, `probe3.py`, ...
3. **NEVER hand-edit giant 300 KB JSON files or hand-write multi-thousand-line HTML tables.** Write ONLY a compact `review.json` (~50–100 lines), then let `ocs_atlas.py finalize` and `ocs_render.py` build the final JSON, HTML, and Markdown deterministically.
4. **NEVER guess or overclaim DCG / LOFIC.** Every `ON_CHIP_DCG14` or `LOFIC` label MUST pass `ocs_atlas.py sanity --strict-final` and match `references/card-4-sensor-hdr-dictionary.md`.
5. **NEVER mistake OEM high-level HAL/usecase selector configs for the hardware sensor mode table!** High-level JSON/XML routing configs (such as OEM `sensormode-selector/*.json` or `aispsensormodesettings.json`) only describe logical app/usecase names — they lack real LLP/FLL, line rate, OP clock, CSI VC/DT, analog gain, and sensor I²C registers. The real silicon mode tables ALWAYS live inside compiled sensor binaries (`com.qti.sensormodule.*.bin` + `com.qti.sensor.*.so` on Qualcomm, or `imgsensor*.ko` + `libmtkcam_metastore.so` on MediaTek). Read OEM selector JSONs ONLY as a secondary cross-check after decoding the sensor binaries!
6. **External Blackboard (`<WORK_DIR>/WORK_STATE.md`, max 40 lines) — Anti-Amnesia Law:** After EVERY completed stage (`OTA_FETCH` → `SCAN` → `EXTRACT` → `REVIEW` → `RENDER`), overwrite `<WORK_DIR>/WORK_STATE.md` with 4 short bullets: `Stage Done`, `Verified Files`, `Locked Facts/Offsets`, `Next Single Action`. After ANY `context compacted` message, **read `<WORK_DIR>/WORK_STATE.md` FIRST** and resume from `Next Single Action` — NEVER re-probe already solved stages!
7. **Hard Stdout Cap (`<= 60 lines` per command):** NEVER print raw hex dumps or thousands of register lines to stdout (large stdout floods the 64K KV budget and triggers amnesia). Redirect verbose output to a file in `<WORK_DIR>/` and print only `<= 60` summary lines.

## Step -1 — Need to Download or Unpack Firmware First? (OTA URL, Device Name, or Local `.zip`)

If the user gave you a **device model/codename, OTA URL, or a local OTA `.zip`** instead of an already-unpacked camera folder, open and follow **[Card 0: Autonomous OTA Fetch & Unpack](references/card-0-ota-fetch-unpack.md)** first (`scripts/ocs_ota.py lookup -> fetch (--url or --zip) -> unpack`, extracting **ONLY** `vendor + odm` on Qualcomm or `vendor + odm + vendor_dlkm` on MediaTek — **NEVER** extract all 35 partitions / 8 GB `system.img`!), then come right back to Step 0 below with `<INPUT_DIR> = <WORK_ROOT>/extracted`.

## Step 0 — Run `scan` Immediately

Resolve `<PYTHON>` (`python`, `python3`, or `py -3`) and `<SKILL_DIR>` (the folder containing this `SKILL.md`), then run:

```bash
<PYTHON> <SKILL_DIR>/scripts/ocs_atlas.py scan "<INPUT_DIR>" --out "<WORK_DIR>/scan.json"
```

## Step 1 — Obey the Printed `ROUTE` Verdict

Read the line `ROUTE : ...` printed by `scan`:

- **`ROUTE : CARD_2_STANDARD_PIPELINE`**
  - All sensor binaries have a built-in deterministic decoder.
  - Open and follow ONLY: [Card 2: Standard Pipeline](references/card-2-standard-pipeline.md) and [Card 4: CMOS & HDR Dictionary](references/card-4-sensor-hdr-dictionary.md).
- **`ROUTE : CARD_3_NO_DECODER_PLAYBOOK`**
  - At least one sensor binary has NO built-in decoder yet (unknown container version, MediaTek, Kirin, etc.).
  - Open and follow ONLY: [Card 3: No-Decoder Playbook](references/card-3-no-decoder-playbook.md) and [Card 4: CMOS & HDR Dictionary](references/card-4-sensor-hdr-dictionary.md).
  - Obey Card 3's **3-Round Circuit Breaker**: if 3 structured attempts fail `sanity`, run `handoff` and stop cleanly instead of looping.

## Output Privacy Rule

- Never copy `.bin` or `.so` files into the final deliverables folder.
- Never write personal workstation paths (such as user home directories) inside `review.json`, HTML, or Markdown reports.
