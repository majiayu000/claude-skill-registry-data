---
name: ppt-simple-3d-motion-graphics
description: >-
  Guides creation of simple 3D motion graphics directly inside Microsoft
  PowerPoint without Blender: inserting lightweight .glb/.fbx 3D models,
  applying all 5 native 3D animations (Arrive, Turntable, Swing, Jump & Turn,
  Leave), converting flat 2D shapes into 3D beveled/isometric objects, building
  3D flipping photo cards, floating Instagram/Neumorphic cards, 3D glowing
  charts, and 3D camera orbit Morph sequences. Use when the user asks for 3D
  PowerPoint slides, rotatable 3D models, simple 3D motion graphics, or
  depth/bevel/perspective effects without external 3D software.
---

# Simple 3D Motion Graphics in PowerPoint

Build studio-grade **3D motion graphics** directly inside **Microsoft PowerPoint 2019 / 2021 / Microsoft 365** — no Blender, Cinema 4D, or After Effects needed.

For deep step-by-step recipes, exact lighting/bevel tables, `.glb` optimization limits, 3D Isometric Glowing Pedestals + Neon Rings, 3D Glass Cylinder Liquid Tubes, 3D Editorial Flipping Cards, and 3D Earth/Atom deep-space Turntable/Zoom workflows, read [native-3d-and-depth-tricks.md](./references/native-3d-and-depth-tricks.md).

## 5 Native 3D Animations (`Animations > 3D`)

| # | Animation | Category | Best Use Case | Recommended Settings |
| --- | --- | --- | --- | --- |
| 1 | **Arrive** | Entrance | Hero reveal rotating smoothly onto stage | `1.00–1.50 s`, `With Previous` |
| 2 | **Turntable** | Emphasis | Continuous 360° studio product display | `Continuous`, `6.00–12.00 s`, `Repeat: Until End of Slide` |
| 3 | **Swing** | Emphasis | Subtle pendulum wobble on globes/icons | `Small / Subtle`, `2.00–3.00 s`, `Repeat: Until End of Slide` |
| 4 | **Jump & Turn** | Emphasis | Energetic hop + 360° flip for highlights | `1.25–1.75 s`, `On Click` |
| 5 | **Leave** | Exit | Smooth spin-away exit before next topic | `0.75–1.00 s`, `After Previous` |

## Fast Workflow (4 Steps)

1. **Insert Lightweight 3D Asset:** `Insert > 3D Models > Stock 3D Models` or load a local **`.glb`** (`< 5–15 MB`, low-poly, `1024×1024` textures).
2. **Frame Camera Consistently:** Open **`3D Model Format > 3D Model Views`** and pick a preset angle instead of eyeballing manual drags. Use **`Bring to Front`** on every slide.
3. **Choose Motion Layer:** Apply a native 3D animation (`Turntable`, `Swing`, etc.) OR duplicate the slide (`Ctrl + D`), rotate/scale the model, and apply **`Transitions > Morph`** (`1.00–1.50 s`).
4. **Upgrade Flat 2D Shapes (Zero Blender):** Open **`Format Shape > Effects > 3-D Format`** — add `Top Bevel: Circle (6×4 pt)`, `Depth: 12–36 pt`, `Material: Plastic/Matte`, `Lighting: Three Point (30°–45°)`, and `3-D Rotation: Isometric Top Up`.

## Official Microsoft References

- [Get creative with 3D models](https://support.microsoft.com/office/get-creative-with-3d-models-b4923a10-f0ae-4ab6-b258-ba5e13d2a45d)
- [3D animation effects in PowerPoint](https://support.microsoft.com/office/3d-animation-effects-in-powerpoint-744319d6-5cfa-4ebf-8461-8d070bdaff96)

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** prefer `.glb` (Binary glTF 2.0) under `5–15 MB` for smooth 60 FPS embedded playback.
- **ALWAYS** click **`Animations > Add Animation`** when combining `Turntable` with a `Motion Path`.
- **ALWAYS** use **`3D Model Views`** presets when syncing multi-slide camera orbits.
- **ALWAYS** set **`Bring to Front`** on 3D models across every slide in a Morph sequence.
- **ALWAYS** apply `Transitions > Morph` on **both** slides of a 3D Flipping Card if navigating backward during Q&A.
- **ALWAYS** remove chart outlines (`No Outline`) after Paste Special > Ungroup for 3D staircase pie infographics.

### NEVER DO
- **NEVER** click directly inside the main Animations gallery to stack a second effect — it overwrites the first 3D animation.
- **NEVER** place a semi-transparent overlay rectangle in front of a 3D model — it dulls PBR shading and clips mid-rotation.
- **NEVER** Morph two *different* `.glb` model files together; PowerPoint only rotates the *same* 3D object across slides.
- **NEVER** rely on unoptimized `.fbx` files when `.glb` is available; some Office security updates restrict embedded `.fbx` behavior.
- **NEVER** stack multiple active heavy 3D models on a single slide transition — convert secondary silhouettes to static Pictures (`Ctrl + V > Picture`).

## Universal Language & Script Execution
- **Multilingual 3D coaching & copy:** Interview, guide 3D camera/bevel settings, and author 3D card front/back headlines natively in ANY language worldwide (LTR Latin/Cyrillic/Greek/Indic/Thai, RTL Arabic/Hebrew/Persian/Urdu, or CJK Chinese/Japanese/Korean).
- **RTL & directional 3D staging:** For RTL presentations, mirror editorial card flip layouts, pedestal step numbering (right-to-left progression), callout leader lines, and hero model offset (model on left, headline copy on right with `rtl="1"` and `algn="r"`). Never mirror embedded `.glb` geometry blindly if it carries brand marks or text labels.
- **Script-safe text on 3D extruded shapes:** Avoid heavy 3D bevels/extrusion on delicate thin-stroke cursive (Arabic/Urdu) or complex CJK glyphs—use crisp flat-faced or subtle shallow-bevel text sitting on a clean front layer so ligatures and strokes remain razor-sharp under Three-Point lighting. Never use `Morph: Characters` on cursive scripts.
- **Dual UI paths & locale formatting:** Reference canonical English PowerPoint commands (`3D Model Format > 3D Model Views`, `Format Shape > Effects > 3-D Format`) alongside localized Office menu names, and localize units (`pt`/`cm`/`in`) and numeric callouts to the user's region.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before inserting 3D models, beveling shapes, or authoring multi-slide 3D camera orbits, ask these **6 concise questions** in the user's language (offering recommended defaults):
1. **3D object & visual aesthetic:** Lightweight `.glb` product/stock 3D model, beveled isometric 2D shapes/pedestals, 3D flipping editorial photo cards, 3D glowing glass cylinders, or deep-space globe/orbit stage? *(Default: native beveled isometric shapes + clean studio lighting — zero external assets needed)*
2. **Color palette, material & lighting mood:** Studio light matte/plastic, brushed metallic corporate, warm editorial gallery, or dark stage? Share canvas, primary surface, and 1 focal accent HEX. *(Default: clean light studio canvas, Matte/Plastic material, Three-Point `30°–45°` lighting)*
3. **Target language, script direction & card text:** Language(s), LTR/RTL/CJK direction, front/back copy for any flipping cards, and font pairing? *(Default: user's prompt language with crisp flat-faced typography)*
4. **Exact 3D depth & camera specs:** Preset camera views (`Isometric Top Up`, front-right, top-down), bevel/depth (`6×4 pt` / `12–36 pt`), and object Z-order (always `Bring to Front` for `.glb`)? *(Default: `Top Bevel: Circle 6×4 pt`, `Depth: 18 pt`, `3D Model Views` presets)*
5. **Motion, rotation direction & return behavior:** Static depth, native 3D animation (`Arrive`/`Turntable`/`Swing`/`Jump & Turn`/`Leave`), continuous loop vs. one-shot click, Orbit Morph (`1.0–1.5 s`), clockwise vs. counter-clockwise spin, and **two-way return Morph** for Q&A? *(Default: `1.25 s` Morph between preset views + bidirectional return Morph on flip cards)*
6. **Hardware & file-size constraints:** Target Office version (365/2021/2019), max `.pptx` budget (`< 5–15 MB` `.glb` limit), and whether secondary models should be flattened to PNG? *(Default: Microsoft 365 Desktop, `< 10 MB` total asset cap)*

- **Fast-Track Skip Rule:** If the user says `"use recommended defaults"`, proceed immediately with native beveled 3D presets above.
- **Pre-Build Confirmation Brief:** Summarize 3D asset type, camera/bevel specs, material & lighting HEX palette, motion duration/direction/return behavior, and script direction in 4–6 concise lines before building.

## Anti-AI-Slop Craft & Verification Gate
- **Ban cheap 3D AI clichés:** Never drop dark-navy scenes bathed in garish neon-cyan/magenta wireframes, spinning low-contrast Chrome blobs, random stock `.glb` rockets unrelated to the topic, semi-transparent scrims slapped *over* 3D models (destroying PBR shading), or unreadable extruded text.
- **Post-build verification checks:** (1) `.glb` assets remain `< 5–15 MB` with crisp textures and zero restricted `.fbx` fallbacks; (2) Identical 3D object instance is Morph-paired across slides (`Bring to Front` on every slide, preset `3D Model Views` aligned); (3) Stacked effects use `Add Animation` (never overwritten); (4) Bidirectional `Morph` applied on both slides of flipping cards; (5) Smooth 60 FPS playback confirmed inside real PowerPoint Slide Show (`Shift+F5`).
- **Multi-skill handoff:** Combine with Morph choreography, OOXML `<a:scene3d>` automation, Glassmorphism, or the 22-slide showcase generator via [`../powerpoint-studio-orchestrator/SKILL.md`](../powerpoint-studio-orchestrator/SKILL.md).
