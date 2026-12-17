---
name: dither-tide-shader
description: Build or install Dither Tide, a 60fps WebGL2 4x4 Bayer ordered-dither fluid shader in a 4-color thermal risograph palette via bundled offline source, Shadcn CLI, or motion3d-mcp. Use when adding a tactile generative shader background or hero; not for multi-section full sites.
license: MIT
metadata:
  author: Motion3D
  version: "2.0.0"
  pillar: scenes-shaders
  category: webgl-shader
  industry: studio-portfolio
  difficulty: beginner
  capabilities:
    - cursor-physics
  tier: free
  live_demo: "https://motion3d.dev/preview/dither-tide/?clean=1"
  page_url: "https://motion3d.dev/works/dither-tide/"
  shadcn_registry: "https://motion3d.dev/r/dither-tide.json"
---

# Dither Tide — 4-Color Ordered Bayer Dither Fluid WebGL2 Shader

> **Self-Contained Offline WebGL2 Shader Skill (`Scenes & Shaders` / `webgl-shader` · `60fps` · MIT)**
> Build or install **Dither Tide**, a permanently free full-viewport WebGL2 generative artwork: a two-stage domain-warped 4D Simplex fluid field quantized through a razor-sharp screen-locked **4×4 Bayer ordered dithering matrix** onto a strict **4-color thermal-risograph palette**, looping seamlessly every **10.0 seconds** at 60fps.
> *中文触发提示：四色有序抖动流体 WebGL2 着色器、像素点阵背景 / 复古热成像流体 Shader（免费 MIT，内置完整 8 文件源码开箱即跑）。*

- **Live 60fps Interactive Preview**: `https://motion3d.dev/preview/dither-tide/?clean=1`
- **Canonical Asset Details**: `https://motion3d.dev/works/dither-tide/`

---

## 1. Fastest Install & Offline Execution Paths (Recommended First)

Choose the option that fits the user's stack before hand-coding from scratch:

1. **React / Next.js Drop-In Component (Zero External Deps, Zero Iframe)**:
   A self-contained `'use client'` WebGL2 component ships directly inside [`references/react/DitherTideCanvas.tsx`](references/react/DitherTideCanvas.tsx) with both GLSL shaders inlined, `ResizeObserver`, `prefers-reduced-motion`, pointer ripples, and unmount cleanup:
   ```tsx
   import { DitherTideCanvas } from "./components/motion3d/DitherTideCanvas";

   export function Hero() {
     return (
       <DitherTideCanvas className="min-h-screen flex items-center justify-center">
         <h1 className="text-5xl font-bold text-[#F2EEE5]">Your Product</h1>
       </DitherTideCanvas>
     );
   }
   ```
2. **Instant Offline Vanilla Static Source (Zero Build / Zero MCP)**:
   A complete, runnable 8-file WebGL2 implementation (`index.html`, `styles/main.css`, `shaders/fullscreen.vert.glsl`, `shaders/dither-tide.frag.glsl`, and `js/*.js`) ships right inside [`references/demo/`](references/demo/). Copy `references/demo/` into the target project and serve over HTTP (ES modules & GLSL fetch require HTTP, not `file://`):
   ```bash
   npx serve references/demo
   ```
3. **Zero-MCP Shadcn CLI (Projects with `components.json`)**:
   Installs both the ready-to-import React component (`components/dither-tide.tsx` — `import { DitherTide } from "@/components/dither-tide"`) and the standalone static bundle (`public/motion3d/dither-tide/`):
   ```bash
   npx shadcn@latest add https://motion3d.dev/r/dither-tide.json
   ```
4. **Zero-Login `motion3d-mcp` Full Standalone Bundle**:
   Call `install_motion3d_asset(slug="dither-tide", type="work")` (anonymous, no API key required) to unpack the full standalone MIT source bundle plus `PROMPT-EN.txt` / `GUIDE-ZH.md`.
5. **Pure Custom Build**: Follow Sections 2–5 below to embed directly in any WebGL2/TypeScript or Vue project with zero external dependencies.

---

## 2. Visual Direction & Hard Aesthetic Rules

- **Tactile Printmaking × Infrared Thermography**: Liquid marbled turbulence swirls smoothly underneath a rigid, stationary pixel-dot halftone grid.
- **No Smooth Gradients**: Every color transition MUST occur strictly through crisp square 4×4 Bayer dot patterns—never soft alpha gradients, never per-channel RGB dithering (which introduces muddy green/cyan fringes), and never blurred antialiasing.
- **Optical Color Mixing**: Adjacent palette stops interlock optically so viewers perceive midnight navy (`Obsidian × Ultramarine`), electric halftone violet (`Ultramarine × Vermilion`), and warm apricot (`Vermilion × Bone`).

### Exact 4-Stop Quantized sRGB Palette (Ordered Low → High)

Hardcode these exact sRGB stops with no tone mapping or gamma washout:

| Stop | Name | Hex | GLSL `vec3` | Scalar Role |
|---|---|---|---|---|
| `0` | Obsidian Void | `#0C0C0D` | `vec3(0.047, 0.047, 0.051)` | `0.00` — deep vortex troughs (~10% area) |
| `1` | Electric Ultramarine | `#3D2AFE` | `vec3(0.239, 0.165, 0.996)` | `0.33` — dominant mid-low currents (~40% area) |
| `2` | Blaze Vermilion | `#FD5920` | `vec3(0.992, 0.349, 0.125)` | `0.67` — fiery mid-high ridges (~35% area) |
| `3` | Warm Bone | `#F2EEE5` | `vec3(0.949, 0.933, 0.898)` | `1.00` — incandescent core blooms (~15% area) |

---

## 3. GLSL Fragment Shader & Motion Specification

Render a single full-screen clip-space triangle in WebGL2 (`antialias: false`, `depth: false`, `alpha: false`):

1. **DPR-Normalized Cell Grid**:
   - Compute `uCellSize = max(2.0, floor((uResolution.x / 640.0) + 0.5))` (~640 logical dither cells across a 16:9 desktop viewport).
   - Quantize fragment coordinates: `vec2 cell = floor(gl_FragCoord.xy / uCellSize);`
   - Derive isotropic aspect-corrected UV: `vec2 p = ((cell + 0.5) * uCellSize - 0.5 * uResolution) / min(uResolution.x, uResolution.y) * 2.1;`
2. **Seamless 10.0-Second Periodic Fluid Field**:
   - Compute `float theta = 6.2831853 * fract(uTime / 10.0);`
   - Feed `vec2 tVec = vec2(cos(theta), sin(theta)) * 0.65;` into the `zw` axes of a 4-octave **4D Simplex Noise FBM** (`lacunarity = 2.05`, `gain = 0.5`). Never use ping-pong `sin(t)` reversal.
3. **Two-Stage Domain Warping**:
   - Stage 1: `vec2 q = vec2(fbm4(p, tVec), fbm4(p + vec2(5.2, 1.3), tVec));`
   - Stage 2: `vec2 r = vec2(fbm4(p + 2.8 * q + vec2(1.7, 9.2), tVec), fbm4(p + 2.8 * q + vec2(8.3, 2.8), tVec));`
   - Density: `float f = fbm4(p + 3.2 * r, tVec);`
   - Remap with `smoothstep(-0.55, 0.72, f)` into `v` in `[0.0, 1.0]`, adding subtle pointer spring displacement when cursor interaction is enabled.
4. **Indexed 1D Ramp + 4×4 Bayer Ordered Dithering**:
   - Matrix values `[0,8,2,10, 12,4,14,6, 3,11,1,9, 15,7,13,5]` indexed by `ivec2(mod(cell, 4.0))`.
   - Centered threshold: `float thresh = (bayerVal + 0.5) / 16.0;`
   - Quantize across stops: `float s = clamp(v, 0.0, 1.0) * 3.0; int i0 = int(floor(s)); int i1 = min(i0 + 1, 3);`
   - Output `vec3 col = (fract(s) > thresh) ? palette(i1) : palette(i0);`

---

## 4. Layout, Typography & Performance Contract

- **Canvas Mode**: Lock `<canvas>` to `100vw × 100dvh` (`position: fixed; inset: 0; overflow: hidden; background: #0C0C0D;`).
- **Hero Adaptation (Optional)**: If overlaid with hero copy, place high-contrast `#F2EEE5` / `#0C0C0D` solid pill badges or a clean scrim behind **Space Grotesk 700** headlines and **JetBrains Mono** metadata so text stays legible over high-frequency halftone dots.
- **60fps Hygiene**:
  - Clamp DPR to `Math.min(window.devicePixelRatio, 2)`.
  - Resize cleanly via `ResizeObserver`.
  - Pause `requestAnimationFrame` when `document.hidden === true`.
  - Slow time to `0.15×` (or hold a crisp static frame) when `prefers-reduced-motion: reduce` is active.
  - Handle `webglcontextlost` / `webglcontextrestored` cleanly and target `< 4ms` GPU frame time.

---

## 5. Visual Acceptance Checklist

- [ ] At 400% zoom, only the 4 exact solid hex stops appear in crisp square 4×4 Bayer dot patterns.
- [ ] Zero green, cyan, or blurred gradient pixels anywhere on canvas.
- [ ] Dither cell grid remains locked in screen space while marbled fluid bands glide smoothly beneath it.
- [ ] Seamless loop across `09.9s → 00.0s` with zero pop or direction reversal.
- [ ] Isotropic swirls on both ultrawide desktop and vertical mobile viewports.
