---
name: threejs-dual-cinema
description: "One Codebase, Three Deliverables (v3.2): author ONE deterministic Three.js r187+ WebGPU/TSL or WebGL2 scene implementing window.__KINO_RENDER__.seek(t) (max_diff === 0) + --pass beauty|clay|depth|normal that delivers (1) an interactive 60fps 3D hero website via 'Take Control', (2) zero-cost 4K/1080p 60fps launch trailers via Playwright/FFmpeg or browser WebCodecs, AND (3) anti-bleed Clean Clay / Linear Depth / View Normal AI-video 3D camera control masters for Seedance, ComfyUI & Kling. Includes AI-Reference Look-Dev Loop, 18 WebGPU/TSL optics laws, and --flicker-audit gate."
license: MIT
metadata:
  author: Motion3D
  version: "3.2.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: intermediate
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - dual-cinema
    - deterministic-video
    - 4k-60fps
    - threejs
    - webgpu
    - interactive-hero
    - playwright-ffmpeg
---

# Three.js Dual Cinema (v3.2) — One Codebase, Three Deliverables (Interactive 3D Hero + 4K Cinema + AI-Video Control Master)

> **Free MIT Tri-Delivery Pipeline Skill (`Assets & Tools` / `agent-skills-other` · `4K 60fps + 60fps Web + AI-Video Clay/Depth/Normal` · `WebGPU/TSL + WebCodecs` · MIT)**
> Stop maintaining separate After Effects projects, hallucinating AI video camera gacha, and fragile WebGL2 `onBeforeCompile` hacks. From **1 reference image or product brief**, author **one deterministic Three.js r187+ WebGPU/TSL scene** implementing `window.__KINO_RENDER__.seek(t)` (`max_diff === 0`) + `--pass beauty|clay|depth|normal` that outputs ALL THREE: (1) a live **"Take Control"** interactive 60fps 3D website hero, (2) a **$0 4K/1080p 60fps final trailer** (CLI Playwright+FFmpeg or browser WebCodecs at `/tools/4k-cinema-recorder/`), AND (3) **anti-bleed Clean Clay / Linear Depth / View Normal AI-video 3D camera control masters** for **Seedance 2.5, ComfyUI & Kling** (also available zero-CLI at `/tools/3d-camera-previs/`).
> *中文触发提示：一码三端交付（v3.2）——同一份确定性 Three.js 代码同时交付「60fps 互动 3D 官网首屏 + 4K 成品预告片 + AI 视频重绘防透底 3D 运镜母带（`--pass beauty|clay|depth|normal`）」，内置 AI 参考图 5 维 Look-Dev 闭环、18 条光学排雷铁律与 `--flicker-audit` 动态闪烁热力图门禁。*

---

## 1. Why Dual Cinema Beats Generative Video & Separate AE Pipelines

| Failure Mode in Traditional Launch Workflows | Dual Cinema Solution (`One Codebase`) |
|---|---|
| AI video warps logos, UI text, and industrial silhouettes | Product geometry is real 3D math/GLB + crisp DOM/WebGL typography (`0%` hallucination) |
| Paid cloud renders & AE templates break when copy changes | Change `brand.json`, re-run `render-4k-mp4.mjs` in `< 90s` at **`$0`** |
| Launch trailer looks different from the real website | The website hero *is* the live 3D cinema engine — clicking **"Take Control"** hands the camera straight to the visitor |
| Real-time screen capture drops frames on 4K 60fps | Deterministic `seek(t)` renders frame `i / fps` synchronously with **`max_diff === 0`** pixel repeatability |

---

## 2. Core Architecture Contract (`seek(t)` + Take Control State Machine)

Every Dual Cinema scene exposes **two modes** driven by a single render function `renderAtTime(t, cameraOverride)`:

1. **Director Mode (Default & Headless Capture):**
   - Camera position, target, focal distance (`uFocusDist`), aperture (`uAperture`), volumetric light elevation, and typography tracks are pure functions of `t` (`0 <= t <= duration`).
   - Calling `window.__KINO_RENDER__.seek(t)` cancels autonomous playback, locks Director Mode, sets `t`, updates all DOM titles synchronously, draws 1 GPU frame, and flushes WebGL/WebGPU (`gl.finish()` or awaited GPU queue submit).
   - **Determinism Gate (`max_diff === 0`):** Zero `Date.now()`, `performance.now()`, `Math.random()`, or un-reset stateful spring integrators inside `seek(t)`. Seeking `t = 4.2` → `t = 9.8` → `t = 4.2` MUST output identical RGBA pixels.
2. **Interactive "Take Control" Mode (Web Hero Unlock):**
   - Hidden automatically when `window.__HEADLESS_CAPTURE__ === true` (so MP4 frames stay 100% cinema-clean).
   - When a visitor clicks **"Take Control"** (or drags directly on the canvas), the scene smoothly hands off camera yaw/pitch/zoom and focus distance from the current director keyframe into a framerate-independent damped orbit controller (`alpha = 1 - Math.exp(-8 * dt)`).
   - Clicking **"Return to Director Cut"** blends smoothly back into the beat-synced showcase loop.

---

## 3. Canonical 4-Beat Editorial Shot Grammar (`12.0s` @ `60fps`)

| Beat | Timecode | Camera & Optical Craft | Typography Layer (Zero Warping) |
|---|---|---|---|
| **Shot 1 — Macro Precision** | `0.00s – 2.80s` | Tight low-angle macro dolly across brushed anodized bevels; shallow DoF (`aperture = 0.032`) racking focus onto the specular rim | Subtle top-left monospace kicker + hairline counter (`01 / OPTICS`) |
| **Shot 2 — Volumetric Reveal** | `2.80s – 6.00s` | Beat-synced whip-cut to wide hero 3/4 orbit; volumetric overhead softbox light cone sweeps across silhouette (`85/15` cool-warm) | Bold editorial Display H1 reveal via GPU `translate3d + opacity` |
| **Shot 3 — Rack-Focus Spec Orbit** | `6.00s – 9.20s` | Smooth crane arc (`+42°` azimuth); focus racks smoothly from foreground orbital glass ring to inner glowing core | 3 tabular-nums engineering telemetry callouts sliding into safe margin |
| **Shot 4 — Hero Lockup & Handoff** | `9.20s – 12.00s` | Majestic slow pull-back centering the 3D monolith; balanced breathing room for brand mark and interactive CTA | Centered title lockup + URL plate (becomes live hero CTA outside capture) |

---

## 4. Fastest Execution Path (100% Offline Starter + 4K Renderer)

### Step A — Preview & Interact Immediately (Zero CDN, Zero Build)
Serve [`references/dual-cinema-starter.html`](references/dual-cinema-starter.html) over HTTP (e.g., `npm run dev` → `/dual-cinema/` or `npx serve skills/threejs-dual-cinema/references/`):
- Watch the 4-beat volumetric cinema timeline play automatically at 60fps.
- Click **"Take Control"** to orbit, zoom, and rack-focus the live 3D monolith with your pointer/wheel.
- Toggle **"Director Cut"** to jump cleanly back to beat-synced cinema playback.

### Step B — Verify Determinism (`max_diff === 0`) & Render 4K / 1080p 60fps MP4
Use [`references/render-4k-mp4.mjs`](references/render-4k-mp4.mjs) (supports Playwright OR zero-dependency Node 22+ Chrome CDP + FFmpeg):

```bash
# 0. Check local Playwright / Chrome + FFmpeg readiness
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs --check-env

# 1. Verify frame-exact seek(t) repeatability (must report max_diff === 0)
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --verify-determinism

# 2. Fast 3x2 visual QA contact sheet (~4 seconds)
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --qa-sheet out/dual-cinema-qa.png

# 2b. Temporal Flicker Regression Gate (24-48 stepped high-motion frames -> heatmap PNG + JSON verdict)
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --flicker-audit out/flicker-heatmap.png --flicker-frames 32

# 3. Export 1080p 60fps or native 4K (3840x2160) 60fps H.264 master MP4 ($0)
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --4k --fps 60 --out out/launch-4k-60fps.mp4

# 4. Tri-Delivery AI-Video Control Masters (NEW in v3.2 — Anti-Bleed Clean Clay / Linear Depth / View Normal)
# Verify determinism (max_diff === 0) across passes & export zero-drop 720p 24fps reference clips for Seedance / ComfyUI / Kling
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --pass clay --verify-determinism
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --width 1280 --height 720 --fps 24 --pass clay --out out/control-clay.mp4
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --width 1280 --height 720 --fps 24 --pass depth --out out/control-depth.mp4
node skills/threejs-dual-cinema/references/render-4k-mp4.mjs \
  skills/threejs-dual-cinema/references/dual-cinema-starter.html \
  --width 1280 --height 720 --fps 24 --pass normal --out out/control-normal.mp4
```

### Zero-CLI Browser Options — 4K Cinema Recorder & 3D Camera Pre-vis Generator
- **Final 4K Launch Trailer (`/tools/4k-cinema-recorder/`)**: Render deterministic `seek(t)` frames with **4×/8× sub-frame true motion blur** — defaults to **Universal CFR H.264 MP4** (pure-JS `+faststart` MP4 muxer compatible with QuickTime, iOS, WeChat, Xiaohongshu & Premiere) with **WebM (VP9)** via vendored MIT `webm-muxer` as an optional fallback, plus File System Access API disk streaming *(keep the browser tab in the foreground to prevent 20× background timer throttling)*.
- **AI-Video 3D Camera Control Source (`/tools/3d-camera-previs/`)**: Drop any local `.glb` or pick 4 anti-bleed graybox scenes, choose from **18 collision-free cinema camera moves**, toggle **Clean Clay / Linear Depth / View Normal / Spatial Grid**, and export zero-drop `24fps` MP4/WebM, 6-camera batch ZIP packs, or runnable **ComfyUI Three.js r180+** camera scripts.

---

## 5A. AI-Reference Look-Dev Loop & 18 Cinematic Optics TSL Laws (New in v3.1)

Never port fragile WebGL2 `material.onBeforeCompile` global shader patches or external CDN imports. Follow Motion3D's pure WebGPU/TSL cinematic look-dev loop:
1. **Optional AI-Reference Look-Dev Loop ([`references/ai-reference-lookdev-loop.md`](references/ai-reference-lookdev-loop.md)):** Export 4–5 key stills → repaint via image-to-image model locking exact camera & horizon as ARRI Alexa 65 / Kodak Vision3 500T film frames → diff across **5 dimensions** (Lighting/Transmittance, Cool-Shadow/Warm-Highlight Split-Tone, Contact Grounding, Weathering/Micro-Detail, Foreground Anamorphic Bokeh) → write fixes into `three/tsl` nodes.
2. **18 Cinematic Optics TSL Laws ([`references/cinematic-optics-tsl-laws.md`](references/cinematic-optics-tsl-laws.md)):** Pre-MSAA highlight clamp (`<= 14.0`), cool-shadow / warm-highlight split tone, depth-aware tile motion blur (`MotionBlurNode`), cut-frame dynamic resolution step-down, highlight-safe `XeGTAO` (`builtinAOContext`), 8-pass `BloomNode`, temporal streak smoothing (`0.14s`), and `--flicker-audit` temporal regression verification.

### Step C — Rebrand Without Touching Shader Math
Pass `--config brand.json` to override copy, telemetry specs, and palette tokens cleanly:
```json
{
  "brand": "AETHER OPTICS",
  "kicker": "SERIES IV · MONOLITH ENGINE",
  "headline": "Sculpted in Real-Time Light.",
  "subline": "One deterministic 3D codebase — 4K 60fps launch cinema and live interactive hero.",
  "url": "motion3d.dev",
  "accentHex": "#d8f86b",
  "specs": [
    { "label": "FRAME RATE", "value": "60.0 FPS" },
    { "label": "DETERMINISM", "value": "MAX_DIFF 0" },
    { "label": "PIPELINE", "value": "WEBGPU / GL2" }
  ]
}
```

---

## 5. Wiring Into a Three.js `WebGPURenderer` / Vite Project

When using `three` (`r187+`) in a local Vite / Next.js repo instead of the standalone zero-dep WebGL2 starter, wrap your `WebGPURenderer` with the exact same `window.__KINO_RENDER__` adapter:

```js
import { WebGPURenderer, ACESFilmicToneMapping } from "three/webgpu";

export async function bindDualCinema({ canvas, scene, camera, applyDirectorShot, duration = 12.0, fps = 60 }) {
  const renderer = new WebGPURenderer({ canvas, antialias: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.toneMapping = ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.08;
  await renderer.init();

  let interactive = false;

  async function seek(t) {
    interactive = false;
    applyDirectorShot(Math.max(0, Math.min(duration, t)), camera, scene);
    renderer.render(scene, camera);
    // Ensure GPU command buffer completes before headless screenshot capture
    if (renderer.backend?.device?.queue?.onSubmittedWorkDone) {
      await renderer.backend.device.queue.onSubmittedWorkDone();
    }
  }

  window.__KINO_RENDER__ = { width: 1920, height: 1080, fps, duration, seek };
  return {
    renderer,
    setInteractive(next) { interactive = Boolean(next); },
    isInteractive() { return interactive; },
  };
}
```

### 5B. Optional Pure-MIT `animejs@5` (`animejs/adapters/three`) External Deterministic Clock

For multi-object 3D choreography, thousands of staggered `InstancedMesh` elements, or WebGPU TSL `UniformNode` springs, you may **optionally** inject the pure MIT `animejs@^5.0.1` core engine (`animejs/adapters/three`) without coupling every template to it.

> **License Compliance Guardrail:** Use **ONLY** pure MIT `animejs` (`^5.0.1`) and `animejs/adapters/three`. **NEVER** install, bundle, or reference `@animatorkit/editor` (commercial non-MIT license).

```js
import { createTimeline, stagger, engine } from "animejs";
import { getInstances, commitChanges } from "animejs/adapters/three";

export function createDeterministicAnimeRig({ heroMesh, instancedMesh, uGlowNode, durationSec = 12.0 }) {
  // Hand clock ownership strictly to window.__KINO_RENDER__.seek(t) for max_diff === 0
  engine.useDefaultMainLoop = false;

  const tl = createTimeline({ autoplay: false, defaults: { ease: "outExpo" } })
    .add(heroMesh, { y: [-0.35, 0.2], rotateY: [0, 90], duration: durationSec * 1000 }, 0)
    .add(getInstances(instancedMesh), { y: [0, 1.4], scale: [0.4, 1.15], delay: stagger(24), duration: 3600 }, 200)
    .add(uGlowNode, { value: [0, 1], duration: 2400 }, 1800);

  return {
    applyAt(tSec) {
      const ms = Math.max(0, Math.min(durationSec * 1000, tSec * 1000));
      tl.seek(ms);
      engine.update(ms);
      commitChanges(instancedMesh); // zero-allocation dirty-flag matrix flush
    },
    dispose() {
      tl.revert();
    },
  };
}
```

---

## 6. Reference Files

- [`references/dual-cinema-starter.html`](references/dual-cinema-starter.html) — Complete 100% offline Tri-Delivery starter with deterministic `window.__KINO_RENDER__.seek(t)` (`max_diff === 0`), live `--pass beauty|clay|depth|normal` support (anti-bleed matte clay, linear view-space depth, ControlNet view normal), crisp HTML editorial typography, and live **"Take Control"** interactive orbit unlock.
- [`references/threejs-pass-override.mjs`](references/threejs-pass-override.mjs) — Reusable MIT Three.js `r180+ / r187` `scene.overrideMaterial` pass controller (`createPassController`) for adding `--pass beauty|clay|depth|normal` to any Three.js WebGPU/WebGL2 project.
- [`references/render-4k-mp4.mjs`](references/render-4k-mp4.mjs) — Standalone Playwright / Node 22+ Chrome CDP + FFmpeg renderer supporting `--4k`, `--1080p`, `--fps 60`, `--pass beauty|clay|depth|normal`, `--qa-sheet`, `--verify-determinism`, `--flicker-audit` (24–48 frame temporal flicker heatmap + JSON verdict), and `--config brand.json`.
- [`references/ai-reference-lookdev-loop.md`](references/ai-reference-lookdev-loop.md) — 4-step AI-Reference Look-Dev Loop & 5-Dimension Visual Diff checklist (WebGPU/TSL native).
- [`references/cinematic-optics-tsl-laws.md`](references/cinematic-optics-tsl-laws.md) — 18 WebGPU/TSL cinematic optics & anti-flicker engineering laws (MIT attribution to Michael Heina & Marco Fugaro).
- [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) — Full MIT notices.

---

## 7. Pre-Ship Verification Checklist

- [ ] `--verify-determinism` confirms `max_diff === 0` across non-sequential `seek(t)` calls.
- [ ] `--flicker-audit` across `24–48` stepped high-motion frames reports `verdict: "PASS"` (`single_frame_flash_detected === false`) and produces a clean flicker heatmap PNG.
- [ ] `window.__HEADLESS_CAPTURE__ === true` hides all interactive UI buttons ("Take Control", timeline scrubber) so rendered MP4 frames are clean.
- [ ] Clicking **"Take Control"** smoothly hands over orbit + zoom + rack-focus with `DPR <= 2`, passive pointer listeners, and `1 - Math.exp(-lambda * dt)` damping.
- [ ] `document.hidden` and `kino:pause` hard-cancel `requestAnimationFrame` (`0` callbacks/sec).
- [ ] Zero external CDN URLs (`unpkg`, `jsdelivr`, `cdnjs`, `esm.sh`) and zero legacy `onBeforeCompile` string patches anywhere in the starter or renderer.
