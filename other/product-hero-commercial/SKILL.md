---
name: product-hero-commercial
description: Turn raw product photos into luxury studio key visuals, macro texture shots, and multi-angle motion showcase nodes using Nano Banana 3 Edit, Image Upscaler, and Reference-to-Video with strict geometry fidelity.
---

# Studio Product Hero & Multi-Angle Showcase (商业产品棚拍大片)

Transform user-provided product photos (or a detailed SKU brief) into high-craft commercial stills and smooth turntable/macro motion shots without warping logos or packaging geometry.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm`.
- Import the user's source product files with `opentv_import_asset` (never overwrite originals), construct the multi-angle studio node graph with `opentv_batch_build_workflow`, display the per-node cost estimate, and **stop for user confirmation** before invoking `opentv_run_node` or `opentv_run_workflow`.

## 2. Product Fidelity & Lighting Blueprint

1. **Preserve Exact SKU Geometry**:
   - Wire the imported source image directly into every `google/nano-banana-3/edit` (`mode: 'image-to-image'`) and `minimax/h3-fast/reference-to-video` (`mode: 'reference-to-video'`) node.
   - Explicitly specify: `keep exact product silhouette, label typography, proportions, and surface finish from reference image`.
2. **Three Standard Commercial Angles**:
   - **Hero 3/4 Studio Shot**: Softbox rim highlight, subtle slate/stone podium, clean negative space for brand lockup.
   - **Macro Material Detail**: 100mm macro focus on brushed metal, condensation droplets, glass refraction, or fabric weave.
   - **Lifestyle Context Shot**: Product resting naturally on a sunlit marble counter or warm minimalist desk.
3. **Upscale & Turntable Motion**:
   - Chain `atlascloud/image-upscaler` ($0.01/img) before hero export or I2V.
   - Use slow, stabilized camera moves (`slow 30-degree orbital pan`, `gentle linear dolly push`) with `minimax/h3-fast/reference-to-video` ($0.044/s) or `kwaivgi/kling-v3.0-pro/image-to-video` ($0.095/s) for flagship glass/liquid reflections.
