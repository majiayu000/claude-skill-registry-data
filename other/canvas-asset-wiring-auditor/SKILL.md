---
name: canvas-asset-wiring-auditor
description: Audit an OpenTV canvas before spending generation credits — verify missing reference images, dangling edges, model/mode compatibility, aspect ratio drift, duration totals, and media playability, then repair wiring safely.
---

# Canvas Asset Wiring & Pre-Flight Auditor (画布资产挂接与发射前巡检)

Inspect an existing OpenTV canvas and project folder to catch broken references, incompatible model modes, and duration mismatches **before** running paid generation or final FFmpeg stitching.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm` (**zero paid media generation**).
- Read-only inspection tools (`opentv_doctor`, `opentv_get_canvas`, `opentv_get_node`, `opentv_list_assets`, `opentv_list_models`, `opentv_inspect_media`) run immediately.
- Graph repairs (`opentv_import_asset`, `opentv_connect_nodes`, `opentv_disconnect_nodes`, `opentv_update_node`) only fix wiring/metadata after listing findings clearly; **never** invoke `opentv_run_node` or `opentv_run_workflow` in this skill.

## 2. Five-Point Pre-Flight Audit Protocol

Run the checks documented in `references/canvas-audit-checklist.md`:
1. **Asset & Reference Integrity**: Call `opentv_list_assets` and `opentv_get_canvas`. Flag any `image`/`video` node whose `inputAssets` reference a missing file, or any character mentioned in a prompt whose turnaround sheet is not connected or locked in `consistencyLock`.
2. **Edge & Handle Contract Check**:
   - `mode: 'first-last-frame'` must have 2 upstream images (with 2nd edge on `targetHandle: 'end_frame'` or ordered second).
   - `mode: 'lipsync'` (`veed/lipsync` / `sync/lipsync-v3`) must have BOTH an upstream `video` and an upstream `audio` node.
   - `mode: 'reference-to-video'` must use a Ref2V-capable model (`minimax/h3-fast/reference-to-video`, `alibaba/happywan/reference-to-video`, or `sand-ai/magi-2/reference-to-video`).
3. **Aspect Ratio & Resolution Parity**: Detect mixed `9:16` / `16:9` nodes feeding the same `editor` node.
4. **Duration & Branch Accounting**: Sum primary shot durations feeding `editor`, explicitly excluding A/B comparison sibling nodes not connected to `editor`.
5. **Existing Media Health**: Call `opentv_inspect_media` on completed `video`/`audio` nodes to catch corrupt or zero-duration files before `opentv_stitch_video`.

## 3. Audit Report Format

Present a concise status table grouped by severity:
- **Blocking Issues** (missing refs, invalid lipsync wiring, broken media files) with exact `nodeId`s.
- **Warnings** (aspect ratio mismatch, high-cost flagship model where `budget-10x` fits, unattached local files in `assets/`).
- **Proposed Fixes**: Exact wiring/update actions ready to apply (or already applied if user requested auto-repair).
