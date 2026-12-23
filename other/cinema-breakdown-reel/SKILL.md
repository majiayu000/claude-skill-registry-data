---
name: cinema-breakdown-reel
description: "Direct and render a deterministic 18s 16:9 Ultra HD 60fps cinema breakdown reel from any live Three.js Dual Cinema 3D web scene: final hero hook -> 2D plan / wireframe / clean clay -> depth & normal optical sweeps -> warm dusk lighting -> live 60fps Take Control interactive handoff. 100% offline MIT renderer with VBV bitrate compliance, procedural -14 LUFS sound design, and full-reel 5-gate QA."
license: MIT
metadata:
  author: Motion3D
  version: "1.1.0"
  pillar: video-skills
  skill_group: production
  category: cinema-breakdown
  difficulty: intermediate
  tier: free
  aspect_ratio: "16:9"
  quality_tier: "Ultra HD 60fps"
  default_duration_s: 18
  render_protocol: window.__KINO_RENDER__
  tags:
    - cinema-breakdown
    - 60fps
    - threejs
    - dual-cinema
    - architectural-film
    - take-control
    - deterministic-video
    - offline-mit
---

# Cinema Breakdown Reel

> **2026 Next-Generation 3D Process-Breakdown Film Skill (`16:9` · `18.0s` · `Ultra HD 60fps` · 100% Offline MIT)**
> Turns any real-time 3D web scene implementing `window.__KINO_RENDER__` into a stop-scroll cinema breakdown reel inspired by architectural documentary filmmaking: **95%+ pure 3D imagery, 0% legacy SaaS chrome**, culminating in a seamless deterministic **Take Control** live-interaction takeover.

---

## 1. Outcome & Visual Contract

Deliver a razor-sharp **18.00s · 16:9 · true 60.000 fps (1,080 frames)** MP4 master (VBV-compliant H.264 High, `bt709`, `+faststart`, `-14 LUFS` stereo AAC) plus machine-verifiable QA proof:

| Act | Timecode | Frames | Visual & Narrative Beat |
|---|---|---|---|
| **Act 1 · Hook** | `0.00–2.50s` | `0–149` | Full-bleed final hero twilight shot from frame 0 (`hud=0`, **no black fade-in**) — immediate 0.5s scroll-stop. |
| **Act 2 · Spatial Build** | `2.50–7.00s` | `150–419` | Crisp 2D architectural plan with gentle micro-push (`2.50–3.25s`) → gimbal-lock-free tilt into 3D hidden-line wireframe (`3.25–4.75s`) → diagonal optical sweep into anti-bleed Clean Clay (`4.75–7.00s`). |
| **Act 3 · Optics & Light** | `7.00–13.40s` | `420–803` | Diagonal optical pass sweeps (`Clay → Linear Depth → View Normal → Full PBR Beauty`) → smooth dusk illumination (`|Δluma|` cliff-free) → brisk Bezier entry through the open doorway. |
| **Act 4 · Take Control** | `13.40–18.00s` | `804–1079` | Restrained Swiss HUD fades in (`13.40s`) → deterministic `dt = 1/60s` virtual-clock live interior drag, `3D` cutaway click & orbit, `Plan` glance + room click flying cleanly to exterior, and a calm `1.15s` closing hero frame. |

---

## 2. Hard Anti-Legacy & Compliance Guardrails

- **Zero 2025 SaaS Tropes:** No dark code-diff terminals, no white KPI metric cards, no CLI command pills, no neon purple-blue gradients, no floating debug boxes.
- **High-Legibility Safe-Zone Index:** Chapter captions sit in the **top-left safe zone** (clear of 2D Plan bottom-left scale bars and mobile video scrub bars) inside a restrained frosted-obsidian hairline nameplate (`WCAG AAA` contrast across bright Plan, Wireframe, Clay, Depth, Normal, and Dusk).
- **Zero Source Contamination:** Never modify target 3D scene files during capture. All captions, cursor overlays, click ripples, and virtual-clock interaction drivers are injected ephemerally at render time.
- **Zero Frame-Rate Cheating:** Act 4 live interaction runs on the injected deterministic virtual clock (`dt = 1/fps` per frame)—never real-time `setTimeout` screen capture.
- **100% Offline MIT Stack:** Zero external CDNs, cloud APIs, or copyrighted music. Requires only local `Node >= 22` (or `Node >= 18` + `Playwright`), Chrome/Chromium, `ffmpeg`/`ffprobe`, and `Python 3` (`numpy`, `Pillow`, optional `PyYAML`).
- **Quality Copy Standard:** Describe output quality to users as **Ultra HD 60fps / 超清4K**.

---

## 3. One-Command Render & 5-Gate QA

Check all local runtime dependencies (`Node`, `Chrome/Playwright`, `ffmpeg`, `ffprobe`, `Python 3 + numpy + Pillow`):

```bash
node scripts/render-cinema-breakdown.mjs --check-env
```

Synthesize choreography-synced deterministic `-14 LUFS` soundtrack (or pass your own via `--audio`):

```bash
python3 scripts/synth_cinema_audio.py \
  --choreography references/koen-pavilion.choreography.json \
  --out /path/to/qa/cinema_audio.wav
```

Render full 18.0s true-60fps master MP4 (accepts `--scene-dir <dir>` or `--url <http-url>`) + automatic `rear_180_audit.png` & `mobile_390_audit.png`:

```bash
node scripts/render-cinema-breakdown.mjs \
  --scene-dir /path/to/3d-scene-dir \
  --choreography references/koen-pavilion.choreography.json \
  --audio /path/to/qa/cinema_audio.wav \
  --resolution 1920x1080 \
  --out /path/to/qa/cinema-breakdown-60fps.mp4 \
  --audit-dir /path/to/qa
```

*(Pass `--resolution 3840x2160` for native 4K60 export — automatically selects H.264 `High@L5.2` VBV.)*

Run the upgraded 5-gate QA verifier (VBV bitrate/GOP/bt709/LUFS/render-errors, 180° rear elevation, 390px mobile overflow, full-reel 1,080-frame flash/freeze scan + dual 12-frame anti-judder bursts, 16-frame contact sheet, and recursive directory YAML/copy lint):

```bash
python3 scripts/verify_cinema_breakdown_qa.py \
  --video /path/to/qa/cinema-breakdown-60fps.mp4 \
  --audit-dir /path/to/qa \
  --skill-dir . \
  --choreography references/koen-pavilion.choreography.json \
  --report /path/to/qa/qa_report.json
```

---

## 4. Mandatory Eyes-On Verification Loop

Inspect every generated visual artifact directly before delivery:

1. `qa_contact_sheet_16f.png` — Verify frame 0 hooks immediately, top-left nameplate is crisp on every pass, Act 4 interaction stays framed on architecture with zero wall clipping, and closing hold is calm.
2. `qa_burst_a_sweep_12f.png` & `qa_burst_b_interact_12f.png` — Confirm smooth per-frame displacement across both the optical sweep and live Take Control drag.
3. `rear_180_audit.png` & `mobile_390_audit.png` — Confirm complete 3D rear elevation and zero mobile overflow at `390×844`.

---

## 5. Deep References (Load On Demand)

- CLI flags, generic `choreography.json` action schema, `window.__KINO_RENDER__` adapter contract, VBV encoding matrix, and audio cue sheet: [`references/cinema-protocol.md`](references/cinema-protocol.md)
- Reference choreography preset (`KŌEN Pavilion`): [`references/koen-pavilion.choreography.json`](references/koen-pavilion.choreography.json)
