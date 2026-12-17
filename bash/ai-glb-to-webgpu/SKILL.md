---
name: ai-glb-to-webgpu
description: "End-to-end pipeline (v3.1) turning bloated 15-40MB AI-generated 3D models (Tripo, Meshy, Hunyuan3D, Rodin) into ~1.0MB 60fps mobile-ready WebGPU/WebGL2 studio hero assets: gltf-transform Meshopt + WebP/KTX2 (1024px) compression CLI, A-D mobile budget table, center/ground normalization, rigid-body Precomputed Studio Lighting (.bake multi-bounce radiosity + contact occlusion cache eliminating plastic clay look without runtime raytracing stutter), 5 studio light-tent presets, and Motion3D's zero-login browser GLB viewer/compressor + baker. Use when shipping AI-generated 3D meshes on landing pages or e-commerce stages; not for sculptural CAD modeling."
license: MIT
metadata:
  author: Motion3D
  version: "3.1.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: beginner
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - ai-3d
    - glb-compression
    - meshopt
    - webp
    - ktx2
    - tripo
    - meshy
    - hunyuan3d
    - rodin
    - webgpu
---

# AI GLB to WebGPU (v3.1) — 40MB AI 3D Model → ~1.0MB Studio-Baked 60fps Hero Pipeline

> **Free MIT AI-3D Production Pipeline Skill (`Assets & Tools` / `agent-skills-other` · `Meshopt + WebP/KTX2 + .bake Radiosity` · `60fps` · MIT)**
> AI 3D generators (**Tripo, Meshy, Hunyuan3D, Rodin**) routinely export `15 MB – 40 MB` `.glb` files with `200k–500k` raw triangles, uncompressed `4096×4096` PNG PBR maps, floating pivot origins, and a flat **"plastic gray model"** look under real-time lighting. This skill turns any raw AI GLB into a **`~1.0 MB` Grade-A mobile hero** with deterministic center/ground normalization, **rigid-body Precomputed Studio Lighting (`.bake` multi-bounce radiosity + contact shadow cache)**, and 5 studio light-tent presets.
> *中文触发提示：把 Tripo / Meshy / Hunyuan3D / Rodin 生成的 15–40MB 臃肿 AI 3D 模型压缩并标准化为约 1.0MB 的 60fps 移动端 WebGPU/WebGL2 影棚级首屏资产（v3.1 新增刚体商品 Precomputed Lighting `.bake` 多弹跳间接光与接触阴影缓存，彻底告别塑料灰模感且避免线上现场光追卡死）。*

---

## 1. Zero-Login Browser Companion (Instant Audit Before CLI)

Need a 5-second visual check without opening a terminal? Drop any `.glb` locally (100% in-browser, zero server upload) into Motion3D's free companion tool:
- **Motion3D GLB Viewer & Compressor:** [`https://motion3d.dev/tools/glb-viewer-and-compressor/`](https://motion3d.dev/tools/glb-viewer-and-compressor/)
- Or open the bundled offline starter [`references/webgpu-glb-hero.html`](references/webgpu-glb-hero.html) over HTTP (`npm run dev` → `/ai-glb-hero/`), which includes an offline binary GLB 2.0 A–D auditor and all 5 studio light-tent presets.

---

## 2. A–D Mobile 60fps GLB Budget Table

Audit every AI-generated model against these hard thresholds before shipping on a landing page or Shopify/DTC storefront:

| Grade | GLB Payload | Triangles | Max Texture Edge | Draw Calls / Primitives | Verdict |
|---|---:|---:|---:|---:|---|
| **A (Hero Ideal)** | `<= 1.2 MB` | `<= 35,000` | `<= 1024 px` | `<= 12` | Ship on mobile & desktop heroes (target `~1.0 MB`) |
| **B (Acceptable)** | `<= 2.5 MB` | `<= 65,000` | `<= 1024 px` | `<= 24` | Acceptable for dedicated product configurators (use Poster-First lazy load) |
| **C (Heavy Warning)** | `<= 5.0 MB` | `<= 120,000` | `<= 2048 px` | `<= 48` | Desktop-only warning; decimate geometry & cap textures at `1024px` |
| **D (Mobile Blocker)** | `> 5.0 MB` | `> 120,000` | `> 2048 px` | `> 48` | **Reject** — raw Tripo/Meshy/Rodin export; MUST compress before commit |

---

## 3. One-Command CLI Recipe (`gltf-transform` Meshopt + 1024px WebP / KTX2)

Run the bundled script [`references/optimize-ai-glb.sh`](references/optimize-ai-glb.sh):

```bash
# Default Grade-A pipeline: weld + simplify (0.35 ratio) + 1024px WebP + Meshopt
bash skills/ai-glb-to-webgpu/references/optimize-ai-glb.sh ./raw-tripo.glb ./hero-opt.glb

# Ultra-compact mobile preset (0.20 simplify ratio, 1024px KTX2 UASTC/ETC1S + Meshopt)
TEXTURE_FORMAT=ktx2 SIMPLIFY_RATIO=0.20 MAX_TEX=1024 \
  bash skills/ai-glb-to-webgpu/references/optimize-ai-glb.sh ./raw-rodin.glb ./hero-ktx2.glb
```

### Under the Hood (Exact `gltf-transform` Sequence)
1. **Inspect baseline:** `npx @gltf-transform/cli inspect raw.glb`
2. **Weld & Decimate (Target `<= 35k` tris):**
   ```bash
   npx @gltf-transform/cli weld raw.glb step1.glb
   npx @gltf-transform/cli simplify step1.glb step2.glb --ratio 0.35 --error 0.001
   ```
3. **Prune unused nodes & deduplicate accessors/materials:**
   ```bash
   npx @gltf-transform/cli prune step2.glb step3.glb
   npx @gltf-transform/cli dedup step3.glb step4.glb
   ```
4. **Texture Resize (`<= 1024px`) + WebP (or KTX2 GPU-compressed):**
   ```bash
   # Fastest universal path (98% browser support, ~70-85% texture savings):
   npx @gltf-transform/cli webp step4.glb step5.glb --width 1024 --height 1024 --quality 84

   # GPU-resident VRAM path (requires KTX-Software `toktx` + KTX2Loader):
   # npx @gltf-transform/cli uastc step4.glb step5.glb --level 2 --zstd 18
   # npx @gltf-transform/cli etc1s step4.glb step5.glb --quality 192
   ```
5. **Meshopt Geometry Quantization & Compression (`EXT_meshopt_compression`):**
   ```bash
   npx @gltf-transform/cli meshopt step5.glb hero-opt.glb --level medium
   ```
   *Why Meshopt over Draco for mobile heroes?* Meshopt decodes **3–5× faster** in WebAssembly (`~15 KB gz` decoder), preserves smooth vertex cache locality, and plays cleanly with morph targets and skinning.

---

## 4. Center, Ground & Uniform-Scale Normalization (Zero Floating / Clipping)

AI generators produce wildly inconsistent scales (`0.01m` to `120m`) and off-center bounding boxes. Always normalize right after `GLTFLoader.loadAsync()`:

```js
import { Box3, Vector3, Group } from "three/webgpu";

export function normalizeHeroGLB(gltfScene, targetExtent = 2.0) {
  const wrapper = new Group();
  wrapper.add(gltfScene);

  // Measure world-space AABB
  gltfScene.updateMatrixWorld(true);
  const box = new Box3().setFromObject(gltfScene);
  const size = new Vector3();
  const center = new Vector3();
  box.getSize(size);
  box.getCenter(center);

  const maxAxis = Math.max(size.x, size.y, size.z, 1e-4);
  const scale = targetExtent / maxAxis;

  gltfScene.scale.multiplyScalar(scale);
  // Center X & Z at origin; ground bottom face cleanly on y = 0 studio plinth
  gltfScene.position.set(
    -center.x * scale,
    -box.min.y * scale,
    -center.z * scale
  );

  gltfScene.traverse((node) => {
    if (node.isMesh) {
      node.castShadow = true;
      node.receiveShadow = true;
      if (node.material && "envMapIntensity" in node.material) {
        node.material.envMapIntensity = 1.15;
      }
    }
  });

  return { wrapper, normalizedHeight: size.y * scale };
}
```

### Local Offline Loader Wiring (`GLTFLoader` + `MeshoptDecoder`)
```js
import { GLTFLoader } from "three/addons/loaders/GLTFLoader.js";
import { MeshoptDecoder } from "three/addons/libs/meshopt_decoder.module.js";

const loader = new GLTFLoader();
loader.setMeshoptDecoder(MeshoptDecoder);
const gltf = await loader.loadAsync("./assets/hero-opt.glb");
const { wrapper } = normalizeHeroGLB(gltf.scene, 2.0);
scene.add(wrapper);
```

---

## 5. Five Studio Light-Tent Presets (85/15 ACES + Zero External `.hdr`)

Every preset drives procedural `PMREMGenerator` softbox panels + 3-point lights (`ACESFilmicToneMapping`):

| # | Preset Name | Backdrop Hex | Key Light (Cool/Neutral) | Warm / Accent Rim | Exposure | Best For |
|---|---|---|---|---|---:|---|
| 1 | **Obsidian Rim** | `#07090F` | `#EAF2FF` (`2.25`) | `#FFB36B` (`1.15`) | `1.08` | Hardware, AI devices, audio, dark SaaS |
| 2 | **Porcelain Cyclorama** | `#ECEFF4` | `#FFF6EA` (`2.40`) | `#8AB8FF` (`0.72`) | `1.04` | Sneakers, ceramics, consumer DTC, light heroes |
| 3 | **Amber Foundry** | `#0C0907` | `#FFE6C8` (`2.15`) | `#FF7E3B` (`1.35`) | `1.10` | Watches, industrial metal, espresso, luxury goods |
| 4 | **Cobalt Cleanroom** | `#070D1A` | `#D7ECFF` (`2.30`) | `#56D8FF` (`1.10`) | `1.06` | Robotics, medical tech, optics, semiconductors |
| 5 | **Museum Chiaroscuro** | `#09090B` | `#F5EFE6` (`2.60` tight key) | `#D8F86B` (`0.65`) | `1.02` | Sculptural art, collectibles, fashion busts |

---

## 6. Rigid-Body Precomputed Studio Lighting (`.bake` Multi-Bounce Cache — New in v3.1)

Even after compressing a Tripo/Meshy GLB to `~1.0 MB`, standard real-time WebGL/WebGPU lighting still looks **"plastic"** because single-bounce directional lights lack cavity self-shadowing, multi-bounce diffuse inter-reflection (radiosity), and grounded plinth contact occlusion.

**Why Precompute Offline into `.bake` Instead of Live Raytracing on Visit?**
- Live BVH raytracing in a visitor's browser freezes mobile devices and blows LCP.
- For **rigid-body products** (sneakers, headphones, watches, bottles, ceramics, sculptures on turntables), geometry never deforms — so you bake **once** (locally in Motion3D's `GLB Viewer & Compressor` or via `PrecomputedRadiosity` + `SelfShadowVisibilityMasks` + `ContactOcclusion` from MIT `three-advanced-techniques`), ship a lightweight **`model.bake` binary cache (`~30–180 KB`)** alongside `hero-opt.glb`, and shade dynamic moving lights + rotating turntables at **60fps (`~1.4ms` CPU)**.

### Binary `.bake` Cache Contract (`M3DB` v1)
Exported directly from [`/tools/glb-viewer-and-compressor/`](https://motion3d.dev/tools/glb-viewer-and-compressor/) with zero server upload:
1. **Header (16 bytes):** Magic `M3DB`, version `1`, `vertexCount`, `bounces` (default `2`), `flags` (AO + Multi-Bounce Radiosity + Plinth Contact Map).
2. **Vertex Lighting Payload:** Quantized `Uint8` per-vertex `[bounceR, bounceG, bounceB, cavityAO]` (`4 bytes/vertex` → a 25k-vertex Grade-A hero weighs only `~100 KB` raw / `~42 KB gz`).
3. **Contact Shadow Plane (64×64 `Uint8` = `4 KB`):** Baked floor/plinth ambient contact occlusion aligned to the normalized `y = 0` footprint.
4. **Runtime Application (WebGPU TSL & WebGL2 Compatible):** Bind the loaded `.bake` buffer as vertex attribute `aStudioBake` (or `color` attribute multiplier) feeding **only the indirect/ambient light path** (`builtinAOContext` on WebGPU TSL, or ambient/hemisphere modulation on WebGL2) so direct key specular highlights stay sharp and never turn muddy grey!

> **Constraint:** `.bake` Precomputed Lighting applies strictly to **rigid / indexed static meshes** (never skinned character rigs). Always bundle `model.bake` beside `hero-opt.glb` as a static asset — never trigger live BVH baking on customer page load.

---

## 7. Reference Files

- [`references/optimize-ai-glb.sh`](references/optimize-ai-glb.sh) — Production bash CLI compressing raw AI `.glb` models via `@gltf-transform/cli` (`weld → simplify → prune → dedup → 1024px WebP/KTX2 → meshopt`) with automatic before/after KB report and A–D grade check.
- [`references/webgpu-glb-hero.html`](references/webgpu-glb-hero.html) — 100% offline standalone studio hero + real binary GLB 2.0 A–D auditor (drag-and-drop any `.glb`) + live interactive 60fps 3D stage with all 5 Studio Light-Tent presets.
- [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) — MIT notices (`three-advanced-techniques`, `three-mesh-bvh`, `three`).
