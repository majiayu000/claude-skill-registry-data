---
name: opentv-3d-sculta
description: Use when a coding agent needs deterministic, zero-GPU 3D white-box scenes, props, or architectural blocking via Sculta inside OpenTV to lock spatial consistency across multi-shot AI video workflows (HappyWan, Magi2, MiniMax H3 Ref2VA).
---

# OpenTV 3D Spatial Blocking Skill (Sculta)

Generate clean, watertight, multi-part 3D `.glb` assets and zero-GPU multi-angle studio PNGs in milliseconds using **Sculta** (`Sculta-Pipe`), then wire those views into OpenTV's `ImageNode -> VideoNode` DAG so every camera angle obeys the exact same 3D geometry.

> **License boundary**: OpenTV is Apache-2.0; `sculta-3d` is GPL-3.0. Always invoke Sculta strictly as an external subprocess (native `sculta` binary or `npx -y -p sculta-3d sculta` / `sculta-mcp`) — never bundle it into OpenTV's `package.json`.

## 1. When to Use Sculta in OpenTV

Reach for Sculta **before** burning image/video tokens whenever a short drama or motion comic needs:
- **Spatial consistency across reverse shots & coverage**: Build an interior room, alley, rooftop, or ancient pavilion once, then render `front`, `left`, `right`, `iso`, `top`, or `quad` views so doors, windows, furniture, and sightlines never teleport between cuts.
- **Hero props & sci-fi/period structures**: Cyber street lamps, spaceship airlocks, artifact pedestals, weapons, shrines, or futuristic consoles that reappear across episodes.
- **Multi-reference video anchoring**: Feed rendered views into `ImageNode` (stylized paint-over) and connect to **HappyWan**, **Magi 2**, or **MiniMax H3 Ref2VA** (`reference-to-video` / `first-last-frame`) to cut spatial hallucination retries by up to 10x.

## 2. `Sculta-Pipe` Quick Reference

Sculta uses a **Z-up** coordinate system, defaults to **meters (`m`)**, and enforces **watertight manifold geometry** by default (`--strict`).

### Primitives & Positioning
```python
# Box, cylinder, cone, sphere, icosphere, torus, pipe
base   = box(1.2, 0.8, 0.2, at=(0, 0, 0.1))
pillar = cyl(0.12, 2.6, segs=16, at=(0, 0, 1.4))
roof   = cone(1.8, 0.2, 0.8, segs=6, at=(0, 0, 3.1))
orb    = sphere(0.25, segs=24, at=(0, 0, 1.2))
ring   = torus(0.4, 0.03, segs=32, at=(0, 0, 1.0), rot=(90, 0, 0))
tube_w = pipe(0.5, 0.38, 0.2, at=(0, 0, 2.7))
```

### Booleans, Bevels, Arrays & Comprehensions
```python
# Pipe operations left-to-right with `|`
wall = box(4.0, 0.2, 3.0, at=(0, 2.0, 1.5)) | cut(box(1.6, 0.5, 1.2, at=(0, 2.0, 1.6))) | bevel(outer_rim, 0.03)

# Union helper & list comprehensions (use tuple pairs for 2D grids)
legs = [box(0.08, 0.08, 0.72, at=(dx, dy, 0.36)) for (dx, dy) in [(-0.7, -0.3), (0.7, -0.3), (-0.7, 0.3), (0.7, 0.3)]]

# Prefix temporary helper meshes with `_` so they are excluded from `--scene` export
_cutout = box(1.0, 1.0, 1.0, at=(0, 0, 0.5))
```
Key operators: `add(b, at=)`, `cut(b, at=)`, `intersect(b)`, `bevel(top_rim|bottom_rim|outer_rim|vertical|all, w)`, `move(x,y,z)`, `rot(rx,ry,rz)`, `scale(sx,sy,sz)`, `mirror(x|y|z)`, `radial(n, r=, axis=z)`, `array(n, step)`.

### The 6 Semantic Material Slots

Always assign one of the 6 canonical slots via `| mat(...)` so white-box renders have clear visual hierarchy and downstream stylized Img2Img models can tell materials apart:

| Slot | Purpose | Example `mat(...)` |
| --- | --- | --- |
| `primary` | Main structural mass (walls, hull, column) | `mat("primary", color=(0.28, 0.31, 0.36), metallic=0.7, roughness=0.38)` |
| `secondary` | Floors, bases, secondary panels | `mat("secondary", color=(0.72, 0.69, 0.64), roughness=0.78)` |
| `trim` | Frames, railings, beams, hardware | `mat("trim", color=(0.24, 0.26, 0.30), metallic=0.8, roughness=0.35)` |
| `accent` | Focal hero color (pillars, sofa, hazard lock) | `mat("accent", color=(0.94, 0.62, 0.12), roughness=0.35)` |
| `emissive` | Neon signs, light strips, energy rings | `mat("emissive", color=(0.15, 0.92, 1.0), emissive=(0.15, 0.92, 1.0), roughness=0.1)` |
| `glass` | Windows, viewports, display domes | `mat("glass", color=(0.72, 0.88, 0.98), roughness=0.08, transmission=0.75)` |

## 3. Calling OpenTV MCP Tools (or Standalone Sculta MCP)

### Preferred: Built-in OpenTV MCP Tools
1. **`opentv_build_3d_sculta`**
   - Arguments: `projectId`, `name`, `code` (valid `Sculta-Pipe`), `unit` (`'m' | 'mm'`), `views` (`'quad' | 'front' | 'back' | 'right' | 'left' | 'top' | 'iso'`), `strict` (default `true`), `drawBlueprint` (optional `.svg` 3-view blueprint), `canvasId`.
   - Outputs automatically saved & registered in the project:
     - `assets/3d/<slug>.glb` (`kind: 'model3d'`)
     - `assets/images/<slug>-<views>.png` (`kind: 'image'`, `category: 'scene'`)
     - `assets/scripts/<slug>.sculta` (reproducible source)
     - Optional `assets/images/<slug>-blueprint.svg`
2. **`opentv_render_3d_views`**
   - Arguments: `projectId`, `glbRelativePath`, `views` (`'front' | 'left' | 'right' | 'iso' | 'top' | 'back' | 'quad'`), `outputName`, `canvasId`.
   - Re-renders additional camera angles from the saved 3D model without rebuilding geometry.

### Optional: External Sculta MCP Server
If you want direct interactive CAD inspection (`spec`, `lint`, `features`) outside OpenTV's wrappers, connect the external MCP server:
```bash
npx -y -p sculta-3d sculta mcp
```

## 4. Wiring 3D Renders into OpenTV's Video Pipeline

Turn a 15ms 3D white-box build into consistent multi-shot video with minimal retries:

1. **Build the 3D set once**: Call `opentv_build_3d_sculta` with `views: "quad"` for an overview sheet, then call `opentv_render_3d_views` for shot-specific angles (e.g. `front` for Shot 1 establishing, `iso` for Shot 2 push-in, `left` for Shot 3 over-the-shoulder).
2. **Place white-box reference `ImageNode`s**: Use `opentv_add_node` (`type: "image"`) with `outputAssets: [previewAsset]` so the rendered angle is immediately visible on the canvas.
3. **Stylize into photoreal / anime keyframes**: Connect the 3D angle `ImageNode` -> a second `ImageNode` (`mode: "image-to-image"`, model `google/nano-banana-3/edit`) with a style prompt ("keep exact architectural layout and camera perspective, render as rainy cyberpunk cinema still, volumetric fog, 35mm anamorphic").
4. **Animate with spatial lock (`VideoNode`)**:
   - **Single-angle camera move**: Connect stylized `ImageNode` -> `VideoNode` (`mode: "image-to-video"`, `alibaba/happywan/image-to-video` or `minimax/h3-developer/image-to-video`).
   - **Start-to-end perspective transition**: Connect Angle A `ImageNode` (`first_frame`) + Angle B `ImageNode` (`end_frame`) -> `VideoNode` (`mode: "first-last-frame"`).
   - **Multi-view consistency (Ref2VA)**: Connect `quad` + shot-angle stylized keyframes + character turnaround sheet -> `VideoNode` (`mode: "reference-to-video"`, `minimax/h3-fast/reference-to-video` or `sand-ai/magi-2/reference-to-video`).
5. **Interactive custom angles**: Users can also open any project `.glb` inside **3D Studio (`ScultaStudioModal`)**, orbit to any custom low-angle / Dutch / close-up framing with Studio / Cyber / Golden lighting, and click **「截机位 + 连线生视频」** to spawn a wired `ImageNode -> VideoNode` pair in one click.
