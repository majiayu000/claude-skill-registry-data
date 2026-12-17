---
name: image-to-3d-hero
description: Turn any static product image, illustration, or logo into a 60fps standalone offline WebGL2 2.5D parallax depth-map hero with mouse-tracking specular lighting, Sobel normal relief, and a 3D perspective tilt stage. Ships a zero-dependency runnable HTML template with procedural fallback artwork, drag-drop image/depth upload, and automatic synthetic depth fallback. Use when elevating static visuals into tactile 3D heroes; not for multi-mesh CAD scenes.
license: MIT
metadata:
  author: Motion3D
  version: "2.0.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: beginner
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - depth-map
    - parallax-hero
    - webgl2
    - 2.5d-shader
    - image-to-3d
    - specular-lighting
---

# Image to 3D Hero — Offline WebGL2 2.5D Parallax Depth Map & Specular Stage

> **Free MIT WebGL2 Hero Craft Skill (`Assets & Tools` / `agent-skills-other` · `60fps` · MIT)**
> Transform any flat product photo, editorial illustration, or brand emblem into a tactile **60fps 2.5D WebGL2 Parallax Hero** with depth-weighted UV displacement, Sobel-derived surface normals, mouse-tracking specular highlights, and subtle 3D perspective tilt — shipped as a single zero-dependency offline HTML template.
> *中文触发提示：把静态产品图 / 插画 / Logo 一步转成 60fps 单文件离线 WebGL2 2.5D 深度视差首屏（带鼠标追踪高光打光与 3D 倾斜透视舞台，零外部 CDN）。*

---

## 1. Fastest Execution Path (Zero Build, 100% Offline)

1. Copy [`references/depth-parallax-hero-template.html`](references/depth-parallax-hero-template.html) directly into your project (e.g., `./hero-25d.html`).
2. Open it in any modern browser over HTTP (`npx serve .` or directly from disk — zero external fetches, zero CDNs).
   - **Instant Procedural Demo:** With no image supplied, it synthesizes a crisp studio optical hardware hero + mathematically matched depth map on boot so you can immediately verify parallax, specular sheen, and 3D tilt.
   - **User Artwork Drop-In:** Drag-and-drop (or pick) any local PNG/JPG/WebP **Color Image** plus an optional grayscale **Depth Map**. If no depth map is supplied, the template auto-synthesizes a smooth radial-focus + Sobel-structure + luminance depth map locally in Canvas2D.
3. For static production embeds, inline your image + depth map as Base64 data URIs or relative `./assets/hero.webp` + `./assets/hero-depth.webp` paths in `HERO_CONFIG` at the top of the `<script>` block.

---

## 2. How the 2.5D WebGL2 Depth Shader Works

Instead of warping an entire image as a flat cardboard plane, the fragment shader combines three optical cues at 60fps:

1. **8-Step Parallax Occlusion Refinement (`uDepthStrength`):**
   - Marches along the cursor-offset ray `uMouse * uDepthStrength` across 8 height layers (`layerDepth` from `1.0` down to `0.0`), linearly interpolating the crossing point so foreground silhouettes glide cleanly over backgrounds without stair-step ghosting.
   - Centers parallax around the mid-plane (`depth - 0.5`) so foreground shifts *toward* the viewer while background recedes.
2. **Real-Time Sobel Normal Reconstruction (`uNormalScale`):**
   - Samples the 8 neighbors of the grayscale depth map (`dL, dR, dT, dB` and diagonals) to derive a smooth 3D tangent-space surface normal `vec3 N = normalize(vec3(dx * s, dy * s, 1.0))`.
   - Allows flat 2D artwork to catch realistic directional rim highlights and traveling cursor reflections.
3. **Cursor-Tracked Blinn-Phong Specular + Fresnel Edge Light:**
   - Places a virtual 3D studio key lamp at `vec3(uMouse.x * 0.9, uMouse.y * 0.9, 0.72)` and computes half-vector specular reflection (`pow(max(dot(N, H), 0.0), uShininess)`) modulated by foreground depth mask + subtle chromatic rim sheen.
4. **Synchronized CSS 3D Stage Tilt (`uTiltDeg`):**
   - Applies GPU-composited `transform: perspective(1200px) rotateX(...) rotateY(...)` on the outer frame with framerate-independent damping (`1 - Math.exp(-8 * dt)`), clamped to `<= 6°` so text and geometry remain dignified.

---

## 3. Depth Map Authoring Rules (Critical for Zero Halo Artifacts)

A great 2.5D hero depends 70% on a clean depth map:

| Rule | Spec | Why It Matters |
|---|---|---|
| **Depth Polarity** | `#FFFFFF` (`1.0`) = closest foreground; `#000000` (`0.0`) = farthest background | Matches shader occlusion direction (`depth - 0.5`) |
| **Edge Feathering** | Apply `4px–8px` Gaussian blur to the depth map (never to the color image!) | Eliminates jagged silhouette stretching ("rubber tearing") along hard subject edges |
| **Safe Parallax Range** | Keep `depthStrength` in `0.018 – 0.045` (`1.8% – 4.5%` of UV width) | Above `0.06` exposes stretched background pixels behind steep foreground drops |
| **Resolution Parity** | Depth map can be `0.5×` color resolution (e.g., `768×480` for `1536×960` color) | Saves 75% payload while `LINEAR` filtering naturally softens normal transitions |
| **Export Precision** | Color image: `cwebp -q 95 -m 6 -sharp_yuv`; Depth map: lossless PNG or `cwebp -lossless` | Prevents 8×8 compression block artifacts from showing up in Sobel normals |

### Generating a Custom Depth Map Offline (3 Options)
1. **Built-In Browser Heuristic (Zero Setup):** Drop any product shot into `depth-parallax-hero-template.html` without a depth file — it runs a foreground-weighted edge + luminance + radial depth synthesis locally in `< 25ms`.
2. **Layered Manual Depth Matte (Best for Logos / UI Mockups):** Export a grayscale copy of your layout where background = `#181818`, cards/plinth = `#707070`, primary product/emblem = `#EAEAEA`, foreground highlights = `#FFFFFF`, then apply a `6px` Gaussian blur.
3. **Local Monocular Depth Estimator (Best for Complex Photography):** Run any local open-weights monocular depth model (Python/ONNX) to produce an 8-bit/16-bit normalized grayscale depth PNG, apply a `5px` blur, and wire it into `HERO_CONFIG.depthSrc`.

---

## 4. Performance & Accessibility Contract

The bundled template strictly follows Motion3D's `threejs-60fps-craft` rules:
- `dpr = Math.min(window.devicePixelRatio || 1, 2)`
- Hard `cancelAnimationFrame` stop on `document.hidden === true` and `kino:pause` custom event, resetting `lastNow = performance.now()` on resume
- Passive pointer listeners (`{ passive: true }`)
- `prefers-reduced-motion: reduce` freezes tilt/parallax cleanly at neutral hero pose while preserving crisp lighting
- Graceful `webglcontextlost` / `webglcontextrestored` handling and zero external network dependencies.

---

## 5. Reference Files

- [`references/depth-parallax-hero-template.html`](references/depth-parallax-hero-template.html) — Complete standalone offline WebGL2 2.5D hero with procedural demo artwork, local drag-and-drop image/depth uploader, 4 lighting presets, and live tuning HUD.
- [`references/lighting-recipes.md`](references/lighting-recipes.md) — 4 curated lighting recipes (`Obsidian Rim`, `Porcelain Daylight`, `Amber Foundry`, `Cobalt Studio`) with exact GLSL uniform tables.
