---
name: opentv-director
description: Use when a coding agent operates an OpenTV project folder or OpenTV MCP server to plan, build, wire, run, and stitch an infinite-canvas AI video workflow from natural language.
---

# OpenTV Director Skill

Operate an OpenTV local-first video studio project from natural language using the OpenTV Headless MCP tools (Stdio `~/.opentv/run-mcp.mjs` / `npm run mcp` or Streamable HTTP `/mcp`) and/or direct local project folder inspection.

## 1. Local Project Structure

Every OpenTV project lives in a self-contained directory (default `~/OpenTVProjects/<projectId>`, or any folder linked via "连接本地文件夹"):

```text
<projectRoot>/
├── project.json                  # ProjectMetadata (id, name, kind, aspectRatio, entities[], activeCanvasId, canvases[], totalCostUsd)
├── canvases/
│   ├── canvas-1.canvas.json      # CanvasDocument (nodes[], edges[], consistencyLock, viewport)
│   └── canvas-2.canvas.json
├── assets/
│   ├── characters/               # Character reference sheets & turnarounds
│   ├── images/                   # Generated/uploaded keyframes & comic panels
│   ├── videos/                   # Generated shot clips & final stitched MP4s (+ .srt)
│   ├── audio/                    # TTS dialogue, SFX, BGM stems
│   └── scripts/                  # Scripts, shotlists, SRT subtitles
└── sessions/
    └── <sessionId>.json          # AgentSession history
```

OpenTV watches the project directory with `fs.watch` and emits SSE `canvas:updated` / `assets:updated` events, so external edits or MCP calls sync live to the UI.

## 2. Headless MCP Tools

### Environment Doctor, Project & Canvas Management
- `opentv_doctor` — Inspect workspace readiness, live Studio runtime, FFmpeg/FFprobe availability, and configured providers (redacted).
- `opentv_account_login` — Start or resume OpenDesign sign-in on request. Show the browser link to the user.
- `opentv_account_status` — Check sign-in, API key mode and pending confirmation. Never ask the user for credentials.
- `opentv_list_projects` — List all local/linked projects.
- `opentv_create_project` — Create a new project (`name`, `kind`: `'short-drama' | 'comic-drama' | 'video' | 'custom'`, `aspectRatio`: `'9:16' | '16:9' | '1:1' | '4:3' | '3:4'`, optional `rootDir`).
- `opentv_open_project` — Open a project by `projectId` or bind an existing folder by `rootDir`.
- `opentv_export_project` — Export project as portable `.opentv.zip`.
- `opentv_list_templates` — List built-in and user-saved `WorkflowTemplate`s (`short-drama`, `comic-drama`, `lipsync`, `commercial`, `custom`).
- `opentv_instantiate_template` — Create a new project or a new canvas tab inside an existing project from a `templateId`.
- `opentv_list_canvases` — List canvases in a project.
- `opentv_create_canvas` — Create a new canvas tab (`projectId`, `name`).
- `opentv_get_canvas` — Inspect full `CanvasDocument` (`nodes`, `edges`, `consistencyLock`, `viewport`, `canvasRevision`).
- `opentv_get_node` — Inspect one node in full detail (prompt, params, input/output assets, `takeHistory`, `activeTakeIndex`, connected edges) without pulling the whole canvas.

### Entity Extraction, Local Assets & Graph Authoring
- `opentv_import_asset` — Import a local image/video/audio/script file into `assets/` in one step (or reference an existing `assetRelativePath`) and optionally attach to a node or spawn a pre-populated media node.
- `opentv_extract_entities` — Extract `StoryEntity[]` (`character` with assigned `voiceId`, `scene`, `prop`) from a script/text prompt or node, persist into `project.entities`, and optionally spawn Character Turnaround Sheet (`角色三视图`) nodes.
- `opentv_add_node` — Add one node (`text`, `script`, `director`, `image`, `video`, `audio`, `editor`) with position and `data` (`label`, `prompt`, `model`, `mode`, `aspectRatio`, `durationSec`, `voiceId`, `speakerVoice`, `audioTrackKind`, `presets`, etc.).
- `opentv_update_node` — Update node `data`, `position`, or `activeTakeIndex` (with optional `expectedRevision`).
- `opentv_delete_node` — Remove a node and its attached edges.
- `opentv_connect_nodes` — Wire `source` -> `target` (`sourceHandle`, `targetHandle`, `label`).
- `opentv_disconnect_nodes` — Remove an edge by `edgeId` or `(source, target)`.
- `opentv_batch_build_workflow` — Atomically create multiple nodes and edges in one call (preferred when laying out a full multi-shot DAG or A/B model comparison branch!).

### Execution, Job Tracking, Model Contracts & Media Verification
- `opentv_run_node` — Execute a single node (`nodeId`). Each successful run appends a `NodeTake` to `data.takeHistory` and updates `activeTakeIndex`.
- `opentv_run_workflow` — Supply non-empty, unique `nodeIds` for the intended nodes. Send `all: true` alone only with explicit whole-canvas authorization. Never infer authorization from a selection.
- `opentv_get_job` — Read live status, progress, cost, and error details of a `WorkflowJob` by `jobId`.
- `opentv_list_jobs` — List active and recent `WorkflowJob`s across the workspace or for one `projectId`.
- `opentv_cancel_job` — Abort an in-flight `WorkflowJob` (`jobId`) via `AbortController`.
- `opentv_list_models` — Query models across OpenDesign, AtlasCloud, and configured BYOK providers with real credential-checked `available` / `unavailableReason`, pricing, `costTier`, capability filters, and `inputContract` parameter specs. Always check `available: true` before selecting a model ID.
- `opentv_list_assets` — List assets in a project (`kind`, `category`).
- `opentv_inspect_media` — Validate local video/audio/image outputs (by `relativePath`, `nodeId`, or `filePath`) via FFprobe for playability, duration, resolution, FPS, and codecs.
- `opentv_stitch_video` — Deterministic FFmpeg stitch of video clips + multi-track audio (`voiceover`, `bgm`, `sfx`) + optional SRT subtitles (`subtitlesSrt`) into `final.mp4`.

## 3. MCP Resources

- `opentv://skills/director` — This director playbook.
- `opentv://skills/short-drama` — 9:16 vertical short drama production guide.
- `opentv://skills/comic-drama` — Motion comic (漫剧) production guide.
- `opentv://project/current/canvas` — Live snapshot of the most recently opened/active project and canvas JSON.

## 4. Standard Director Workflow

1. **Check Available Channel & Models First (Critical)**:
   - Call `opentv_list_models` before choosing any `model` ID and **only select models with `available: true`** (unconfigured BYOK models such as keyless AtlasCloud presets are marked `available: false` with `unavailableReason`).
   - **OpenDesign account (no BYOK keys)**: prefer `opendesign:*` models listed as `available: true` (e.g. `opendesign:nano-banana-3`, `opendesign:happywan`, `opendesign:magi-2`), or **omit `model`** in `opentv_add_node` / `opentv_batch_build_workflow` so OpenTV automatically binds the signed-in OpenDesign channel and best compatible model per modality/mode. Do NOT hardcode unconfigured AtlasCloud model IDs.
   - **AtlasCloud / BYOK configured (`available: true`)**: you may explicitly pick `budget-10x` BYOK models (`minimax/h3-developer`, `alibaba/happywan`, `google/nano-banana-3`, etc.).
   - For realistic faces, check the video model's portrait restrictions before producing images. Review the actual frames connected to the video node. An edited frame can lose the original's eligibility. A candidate is unverified. In automatic mode choose a compatible route preserving references and budget. Confirm alternatives before changing a pinned model. Verify a representative planned shot before batching.
2. **Bootstrap from Template or Scratch**: Call `opentv_list_templates` to check if a built-in workflow template fits (`opentv_instantiate_template`), or call `opentv_create_project`.
3. **Extract Entities & Lock Consistency**: Call `opentv_extract_entities` on the story premise/script to register recurring `StoryEntity` records (`character`, `scene`, `prop`) and character reference nodes. Choose each character's `voiceId` from the selected speech model's `inputContract.capabilities.voices` in `opentv_list_models`, or omit it for the default. Recheck the ID when changing models. Gemini voices such as `Zephyr` are specific to Gemini. Set `canvas.consistencyLock` (`locked: true`, `characterIds`, `stylePrompt`) so every downstream `image`/`video` run automatically receives character identity prompts + reference images.
4. **Design a Clean DAG Layout**:
   - Column 0 (`x: 80`): `text` premise / character bible + `script` or `director` node.
   - Column 1 (`x: 440`): Character turnaround sheet `image` node(s) (`role: 'character'`).
   - Column 2 (`x: 820`): Per-shot keyframe `image` nodes (`y: shotIndex * 260`), plus optional `upscale` (BYOK `atlascloud/image-upscaler` when available) or A/B compare sibling nodes.
   - Column 3 (`x: 1220`): Per-shot `video` nodes using `available: true` models from `opentv_list_models` (e.g. `opendesign:happywan` / `opendesign:magi-2` on OpenDesign, or `minimax/h3-developer/image-to-video` / `alibaba/happywan/image-to-video` / `veed/lipsync` when AtlasCloud BYOK is available), or omit `model` for automatic channel binding.
   - Column 4 (`x: 1620`): Multi-speaker `audio` nodes (`audioTrackKind: 'voiceover'` with per-character `voiceId`, `audioTrackKind: 'bgm'`, `audioTrackKind: 'sfx'`) using `available: true` audio models or omitted `model`.
   - Column 5 (`x: 2020`): `editor` node receiving all shot `video` + `audio` edges and optional SRT subtitles.
5. **A/B Branching & Take History**:
   - To compare two `available: true` video models (e.g. `opendesign:happywan` vs `opendesign:magi-2`, or BYOK `minimax/h3-developer` vs `alibaba/happywan`) on the same keyframe, connect both `video` nodes from the same `image` node in `opentv_batch_build_workflow`.
   - Re-running a node keeps prior outputs in `data.takeHistory` (`v1 / v2`) so nothing is lost.
6. **Execute, Stitch with SRT & Report Cost**
   - For an uncertain outcome, check `opentv_get_job` and the node output. If still unknown, stop and request verification before a manual retry.
   - Run via `opentv_run_workflow` (or `opentv_cancel_job` if aborting a slow run) and stitch with `opentv_stitch_video` including `subtitlesSrt` when dialogue exists.
   - Summarize actual cost against the flagship benchmark (`bytedance/seedance-2.5`, $0.125/s) when using BYOK models.

## 5. Edge Wiring & Mode Rules (`WorkflowExecutor`)

- `text` / `script` -> `image` | `video` | `audio` | `director`: supplies prompt / script / dialogue context.
- `image` -> `image`: supplies reference image(s) for `google/nano-banana-3/edit` (`multi_ref_i2i`) or `atlascloud/image-upscaler` (`mode: 'upscale'`).
- `image` -> `video`:
  - Default (`image-to-video`): 1st connected image becomes `firstFramePath`.
  - `mode: 'first-last-frame'` / `'first_last_frame'`: 1st image -> `firstFramePath`, 2nd image (or `targetHandle: 'end_frame'`) -> `lastFramePath` (`black-forest-labs/flux-3/first-last-frame-to-video` or `alibaba/happywan/image-to-video`).
  - `mode: 'reference-to-video'` / `'reference_to_video'`: all connected images -> `referenceImagePaths` (`minimax/h3-fast/reference-to-video`, `alibaba/happywan/reference-to-video`, `sand-ai/magi-2/reference-to-video`).
- `video` + `audio` -> `video`:
  - `mode: 'lipsync'`: upstream video + audio -> `veed/lipsync` / `sync/lipsync-v3`.
  - `mode: 'upscale'`: upstream video -> `atlascloud/video-upscaler`.
  - `mode: 'extend'`: upstream video -> `alibaba/happywan/video-extend` / `alibaba/wan-2.5/video-extend`.
- `video` + `audio` -> `editor`: clips sorted by `(y, x)`; `voiceover` tracks aligned sequentially, `bgm` ducked at `0.25` & looped, `sfx` overlaid at shot offsets, plus `.srt` soft-sub muxing.
