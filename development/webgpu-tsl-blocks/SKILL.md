---
name: webgpu-tsl-blocks
description: "Production Three.js r187+ WebGPURenderer + TSL (three/tsl) studio shader & physics node craft guide (v3.1) covering 14 free MIT @motion3d/tsl-* Shadcn blocks across two strict architectural zones: 0-Compute Fragment-Safe (Liquid Glass, XeGTAO via builtinAOContext + SVGF, 8-Pass BloomNode, Newton SSR, TAAU 0.5x Upscaler, Holographic Foil, Noise Dissolve, Volumetric Godrays, Ripple Refraction) and Compute/Storage WebGPU-Exclusive with automatic WebGL2 fallbacks (RectAreaLightShadow Softbox, Tile Depth-Aware Motion Blur, Curl Fluid Compute, Strand/Cable NoodleSimulation, Mesh-Surface Reaction-Diffusion). Includes GPUTierDetector 4-tier boot, compileAsync() Poster-First veil, <=220KB gz payload discipline, and MIT attribution."
license: MIT
metadata:
  author: Motion3D
  version: "3.1.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: intermediate
  tier: free
  page_url: "https://motion3d.dev/tech/webgpu-tsl/"
  tags:
    - webgpu
    - tsl
    - threejs-r187
    - shader-nodes
    - xegtao
    - softbox-shadow
    - newton-ssr
    - taau
    - motion-blur
    - strand-physics
    - reaction-diffusion
    - bloom
    - compute-shader
---

# WebGPU + TSL Studio Blocks (v3.1) — 14 Free MIT Three.js r187+ Rendering & Physics Modules

> **Free MIT WebGPU / TSL Craft Skill (`Assets & Tools` / `agent-skills-other` · `Three.js r187+` · `14 MIT Shadcn Blocks` · `WGSL + Auto-WebGL2` · MIT)**
> Author composable Three Shading Language (`three/tsl`) studio lighting, post-processing, and GPU physics modules that eliminate plastic WebGL artifacts and fragile `material.onBeforeCompile` string patches. Powered by Motion3D's upgraded v3.1 studio kernel (incorporating MIT modules from `marcofugaro/three-advanced-techniques`): **XeGTAO (`builtinAOContext`, never muddies direct highlights)**, **8-Pass Bloom**, **RectAreaLightShadow softboxes**, **2026 Newton-method SSR**, **0.5× TAAU upscaling**, **depth-aware tile Motion Blur**, **anti-interpenetration Strand Physics**, and **3D mesh-surface Reaction-Diffusion**.
> *中文触发提示：Three.js r187+ `WebGPURenderer` 与 TSL (`three/tsl`) 影棚级渲染与物理节点指南（v3.1，14 套免费 MIT `@motion3d/tsl-*` Shadcn 组件），严格区分「0-Compute 片元安全区」与「Compute/Storage 专属区」，内置 `GPUTierDetector` 四档分级、`XeGTAO` 不伤直射高光、`RectAreaLightShadow` 苹果风柔光箱真软阴影、牛顿法 SSR、0.5× TAAU 超分、无重影动态模糊、防穿模线缆物理与 3D 表面反应扩散。*

---

## 1. Strict Architectural Boundary: Fragment-Safe vs Compute/Storage Zones

Every `@motion3d/tsl-*` block declares its execution zone explicitly. Pair this skill with `threejs-60fps-craft` v3.1:

| Execution Zone | Modules (14 Free MIT Blocks) | WebGPU (`WGSL`) | WebGL2 Fallback (`GLSL`) | Mandatory Production Rules |
|---|---|---|---|---|
| **Zone A — 0-Compute Fragment-Safe** | `tsl-liquid-glass-card`, `tsl-fast-gtao-stage` (**XeGTAO**), `tsl-chromatic-bloom-hero` (**8-Pass Bloom**), `tsl-newton-ssr`, `tsl-taau-upscaler`, `tsl-holographic-foil`, `tsl-noise-dissolve`, `tsl-volumetric-godrays`, `tsl-ripple-refraction` | Native WGSL render/post nodes | Auto-compiles via `WebGPURenderer({ forceWebGL: true })` (0 warnings) | `GPUTierDetector` tier selection, `await renderer.init()`, `await renderer.compileAsync()`, Poster-First veil, initial JS `<= 220KB gz` |
| **Zone B — Compute / Storage Exclusive** | `tsl-softbox-shadow` (`RectAreaLightShadow`), `tsl-motion-blur` (Tile Compute), `tsl-curl-fluid-compute`, `tsl-strand-physics` (`NoodleSimulation`), `tsl-reaction-diffusion` (`ReactionDiffusionSimulation2D`) | Full WGSL `@compute` + `StorageBufferAttribute` | **MANDATORY** `Boolean(renderer.backend?.isWebGPUBackend)` branch to visual-parity WebGL2 fallback | NEVER dispatch `renderer.compute()` or WebGPU Storage passes without checking `isWebGPUBackend`; ALWAYS `await compileAsync()` behind Poster-First veil to absorb first WGSL compile pause |

---

## 2. Upgraded Flagship Recipes (v3.1 — Zero Plastic Look, Maximum Bandwidth Efficiency)

### Recipe 1 (Upgraded) — XeGTAO Studio Stage via `builtinAOContext` (`@motion3d/tsl-fast-gtao-stage`)
**Why v3.0 was flawed:** Naive `beauty.mul(gtao)` darkens *both* ambient fill and direct key-light specular highlights, turning metallic/porcelain highlights muddy grey.
**v3.1 Fix:** Use half-res **XeGTAONode** (2 slices × 3 steps + single-pass SVGF temporal denoising) injected into `scenePass.contextNode = builtinAOContext(occlusion.getMaterialAONode())` so AO **only attenuates ambient/indirect light** while direct key highlights stay crisp and luminous:

```js
import { RenderPipeline } from "three/webgpu";
import { pass, context, builtinAOContext } from "three/tsl";
import { xeGTAO } from "three-advanced-techniques/rendering/ambient-occlusion/XeGTAONode.js";

export async function createStudioXeGTAOPipeline(renderer, scene, camera) {
  const prePass = pass(scene, camera);
  prePass.contextNode = context({ getAO: null }); // prepass never reads AO it feeds

  const occlusion = xeGTAO(prePass.getTextureNode("depth"), camera, {
    radius: 0.55,
    resolutionScale: 0.5, // quarter-pixel count + SVGF temporal denoising
  });

  const scenePass = pass(scene, camera);
  scenePass.contextNode = builtinAOContext(occlusion.getMaterialAONode());

  const pipeline = new RenderPipeline(renderer);
  pipeline.outputNode = scenePass.getTextureNode("output");
  await occlusion.compileAsync(renderer);
  await renderer.compileAsync(scene, camera);
  return { pipeline, occlusion };
}
```

### Recipe 2 (Upgraded) — 8-Pass Selective HDR Bloom (`@motion3d/tsl-chromatic-bloom-hero`)
Replaces legacy 12-pass Unreal Bloom with an **8-Pass `BloomNode`** (threshold extraction fused into first blur + quarter-res wide mip chain = **~33% less memory bandwidth** on mobile and 4K displays):

```js
import { RenderPipeline } from "three/webgpu";
import { pass, mrt, output, emissive } from "three/tsl";
import { bloom } from "three-advanced-techniques/rendering/bloom/BloomNode.js";

export async function create8PassSelectiveBloom(renderer, scene, camera) {
  const scenePass = pass(scene, camera);
  scenePass.setMRT(mrt({ output, emissive }));

  const colorNode = scenePass.getTextureNode("output");
  const emissiveNode = scenePass.getTextureNode("emissive");
  const bloomNode = bloom(emissiveNode, { strength: 0.88, radius: 0.52, threshold: 0.14 });

  const pipeline = new RenderPipeline(renderer);
  pipeline.outputNode = colorNode.add(bloomNode);
  await bloomNode.compileAsync(renderer);
  return { pipeline, bloomNode };
}
```

### Recipe 3 (New) — Apple-Style Softbox Area Light Soft Shadows (`@motion3d/tsl-softbox-shadow` · Compute/Storage)
True variable-penumbra shadows from `THREE.RectAreaLight` (sharp at contact, silky soft with distance), strictly guarded for WebGPU with a calibrated studio directional PCF fallback on WebGL2:

```js
import { RectAreaLight, DirectionalLight } from "three/webgpu";
import { RectAreaLightShadow } from "three-advanced-techniques/rendering/area-light/RectAreaLightShadow.js";

export async function createSoftboxRig(renderer, scene, camera) {
  const isWebGPU = Boolean(renderer.backend?.isWebGPUBackend);
  const softbox = new RectAreaLight(0xfff6ea, 5.5, 4.2, 2.6);
  softbox.position.set(1.6, 4.4, 2.2);
  softbox.lookAt(0, 0.5, 0);
  scene.add(softbox);

  if (isWebGPU) {
    const areaShadow = new RectAreaLightShadow(softbox, { rayLength: 5.5, mapSize: 1024 });
    await areaShadow.compileAsync(renderer, scene, camera);
    return {
      mode: "webgpu-rect-shadow",
      renderFrame: () => {
        areaShadow.render(renderer, scene, camera);
        renderer.render(scene, camera);
      },
      dispose: () => areaShadow.dispose(),
    };
  }

  // Mandatory WebGL2 fallback: studio soft PCF key light matched to softbox angle
  const key = new DirectionalLight(0xfff6ea, 2.35);
  key.position.copy(softbox.position);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.radius = 4.5;
  scene.add(key);
  return {
    mode: "webgl2-pcf-fallback",
    renderFrame: () => renderer.render(scene, camera),
    dispose: () => key.dispose(),
  };
}
```

### Recipe 4 (New) — 2026 Newton-Method Screen-Space Reflections (`@motion3d/tsl-newton-ssr` · Fragment-Safe)
Solves depth-buffer reflection intersections via Newton's method (JCGT 2026) instead of brute-force ray marching, with glossy `smear` wet-floor reflections:

```js
import { RenderPipeline } from "three/webgpu";
import { pass, mrt, output, velocity } from "three/tsl";
import { ssr, ssrGBuffer, ssrComposite } from "three-advanced-techniques/rendering/screen-space-reflections/SSRNode.js";

export async function createNewtonSSRPipeline(renderer, scene, camera) {
  const scenePass = pass(scene, camera, { samples: 0 });
  scenePass.setMRT(mrt({ output, velocity, ...ssrGBuffer() }));
  const color = scenePass.getTextureNode("output");
  const reflections = ssr(color, scenePass, { thickness: 0.18, blurScale: 0.85, smear: 1.4 });

  const pipeline = new RenderPipeline(renderer);
  pipeline.outputNode = ssrComposite(color, reflections, scene.environment);
  await reflections.compileAsync(renderer);
  return { pipeline, reflections };
}
```

### Recipe 5 (New) — 0.5× Temporal Anti-Aliasing Upscaler (`@motion3d/tsl-taau-upscaler` · Fragment-Safe)
Shades only **25% of pixels** (`setResolutionScale(0.5)`) on mobile GPUs and reconstructs MSAA-grade crisp edges with Halton subpixel jitter + YCoCg variance clamping:

```js
import { RenderPipeline } from "three/webgpu";
import { pass, mrt, output, velocity, renderOutput } from "three/tsl";
import { taau } from "three-advanced-techniques/rendering/taau/TAAUNode.js";

export async function createTAAUPipeline(renderer, scene, camera, scale = 0.5) {
  const scenePass = pass(scene, camera, { samples: 0 });
  scenePass.setMRT(mrt({ output, velocity }));
  scenePass.setResolutionScale(scale);

  const taauNode = taau(
    scenePass.getTextureNode("output"),
    scenePass.getTextureNode("depth"),
    scenePass.getTextureNode("velocity"),
    camera,
    { maxAccumulation: 24 }
  );
  const pipeline = new RenderPipeline(renderer);
  pipeline.outputNode = renderOutput(taauNode.getTextureNode());
  await taauNode.compileAsync(renderer);
  return { pipeline, taauNode };
}
```

### Recipe 6 (New) — Depth-Aware Artifact-Free Motion Blur (`@motion3d/tsl-motion-blur` · Compute)
Tile-max (`32×32`) McGuire/CoD:AW reconstruction filter: zero cost on static tiles, zero foreground bleed into static sky/background. Guarded with `isWebGPUBackend` + depth-weighted WebGL2 fallback.

### Recipe 7 (New) — Anti-Interpenetration Soft Strand/Cable Physics (`@motion3d/tsl-strand-physics` · Compute)
`NoodleSimulation` (XPBD + Discrete Elastic Rods + Offset Geometric Contact) on WebGPU; deterministic zero-GC XPBD Verlet tube fallback on WebGL2.

### Recipe 8 (New) — Interactive 3D Surface Reaction-Diffusion Relief (`@motion3d/tsl-reaction-diffusion` · Compute)
`ReactionDiffusionSimulation2D` (Gray-Scott PDE directly on any indexed triangle mesh surface with raycast brush painting) on WebGPU; multi-octave procedural TSL/GLSL gold-glaze coral relief fallback on WebGL2.

### Recipe 9 (Optional) — Driving TSL `UniformNode` & `InstancedMesh` with Pure-MIT `animejs@5`
When orchestrating multi-phase shader uniform transitions (dissolve progress, bloom surge, glass distortion) or staggered `InstancedMesh` arrays, you may optionally inject pure MIT `animejs@^5.0.1` (`animejs/adapters/three`) — **never** commercial `@animatorkit/editor`:

```js
import { uniform } from "three/tsl";
import { createTimeline, stagger, engine } from "animejs";
import { getInstances, commitChanges } from "animejs/adapters/three";

engine.useDefaultMainLoop = false; // deterministic external clock
const uDissolve = uniform(0);
const tl = createTimeline({ autoplay: false })
  .add(uDissolve, { value: [0, 1], duration: 1600, ease: "inOutQuad" }, 0)
  .add(getInstances(instancedMesh), { scale: [0.2, 1], delay: stagger(18), duration: 900 }, 120);

export function updateAt(tSec) {
  const ms = tSec * 1000;
  tl.seek(ms);
  engine.update(ms);
  commitChanges(instancedMesh);
}
```

---

## 3. Quick-Install All 14 Free MIT `@motion3d/tsl-*` Shadcn Blocks

All **14 permanently free MIT WebGPU/TSL blocks** live in `https://motion3d.dev/r/registry.json` (zero API key, zero login) and are discoverable live via `motion3d-mcp` (`get_shadcn_tsl_block(filter="tsl")`):

```bash
# Zone A — 0-Compute Fragment-Safe (WebGPU + Auto-WebGL2)
npx shadcn@latest add https://motion3d.dev/r/tsl-liquid-glass-card.json
npx shadcn@latest add https://motion3d.dev/r/tsl-fast-gtao-stage.json          # v3.1 Upgraded: XeGTAO + builtinAOContext
npx shadcn@latest add https://motion3d.dev/r/tsl-chromatic-bloom-hero.json     # v3.1 Upgraded: 8-Pass BloomNode
npx shadcn@latest add https://motion3d.dev/r/tsl-newton-ssr.json               # NEW: 2026 Newton-method SSR
npx shadcn@latest add https://motion3d.dev/r/tsl-taau-upscaler.json            # NEW: 0.5x Temporal Upscaling
npx shadcn@latest add https://motion3d.dev/r/tsl-holographic-foil.json
npx shadcn@latest add https://motion3d.dev/r/tsl-noise-dissolve.json
npx shadcn@latest add https://motion3d.dev/r/tsl-volumetric-godrays.json
npx shadcn@latest add https://motion3d.dev/r/tsl-ripple-refraction.json

# Zone B — WebGPU Compute / Storage (Mandatory isWebGPUBackend Guard + WebGL2 Fallback + compileAsync Veil)
npx shadcn@latest add https://motion3d.dev/r/tsl-softbox-shadow.json           # NEW: RectAreaLightShadow Softbox
npx shadcn@latest add https://motion3d.dev/r/tsl-motion-blur.json              # NEW: Depth-Aware Tile Motion Blur
npx shadcn@latest add https://motion3d.dev/r/tsl-curl-fluid-compute.json
npx shadcn@latest add https://motion3d.dev/r/tsl-strand-physics.json           # NEW: NoodleSimulation Soft Cables
npx shadcn@latest add https://motion3d.dev/r/tsl-reaction-diffusion.json       # NEW: 3D Mesh Gray-Scott Relief
```

---

## 4. Reference & Attribution Files

- [`references/tsl-starter-scene.mjs`](references/tsl-starter-scene.mjs) — Local offline Three.js r187+ starter with `GPUTierDetector` auto-tiering, `compileAsync()` veil, and clean `dispose()`.
- [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) — Full MIT notices including `three-advanced-techniques` (`Copyright (c) 2026 Marco Fugaro`), `three` (`r187`), and `three-mesh-bvh`.
