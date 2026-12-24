---
name: storyboard-script-breakdown
description: Break a script, synopsis, or novel excerpt into three auditable tables (Global Bible, Rhythm & Runtime Budget, Shot-by-Shot Script) with verified duration math, then optionally populate OpenTV canvas script/shot nodes after user confirmation.
---

# Storyboard Script Breakdown & Runtime Audit (影视分镜脚本拆解)

Convert a narrative script or treatment into a production-ready three-table storyboard blueprint where total shot durations match the target runtime exactly.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm`.
- Default behavior is **document-only delivery** (zero canvas mutation, zero generation cost).
- Only when the user confirms writing to canvas, create/update `script`, `director`, `image`, `video`, and `audio` placeholder nodes using `opentv_extract_entities` and `opentv_batch_build_workflow`.
- **Never** run `opentv_run_node` or `opentv_run_workflow` in this skill without explicit separate confirmation.

## 2. Three Mandatory Deliverables

Follow `references/storyboard-rubric.md` strictly:
1. **Table 1 — Global Bible & Retention Locks**:
   - Aspect ratio, target total duration (seconds), visual style/palette (`style-*`, `palette-*`), and recurring `StoryEntity` list (characters + assigned TTS `voiceId`, locations, hero props).
   - Explicitly preserve any dialogue, model choices, or reference assets already specified by the user; flag conflicts rather than silently rewriting them.
2. **Table 2 — Act Rhythm & Runtime Audit**:
   - Group shots into beats/acts (`Hook`, `Escalation`, `Turn`, `Climax`, `Cliffhanger`).
   - Compute `sum(shot.durationSec)` per act AND across the full cut (excluding A/B alternates so runtime is never double-counted). Verify `computedTotalSec === targetDurationSec` (or report the exact delta in seconds).
3. **Table 3 — Shot-by-Shot Production Script**:
   - One row per shot: `Shot #`, `Beat`, `Duration (s)`, `Scale & Camera`, `Characters / Refs`, `Keyframe Prompt`, `Motion Prompt`, `Exact Dialogue / VO`, `SFX / BGM Cue`, `Suggested Model`.

## 3. Optional Canvas Materialization

When the user asks to place the breakdown onto the canvas:
1. Call `opentv_get_canvas` to inspect existing nodes and preserve user work.
2. Call `opentv_extract_entities` to persist `StoryEntity` records into `project.entities`.
3. Call `opentv_batch_build_workflow` to place clean columns (`script` -> `image` keyframes -> `video` clips -> `audio` stems -> `editor`), leaving every media node in `idle` state.
4. Report node IDs, total estimated generation cost (using `minimax/h3-developer/image-to-video` or `alibaba/happywan/image-to-video`), and pause for confirmation.
