---
name: threejs-60fps-craft
description: "Enforce 60fps Three.js, WebGL2 & WebGPU/TSL craft rules (v3.1): GPUTierDetector 4-tier scaling, DPR <= 2, hard rAF pause, zero hot-loop GC, <= 220KB gz budget, compileAsync veil, WebGL2 fallback & offline bundling."
license: MIT
metadata:
  author: Motion3D
  version: "3.1.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: intermediate
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - threejs
    - webgl2
    - webgpu
    - tsl
    - 60fps
    - performance
    - lighting
    - spring-physics
---

# Three.js 60fps Craft (v3.1) — WebGL2 & WebGPU/TSL Dual-Stack + GPUTierDetector Contract

> **Free MIT 3D Engineering Skill (`Assets & Tools` / `agent-skills-other` · `WebGL2 + WebGPU/TSL` · `GPUTierDetector` · `60fps` · MIT)**
> Encodes Motion3D's battle-tested production WebGL2 + WebGPU/TSL (`Three.js r187+`) engineering rules directly into your AI coding workflow: zero-dependency **`GPUTierDetector` 4-tier hardware auto-scaling** (`desktop / mobile / weak / fallback` via adapter signals + `device.queue.onSubmittedWorkDone()` real wall-clock timing — NEVER `stats-gl` timestamp summation), deterministic 60fps frame budgets, zero-allocation hot loops, hard `cancelAnimationFrame` / `setAnimationLoop(null)` background suspension, `ACESFilmicToneMapping` + 85/15 lighting, `compileAsync()` + Poster-First zero-flash boot, measured WebGPU payload discipline (`<= 220KB gz`), automatic WebGPU → WebGL2 fallback rules, and 100% offline vendored bundling.
> *中文触发提示：Three.js / WebGL2 / WebGPU + TSL 双栈 60fps 性能铁律 v3.1（零依赖 `GPUTierDetector` 四档硬件分级 + `onSubmittedWorkDone()` 真实队列墙钟测速、DPR<=2、后台停泵、热循环零 GC、`<= 220KB gz` 体积红线、`await renderer.init()` + `compileAsync()` 首帧防白闪、Compute 着色器 WebGL2 降级与零外链本地打包）。*

---

## 1. Non-Negotiable Core Laws (Never Compromise Visual Fidelity)

1. **Behavior & Fidelity First:** Optimize *implementation*, never delete features, halve particle visual density without authorization, or replace 3D shaders with static placeholders.
2. **Quantified Production Budgets:**
   - **Mobile LCP:** `<= 2.5s` (simulated 4G)
   - **Real Interaction INP:** `<= 200ms` (pointer/click/scroll end-to-end)
   - **Initial JS (gzip):** `<= 200KB` (WebGL2) / `<= 220KB` (WebGPU + TSL tree-shaken or Poster-First dynamic import; pure Canvas2D/CSS pages must NEVER import `three`)
   - **GPU Frame Time:** `<= 8ms` desktop / `<= 12ms` mobile (`60fps = 16.67ms` hard ceiling)
   - **Regression Gate:** `0` console errors, `0` failed network requests, `0` blank canvases across desktop `1440×900` and mobile `390×844`.

---

## 2. The 7 Mandatory Runtime Engineering Rules (WebGL2 Foundation)

Every Three.js or WebGL2 file written or audited under this skill MUST implement all 7 rules:

### Rule 1 — Clamp DPR to `<= 2`
Retina `3x` mobile screens push `2.25×` more fragments than `2x` with zero perceptible sharpness gain:
```js
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
```

### Rule 2 — Hard `cancelAnimationFrame` Stop on Background / Pause
Never leave an idle `if (playing) render(); requestAnimationFrame(loop);` spinning in hidden tabs or offscreen preview iframes. Always cancel the handle and reset `lastNow = performance.now()` on resume so `dt` never spikes:
```js
let rafId = 0;
let paused = false;
let lastNow = performance.now();

function startLoop() {
  if (rafId || paused || document.hidden) return;
  lastNow = performance.now();
  rafId = requestAnimationFrame(tick);
}

function stopLoop() {
  if (!rafId) return;
  cancelAnimationFrame(rafId);
  rafId = 0;
}

document.addEventListener("visibilitychange", () => {
  if (document.hidden) stopLoop();
  else startLoop();
});

window.addEventListener("kino:pause", (ev) => {
  paused = Boolean(ev?.detail?.paused ?? true);
  if (paused) stopLoop();
  else startLoop();
});
```

### Rule 3 — Zero Per-Frame GC Allocations & Bounded Pools
Pre-allocate all scratch math objects (`THREE.Vector3`, `THREE.Matrix4`, `THREE.Quaternion`, `THREE.Color`, `THREE.Euler`, `Float32Array`) **outside** `tick()`. Cap every dynamic array (particles, ripples, trails) with a fixed ring-buffer size:
```js
// Module/init scope — allocated ONCE
const _vA = new THREE.Vector3();
const _vB = new THREE.Vector3();
const _mat = new THREE.Matrix4();
const _quat = new THREE.Quaternion();
const _scale = new THREE.Vector3(1, 1, 1);

function updateInstanced(mesh, count, t) {
  for (let i = 0; i < count; i++) {
    _vA.set(offsets[i * 3], Math.sin(t + i * 0.2) * 0.25, offsets[i * 3 + 2]);
    _quat.setFromAxisAngle(_vB.set(0, 1, 0), t * 0.4 + i);
    _mat.compose(_vA, _quat, _scale);
    mesh.setMatrixAt(i, _mat);
  }
  mesh.instanceMatrix.needsUpdate = true;
}
```

### Rule 4 — Zero Layout Thrashing & GPU-Only DOM Overlays
- Cache `getBoundingClientRect()` / `innerWidth` / `innerHeight` inside `ResizeObserver` or `resize` — NEVER read layout geometry inside `requestAnimationFrame`.
- Animate HUD overlays strictly with `transform: translate3d(...) / scaleX(...)` and `opacity`; never mutate `style.left`, `style.top`, `style.width`, or `style.height` inside `rAF`.
- Dirty-check `textContent` / `setAttribute` / `style.filter` before writing; remove `filter: none` when blur `< 0.2px`.
- Mark every non-canceling `scroll`, `wheel`, `touchstart`, `touchmove`, and `pointermove` listener `{ passive: true }`.
- Pre-construct `new AudioContext()` in suspended state during setup and only call async `ctx.resume()` on first user gesture (avoids ~300ms hardware-thread INP freeze).

### Rule 5 — `ACESFilmicToneMapping` + 85/15 Cool-Warm Lighting Balance
Avoid washed-out raw sRGB lights or flat neon glare. Configure physically coherent filmic tone mapping and the **85% cool/neutral key+fill vs 15% warm rim/accent** color temperature contrast (full recipes in [`references/motion-curves-and-lighting.md`](references/motion-curves-and-lighting.md)):
```js
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.08;
```

### Rule 6 — Framerate-Independent Damping & Tactile Spring Physics
Never write `x += (target - x) * 0.08` without accounting for `dt` (a 120Hz high-refresh display runs 2× faster than 60Hz!). Use exponential decay or semi-implicit Euler springs:
```js
// Exact framerate-independent smoothing (lambda ~ 6..12)
const alpha = 1 - Math.exp(-lambda * dt);
current += (target - current) * alpha;
```

### Rule 7 — Offline Local Bundling & Full Unmount Disposal
- **Zero External CDNs:** NEVER import from `unpkg.com`, `cdn.jsdelivr.net`, or `cdnjs.cloudflare.com`. Bundle Three.js/GSAP locally (e.g., `node_modules` or vendored local ESM) and generate textures/environments procedurally via offscreen Canvas or `PMREMGenerator` so scenes boot offline with `0` network errors.
- **Mobile Scroll Hygiene:** Only initialize smooth-scroll wrappers (`Lenis`) on `(pointer: fine) and (hover: hover)` desktop viewports; never use `backdrop-filter` on rapidly scrolling mobile cards.
- **Paired Cleanup:** On unmount/navigation, cancel `rAF`, disconnect `ResizeObserver`, remove every window/document listener, dispose every `BufferGeometry`, `Material`, `Texture`, `RenderTarget`, and call `renderer.dispose()`.

---

## 3. WebGPU + TSL Dual-Stack Production Contract (Upgraded in v3.1)

Modern Three.js (`r187+`) unifies `WebGPURenderer` and Three Shading Language (`three/tsl`), but carelessly shipping full WebGPU builds destroys mobile LCP. Every WebGPU / TSL scene MUST obey these 3 dual-stack rules:

### 3.1 Measured Payload Discipline (Hard Initial JS Budget `<= 220 KB gz`)

Measured production gzip transfer sizes for Three.js `r187+` standalone bundles:

| Entrypoint / Bundle | Measured Gzip Size | Allowed on Mobile Hero? | Mandate |
|---|---:|---|---|
| `three.module.js` (WebGL2 core) | **`126.4 KB gz`** | Yes | Baseline for pure WebGL2 / shader heroes |
| `three.webgpu.js` (WebGPU + WebGL2 fallback core) | **`258.5 KB gz`** | **Only via tree-shaking or Poster-First dynamic `import()`** | Exceeds `220 KB gz` if shipped eagerly un-treeshaken |
| `three.webgpu.js` + `three.tsl.js` (un-treeshaken WebGPU + full TSL nodes) | **`464.8 KB gz`** | **NEVER eagerly on mobile landing pages** | Causes `+1.2s–2.1s` LCP regression on throttled 4G |

**Mandatory Engineering Remedies:**
1. **Vite / Rollup / Next.js Named Tree-Shaking:** Never use `import * as THREE from "three/webgpu"` or load un-treeshaken `three.webgpu.js` + `three.tsl.js` eagerly in `<head>`. Import strictly named symbols from `"three/webgpu"` and `"three/tsl"` so Rollup strips unused node classes and keeps the initial chunk **`<= 220 KB gz`**.
2. **Poster-First Dynamic `import("three/webgpu")`:** Paint an instant WebP hero poster (`fetchpriority="high"`, `< 60 KB`) first so Mobile LCP locks at `< 1.1s`, then hydrate the WebGPU canvas asynchronously after `requestIdleCallback` / `IntersectionObserver` / first interaction:
   ```js
   // Keeps initial landing JS <= 220 KB gz and Mobile LCP <= 1.5s
   async function mountHeroStage(container, posterEl) {
     const [{ WebGPURenderer, Scene, PerspectiveCamera, ACESFilmicToneMapping }, tsl] =
       await Promise.all([import("three/webgpu"), import("three/tsl")]);
     const renderer = new WebGPURenderer({ antialias: true, alpha: true, powerPreference: "high-performance" });
     renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
     renderer.toneMapping = ACESFilmicToneMapping;
     renderer.toneMappingExposure = 1.08;
     await renderer.init();
     container.appendChild(renderer.domElement);
     posterEl?.classList.add("is-hydrated");
     return { renderer, tsl };
   }
   ```

### 3.2 Async `await renderer.init()` Lifecycle & Hard Suspension

Unlike `WebGLRenderer`, `WebGPURenderer` requests a `GPUAdapter` and `GPUDevice` **asynchronously**. Calling `renderer.render()` or `renderer.setAnimationLoop()` before `await renderer.init()` resolves throws or produces black frames, and React StrictMode double-mounts will leak GPU devices if unmount occurs mid-init.

```js
let disposed = false;
let initialized = false;
let paused = false;
let rafId = 0;
let lastNow = performance.now();

const renderer = new WebGPURenderer({ antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
renderer.setSize(width, height, false);

function stopPump() {
  renderer.setAnimationLoop(null);
  if (rafId) {
    cancelAnimationFrame(rafId);
    rafId = 0;
  }
}

function startPump() {
  if (!initialized || disposed || paused || document.hidden) return;
  lastNow = performance.now();
  renderer.setAnimationLoop((now) => {
    if (disposed || paused || document.hidden) {
      stopPump();
      return;
    }
    const dt = Math.min(0.05, Math.max(0, (now - lastNow) * 0.001));
    lastNow = now;
    stepScene(dt);
    renderer.render(scene, camera);
  });
}

(async () => {
  await renderer.init();
  if (disposed) {
    renderer.dispose(); // Unmounted before GPUDevice resolved — prevent leak!
    return;
  }
  initialized = true;
  startPump();
})();

const onVis = () => (document.hidden ? stopPump() : startPump());
const onKinoPause = (ev) => {
  paused = Boolean(ev?.detail?.paused ?? true);
  if (paused) stopPump();
  else startPump();
};

document.addEventListener("visibilitychange", onVis);
window.addEventListener("kino:pause", onKinoPause);

export function cleanup() {
  disposed = true;
  stopPump();
  document.removeEventListener("visibilitychange", onVis);
  window.removeEventListener("kino:pause", onKinoPause);
  if (initialized) renderer.dispose();
}
```

### 3.3 Automatic WebGPU → WebGL2 Fallback Rules (Surface vs Compute)

`WebGPURenderer` transparently falls back to its built-in WebGL2 backend on browsers/devices lacking `navigator.gpu` — **for surface shaders only**:

| Capability | WebGPU Backend (`WGSL`) | WebGL2 Fallback Backend (`GLSL`) | Production Requirement |
|---|---|---|---|
| **Surface TSL Nodes** (`colorNode`, `positionNode`, `roughnessNode`, `normalNode`, `emissiveNode`, `MeshPhysicalNodeMaterial`) | Native WGSL | **Auto-compiled to GLSL** | Safe to author once in `three/tsl`; verify zero WebGL2 uniform/sampler overflows |
| **PostProcessing** (`pass`, `mrt`, `bloom`, `ao`) | Native WGSL render targets | Auto-compiled with half-float/float RT | Guard HDR float RT capability on older mobile GPUs |
| **Compute Shaders** (`renderer.compute(...)`, `storage()`, WGSL `compute()`) | Native GPU Compute (`@compute`) | **NOT supported in WebGL2** | **MANDATORY:** Branch on `renderer.backend?.isWebGPUBackend` and supply a clean WebGL2/CPU-XPBD or `InstancedMesh` fallback |

```js
const isWebGPU = Boolean(renderer.backend && renderer.backend.isWebGPUBackend);

if (isWebGPU) {
  // High-throughput GPU compute pass (e.g., 64k curl particles or NeDO cloth step)
  renderer.compute(computeUpdateNode);
} else {
  // Deterministic zero-GC CPU/XPBD or InstancedMesh fallback for WebGL2 browsers
  stepFallbackInstancedBuffer(dt);
}
```

### 3.4 Mandatory `GPUTierDetector` Hardware Tiering & `compileAsync()` Veil (New in v3.1)

Never ship fixed ultra-heavy WebGPU passes (`RectAreaLightShadow`, `XeGTAO`, `Newton SSR`, `NoodleSimulation`) blindly to mobile phones or software GPUs, and **NEVER benchmark WebGPU using `stats-gl` pass timestamp sums** (on Vulkan/Dawn, a pass begin-timestamp absorbs queue waits from prior work and reports wildly inflated 50–70ms readings even at 60 FPS).

Use the bundled zero-Three.js-dependency [`references/gpu-tier-detector.js`](references/gpu-tier-detector.js) (MIT, `Copyright (c) 2026 Marco Fugaro`), which classifies GPU architecture signals (`vendor`, `architecture`, `deviceMemory`, `hardwareConcurrency`, `isFallbackAdapter`) and optionally benchmarks real queue wall-clock completion via `device.queue.onSubmittedWorkDone()`:

| Hardware Class (`deviceClass`) | Backend Route | Studio Feature Preset |
|---|---|---|
| **`desktop`** | Native `WebGPURenderer` (WGSL) | Full studio stack: `RectAreaLightShadow` + `XeGTAO` (`builtinAOContext`) + 8-Pass `BloomNode` + `Newton SSR` |
| **`mobile`** | Native `WebGPURenderer` (WGSL) | `TAAU 0.5×` temporal upscaling (1/4 fragment shading) + lightweight 8-Pass `BloomNode`; skip heavy Compute ray-march |
| **`weak`** | `WebGPURenderer({ forceWebGL: true })` or WebGL2 | Zero-Compute WebGL2 fallback, DPR clamped `<= 1.5`, procedural PMREM + PCF shadows |
| **`fallback`** (no `navigator.gpu` / software adapter) | `WebGPURenderer({ forceWebGL: true })` / `WebGLRenderer` | 100% graceful WebGL2 path, `0` console warnings/errors, `0` blank frames |

```js
import { GPUTierDetector } from "./references/gpu-tier-detector.js";

export async function bootStudioWithTier(canvas, posterEl, buildStudio) {
  const detector = new GPUTierDetector(["fallback", "weak", "mobile", "desktop"], {
    caps: { fallback: "fallback", weak: "weak", mobile: "mobile", desktop: "desktop" },
  });
  // Phase 1: static adapter/architecture probe (a few ms, zero Three.js needed)
  const detected = await detector.detect();
  const forceWebGL = detected.deviceClass === "fallback" || detected.deviceClass === "weak";

  const { WebGPURenderer, ACESFilmicToneMapping } = await import("three/webgpu");
  const renderer = new WebGPURenderer({
    canvas,
    antialias: detected.deviceClass === "desktop",
    powerPreference: "high-performance",
    ...(forceWebGL ? { forceWebGL: true } : {}),
  });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, detected.mobile ? 1.5 : 2));
  renderer.toneMapping = ACESFilmicToneMapping;
  await renderer.init();

  // Phase 2: optional real queue wall-clock benchmark on WebGPU hardware (never timestamp-query sums!)
  let finalTier = detected.deviceClass;
  if (renderer.backend?.isWebGPUBackend && renderer.backend?.device) {
    const timed = await detector.benchmark(renderer);
    finalTier = detector.tiers[Math.min(detected.level, timed.level)];
  }

  const studio = buildStudio(renderer, finalTier);
  // Phase 3: digest first-run WGSL / Compute pipeline compilation behind Poster-First veil
  if (typeof renderer.compileAsync === "function") {
    await renderer.compileAsync(studio.scene, studio.camera);
  }
  posterEl?.classList.add("is-hydrated"); // Fade out poster only AFTER pipelines compiled!
  return { renderer, studio, tier: finalTier, isWebGPU: Boolean(renderer.backend?.isWebGPUBackend) };
}
```

---

## 4. Reference Files

- [`references/gpu-tier-detector.js`](references/gpu-tier-detector.js) — Zero-dependency MIT WebGPU hardware tier classifier & `onSubmittedWorkDone()` real wall-clock queue benchmarker (`Copyright (c) 2026 Marco Fugaro`).
- [`references/perf-checklist.md`](references/perf-checklist.md) — 40-point production performance, WebGPU/TSL payload, `GPUTierDetector` & memory audit matrix + high-precision WebP encoding (`cwebp -q 95 -alpha_q 100 -m 6 -sharp_yuv`) + clean unmount disposal helper.
- [`references/motion-curves-and-lighting.md`](references/motion-curves-and-lighting.md) — Complete `ACESFilmicToneMapping` + 85/15 cool-warm 3-point rig code, offline procedural `PMREMGenerator` studio room, critically/under-damped spring integrator, and camera orbit inertia math.
- [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) — MIT attribution notice for vendored open-source modules.

---

## 5. Pre-Ship Verification Checklist

- [ ] `GPUTierDetector` classifies `desktop / mobile / weak / fallback` cleanly and NEVER sums `stats-gl` pass timestamps.
- [ ] `renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))` verified.
- [ ] Switching tabs or firing `window.dispatchEvent(new CustomEvent('kino:pause', { detail: { paused: true } }))` drops active `rAF` / `setAnimationLoop` callbacks to `0/sec`.
- [ ] Chrome Performance trace shows zero sawtooth GC spikes in `tick()`.
- [ ] If using `WebGPURenderer`: `await renderer.init()` + `await renderer.compileAsync(scene, camera)` run behind a Poster-First veil with unmount-race guard, initial JS stays `<= 220 KB gz` (never eager un-treeshaken `three.webgpu.js` + `three.tsl.js` `464.8 KB gz`), and every Compute/Storage shader has a tested `isWebGPUBackend === false` WebGL2 fallback.
- [ ] Zero external CDN URLs (`grep -E "unpkg|jsdelivr|cdnjs|esm\.sh"` returns 0 matches).
- [ ] All geometries, materials, textures, listeners, and `ResizeObserver` instances are cleanly disposed on unmount.
- [ ] `prefers-reduced-motion: reduce` respected without breaking layout or interactive controls.
