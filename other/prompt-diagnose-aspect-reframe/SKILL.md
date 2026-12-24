---
name: prompt-diagnose-aspect-reframe
description: Diagnose weak image/video node prompts for ambiguity or motion artifacts, and cleanly reframe compositions and node aspectRatio settings across 9:16, 16:9, and 1:1 without spending credits.
---

# Prompt Diagnosis & Aspect-Ratio Reframer (提示词诊断与画幅重构)

Improve hit-rate on first-try image and video runs by debugging prompt flaws and adapting framing cleanly when repurposing projects between vertical (`9:16`), widescreen (`16:9`), and square (`1:1`).

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm` (**zero generation cost**).
- Read target nodes with `opentv_get_canvas` / `opentv_get_node`.
- Deliver the diagnosis + side-by-side rewrite first; update node `prompt` and `aspectRatio` via `opentv_update_node` only when asked, and **never** run generation without separate confirmation.

## 2. Diagnosis Rubric

Inspect each prompt for 5 common AI video/image failure modes:
1. **Conflicting Camera Instructions**: Multiple contradictory moves in one 5s clip -> distill to one clear trajectory.
2. **Unanchored Subject Drift**: Missing concrete clothing/lighting invariants -> bind back to `project.entities` or `consistencyLock`.
3. **Still-Image Phrases Inside Video Prompts**: Static quality spam ("8k masterpiece trending on artstation") instead of temporal action -> replace with subject motion, physics, and camera velocity.
4. **Aspect-Ratio Framing Collision**:
   - `16:9 -> 9:16`: Convert wide two-shots into over-the-shoulder or staggered vertical depth; move primary eyes into the upper third (`comp-vertical-rule-thirds`) and leave the bottom 22% clear for subtitles.
   - `9:16 -> 16:9`: Expand environmental storytelling across horizontal thirds, establish leading lines, and re-specify left/right blocking.
   - `-> 1:1`: Center hero geometry with balanced breathing room for social feed crops.
5. **Preserve User Locks**: Never delete exact spoken dialogue, brand copy, or explicitly selected model IDs.

## 3. Deliverable Format

For each diagnosed node or prompt, output:
- **Root Causes Found** (max 4 bullet points).
- **Before vs. After Diff** (concise rewrite ready for `opentv_update_node`).
- **Updated Node Settings** (`aspectRatio`, `presets`, optional `negativePrompt`).
