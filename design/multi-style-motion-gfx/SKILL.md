---
name: multi-style-motion-gfx
description: >-
  Compose dynamic multi-style motion-graphic scenes across editorial data visuals,
  hand-drawn sketch/notebook diagrams, 2.5D torn-paper cutouts (with optional AI
  image cutouts), and software-projected 3D blocks on one deterministic timeline.
  Use when designing non-character beats or blending multiple styles in one video.
---

# Multi-Style Motion Graphics

Eliminate single-theme fatigue by mixing 4 distinct visual registers cleanly alongside `character-acting-2d`, all anchored to one shared `palette` in `beats.json`. Read [references/style-recipes.md](references/style-recipes.md) for composition patterns and optional image cutout integration.

## Style Primitives (`engine/core/styles.js`)

1. **`editorial-motion` (Proof, Stats, UI, Contrast):**
   - `drawEditorialBackdrop()` with slow moving gridlines + subtle accent orb.
   - `drawDocumentaryStage()` + `drawDocumentaryLowerThird()` for cinema letterbox framing, date stamps, and documentary callouts.
   - `drawAnimatedSplineChart()` for draw-on metrics with glowing tip + badge.
   - `drawHighlightedHeadline()` for tactile highlighter-sweep emphasis (1-4 words max, never bullet paragraphs).
2. **`sketch-notebook` (Clarity & Mechanism Breakdown):**
   - `drawNotebookBackdrop()` + `drawSketchNode()` + `drawRoughArrow()` + `drawRoughEllipse()`.
   - Stagger `progress` sequentially (`0.0 -> 0.55 -> 1.1s`) paired with `pencil` SFX so concepts visually assemble in sync with the narrator.
3. **`collage-25d` (Editorial Story, History, Rich Cutouts):**
   - `drawCollageBackdrop()` (halftone pattern) + `drawTornPaperCard()` (jagged edges, realistic drop shadow, masking tape).
   - Supports optional raster cutouts (`timeline.assets`) created via Antigravity's `image-generator` or `flow-generate` (`nano-banana-pro`) placed at varied parallax depths (`camRig.applyParallax(ctx, cam, depth)`).
4. **`spatial-3d` (Architecture, Scale, Climax Payoff):**
   - `drawBox3D()` + `project3D()` render crisp depth-sorted 3D stacks, exploded layers, and rotating spatial metaphors with zero WebGL driver instability.

## Blending Rules
- **Match-Cut Transitions (`transitions.js`):** Use `paper_tear` into `sketch-notebook` / `collage-25d`, `shutter_split` into `editorial-motion`, `zoom_through` into `spatial-3d`, and `whip_pan` / `iris_wipe` back into `character-acting`.
- **Visual Restraint:** Keep chrome/cards to minimum necessary contrast; lead with scale, whitespace, and staggered spring choreography (`stagger(localT, idx)`).
