---
name: neural-cloth-physics
description: "Browser-native 60fps deformable cloth and soft-body physics skill combining Apache-2.0 NeDO (~26KB FP16 WebGPU WGSL Compute iterative potential solver) architecture patterns with a zero-dependency WebGL2 XPBD fallback solver (24x24 sub-stepped spring-mass + sphere/cursor collision truncation) so interactive silk, couture, and inflatable-packaging heroes run at 60fps on 100% of browsers with proper Apache-2.0 NOTICE attribution. Use when building reactive cloth, drapery, or soft-body web heroes; not for rigid-body vehicle physics."
license: MIT
metadata:
  author: Motion3D
  version: "3.0.0"
  pillar: assets-tools
  category: agent-skills-other
  difficulty: advanced
  tier: free
  page_url: "https://motion3d.dev/assets/agent-skills/"
  tags:
    - neural-cloth
    - nedo
    - xpbd
    - webgpu-compute
    - wgsl
    - soft-body
    - cloth-physics
    - webgl2-fallback
---

# Neural Cloth Physics — NeDO (~26KB FP16 WGSL Compute) + WebGL2 XPBD Dual Solver

> **Free MIT / Apache-2.0-Attributed Soft-Body Physics Skill (`Assets & Tools` / `agent-skills-other` · `WebGPU Compute + WebGL2 XPBD` · `60fps`)**
> Build tactile silk drapery, luxury couture reveals, architectural wind sails, and inflatable packaging heroes that respond to cursor velocity and 3D sphere colliders at **60fps across 100% of browsers** — combining the **Apache-2.0 NeDO (~26KB FP16 WebGPU WGSL Compute iterative potential solver)** architecture pattern on WebGPU with a zero-dependency **`24×24` sub-stepped WebGL2 XPBD fallback solver** everywhere else.
> *中文触发提示：浏览器原生 60fps 柔性布料与软体物理首屏（融合 Apache-2.0 NeDO 约 26KB FP16 WebGPU WGSL Compute 迭代势能求解器模式 + 零依赖 `24×24` 子步 WebGL2 XPBD 弹簧质点与球体/光标碰撞截断降级引擎，附合规 Apache-2.0 NOTICE 声明）。*

---

## 1. Dual-Solver Architecture (100% Browser Coverage)

Never ship a WebGPU-Compute-only cloth hero that turns blank or rigid on browsers without `navigator.gpu`. Always boot through the dual factory in [`references/cloth-dual-solver.js`](references/cloth-dual-solver.js):

| Runtime Tier | Solver Path | Payload Overhead | Compute Budget (60fps) | Best Use Case |
|---|---|---:|---:|---|
| **WebGPU (`navigator.gpu` + Compute)** | **NeDO-Style FP16 WGSL Compute Iterative Potential Solver** (`@workgroup_size(64)`) | **`~26 KB`** FP16 packed weight buffer (`13,312` half-floats in `u32` storage) | `< 0.9 ms / frame` GPU (zero CPU readback) | High-density couture silk (`48×48`–`96×96`), multi-garment drapes, inflatable soft-bodies |
| **WebGL2 Fallback (Safari / Firefox / Older Mobile)** | **Zero-Dep Sub-Stepped XPBD Solver** (`24×24` grid, `4` substeps, zero GC allocs) | **`~7 KB`** ESM (`0` WASM, `0` CDN) | `< 1.4 ms / frame` CPU + `bufferSubData` upload | Guaranteed 60fps silk, banners, packaging heroes on 100% of devices |

---

## 2. How the Two Solvers Work

### 2.1 WebGPU Tier — NeDO (~26KB FP16 WGSL Iterative Potential Architecture)
Instead of running dozens of serial Gauss-Seidel constraint sweeps on the CPU, a NeDO-style neural potential solver evaluates compact local deformation energy gradients directly in a parallel WGSL compute shader:
1. **Compact FP16 Weight Packing (`~26 KB`):** Pack `13,312` half-precision (`f16`) weights into `6,656 × u32` words (`26,624 bytes`) using IEEE-754 half-float packing (`unpack2x16float` in WGSL — works even when the `shader-f16` WebGPU feature is not enabled!).
2. **Parallel Vertex Potential Step (`@compute @workgroup_size(64)`):**
   - Integrates inertia + gravity + deterministic curl wind field.
   - Evaluates a compact residual elastic potential gradient against the 4-ring neighborhood using the packed FP16 parameters.
   - Truncates penetration cleanly against analytical sphere colliders and the cursor interaction sphere (`r = cursorRadius`) in the same dispatch pass.
   - Writes updated positions directly into the vertex `GPUBuffer` bound to the render pipeline (**zero CPU readback**).
3. **Apache-2.0 Attribution:** Keep [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) alongside your distribution whenever shipping NeDO weights or derivative WGSL potential kernels.

### 2.2 WebGL2 Tier — Zero-GC `24×24` Sub-Stepped XPBD Fallback
Extended Position Based Dynamics (**XPBD**) guarantees unconditional stability even when visitors whip the cursor across the fabric:
1. **Fixed `Float32Array` Layout (Zero Per-Frame GC):** Pre-allocate `positions`, `prevPositions`, `invMass`, `normals`, `uvs`, and constraint index/rest-length typed arrays once at init.
2. **3 Constraint Families (Tunable Material Feel):**
   - **Structural** (`(i, j)` ↔ `(i+1, j)` & `(i, j+1)`): controls tensile stretch (`compliance = 0.0001` silk vs `0.004` latex).
   - **Shear** (diagonals): resists skew wrinkling.
   - **Bending** (2-hop `(i, j)` ↔ `(i+2, j)` & `(i, j+2)`): creates realistic broad sculptural folds instead of paper creases.
3. **Sub-Stepping (`substeps = 4`) + Collision Truncation:**
   - Divide `dt = Math.min(dt, 1 / 30)` into `4` sub-steps (`subDt = dt / 4`).
   - Project each free vertex (`invMass > 0`) outward from any sphere obstacle (`dist < radius + margin`) and apply smooth cursor impulse truncation so vertices never tunnel or explode.
4. **Fast Area-Weighted Smooth Normals:** Recompute `normals` in-place from triangle cross products (`computeNormals()`) and upload `positions` + `normals` via `gl.bufferSubData` (or Three.js `attr.needsUpdate = true`).

---

## 3. Material Presets (Silk · Couture Satin · Inflatable Packaging)

| Material Look | `substeps` | `structuralCompliance` | `bendCompliance` | `damping` | `windStrength` | Shader Shading Tip |
|---|---:|---:|---:|---:|---:|---|
| **Liquid Silk** | `4` | `0.00012` | `0.018` | `0.992` | `1.35` | Anisotropic sheen + high Fresnel rim (`85/15` cool-warm) |
| **Heavy Couture Velvet** | `4` | `0.00008` | `0.006` | `0.985` | `0.75` | High roughness (`0.72`) + warm grazing sheen lobe |
| **Inflatable Foil Pouch** | `5` | `0.00025` | `0.004` | `0.988` | `0.35` | Internal pressure normal push (`pressure = 1.8`) + metallic clearcoat |

---

## 4. Drop-In Integration Pattern (Three.js or Raw WebGL2)

```js
import { createDualClothSolver } from "./cloth-dual-solver.js";

// Automatically activates NeDO FP16 WGSL Compute if GPUDevice is provided,
// otherwise falls back seamlessly to the 24x24 WebGL2 XPBD solver.
const cloth = await createDualClothSolver({
  device: renderer?.backend?.device || null, // null -> forces WebGL2 XPBD path
  cols: 24,
  rows: 24,
  width: 2.6,
  height: 2.2,
  pinMode: "top-corners", // "top-edge" | "top-corners" | "curtain-rings"
  sphereCollider: { x: 0, y: -0.15, z: -0.22, r: 0.52 },
});

// Inside your DPR<=2, visibilitychange-guarded rAF loop:
function step(dt, elapsedSec, pointerWorld) {
  if (cloth.mode === "webgl2-xpbd") {
    cloth.step(dt, elapsedSec, pointerWorld);
    positionAttr.needsUpdate = true;
    normalAttr.needsUpdate = true;
  } else {
    const encoder = device.createCommandEncoder();
    cloth.dispatchGPU(encoder, dt, elapsedSec, pointerWorld);
    device.queue.submit([encoder.finish()]);
  }
}
```

---

## 5. Runnable Reference Files & Attribution

- [`references/cloth-dual-solver.js`](references/cloth-dual-solver.js) — Complete zero-dependency ES module implementing both `XPBDClothSolver` (`24×24` sub-stepped XPBD + sphere/cursor collision truncation + zero-GC normals) and `NeDOWebGPUSolver` (`~26 KB` FP16 packed weight buffer + `@workgroup_size(64)` WGSL compute pipeline) behind `createDualClothSolver()`.
- [`references/cloth-preview.html`](references/cloth-preview.html) — 100% offline runnable interactive WebGL2 silk cloth hero importing `./cloth-dual-solver.js` (drag pointer to ripple silk around a studio sphere collider, toggle Silk / Couture / Inflatable presets, `DPR <= 2`, hard `cancelAnimationFrame` pause).
- [`references/THIRD_PARTY_NOTICE.txt`](references/THIRD_PARTY_NOTICE.txt) — Apache-2.0 attribution notice for NeDO neural deformable object solver patterns.

---

## 6. Pre-Ship Verification Checklist

- [ ] Tested BOTH WebGPU (`device` present) and forced WebGL2 fallback (`device: null`) with zero console errors.
- [ ] `dt` clamped to `<= 1/30` (`0.033s`) and sub-stepped so tab resume never explodes vertices.
- [ ] `document.hidden` and `kino:pause` hard-stop the physics step and `rAF` pump.
- [ ] Zero per-frame heap allocations inside `XPBDClothSolver.step()` and `computeNormals()`.
- [ ] `THIRD_PARTY_NOTICE.txt` preserved when distributing NeDO neural solver derivatives.
