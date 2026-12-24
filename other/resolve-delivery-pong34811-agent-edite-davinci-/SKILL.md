---
name: resolve-delivery
description: Delivery and rendering in the DaVinci Resolve MCP. Apply when preparing render jobs, validating settings, checking finished outputs, or planning deliverables in a running Resolve project. Routes to the current render schema and delivery guidance.
version: 0.3.4
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Delivery, Render, QC, Resolve]
---

# Resolve Delivery / Deliverable QC

Bridges delivery *craft* to this repo's *tools*.

- **Craft / specs** — the global `deliverables-knowledge`, `post-supervisor`, and

  `quality-control` / `qc-domain` skills (distributor specs, mastering, QC

  discipline). Use for *what the spec should be*, not tool mechanics.

- **Live tool mechanics** — `docs/kernels/render-deliver-kernel.md` (the `render`

  planning/validation boundary + Quick Export).

## Delivery targets (the short path)

Named render intents. `list_delivery_targets` → `prepare_delivery_job(target,

target_dir)`. Ask for `prores422hq_master`, `dnxhr_hqx_master`, `h264_1080p_web`,

or an alias (`youtube`, `tiktok`, `avid`, `stems`). One definition emits BOTH the

Resolve render settings and a matching `qc_spec`, so that
spec is what you check the finished file against — do not hand-write a second spec.

- Format/codec resolve against the **live** matrix. A target this machine or

  license cannot render fails with the available lists; it never silently

  substitutes. Use `check_availability: true` to see what this install supports.

- Image-sequence targets return `qc_spec: null` — the spec describes one
  file, a sequence is many. That is expected, not a gap.

- Bitrate is deliberately unset (Resolve has no bitrate key). Pin quality

  yourself via `settings` if a spec demands it.

- **Programme loudness is a separate projection.** A target names a standard via

  `overrides: {loudness_standard: "ebu_r128"}`; `resolve_delivery_target` then

  returns a `loudness_target` alongside `qc_spec`. Compare
  `loudness_target.target` with `media_analysis measure_loudness` on the render. `render(action='list_loudness_standards')` lists the

  five named contracts (`web`, `podcast`, `ebu_r128`, `atsc_a85`,

  `ott_dialogue_gated`) — cite one, never invent the numbers.

- No shipped target names a loudness standard by default: a ProRes master has no

  inherent programme loudness and a broadcast handoff depends on territory.

  A `loudness_note` tells you when none is pinned.

- **Dialogue-gated standards emit no gradeable `integrated`.** `measure_loudness`
  measures full-programme; grading a dialogue-gated figure against that means

  nothing. The number rides in `meta` for a properly gated meter and only true

  peak is asserted. This is deliberate, not a missing field.

Use the lower-level path below when you need something no target covers.

### Verify the output

- A completed render job alone does not prove that a usable file was written.
- Use `render.verify_output(job_id, expected_frames?, expected_duration_seconds?)`
  before deleting the render job. Read warnings and output probe data.
- A single-file verification does not cover every frame in an image sequence.
- `render.verify_output` does not grade loudness. Measure LUFS and true peak of the
  finished file with `media_analysis measure_loudness`.

## Live render essentials

- Discover then validate then apply: `probe_render_matrix` (formats/codecs/res) →

  `validate_render_settings` → `safe_set_render_settings` (dry-run capable) →

  `prepare_render_job` (adds a job, does **not** start it).

- Format AND codec accept display names or ids; both normalize against the live

  maps. A rejected pair is a hard error with the available codecs — it never

  queues a job in the previously set codec.

- Render lifecycle helpers require **temp output dirs by default**; real delivery

  paths need explicit lower-level actions.

- `GetRenderSettings` readback is version/page dependent — the kernel validates

  and applies through `SetRenderSettings` regardless.

- `safe_quick_export` forces `EnableUpload=False` and needs `allow_render=True`

  before it actually renders.

- If a Deliver-queue export hangs and no output was written, recover and verify the saved timeline by ID. For a local output, try `RenderWithQuickExport` using a discovered preset, an unused output stem, and `EnableUpload=False`. On Windows Studio 21.1.1.10, H.264 Master honored `ExportSubtitle=True, SubtitleFormat='BurnIn'` with a native subtitle track; check actual pixels on active cues rather than assuming burn-in. The call may return `Rendering` immediately; read `GetRenderWithQuickExportStatus()` until terminal (`Render Complete` on Windows Studio 21.1.1.10), then verify the actual container, both streams, frame count, picture and loudness. Restore the session only after the asynchronous export finishes.

- **Pin the base render state with `prepare_render_job(from_preset=...)`.**

  `SetRenderSettings` applies your keys *on top of* whatever the Deliver page is

  holding rather than replacing it, and a loaded preset carries more state than

  the keys you pass. An Audio Only preset plus an explicit `ExportVideo: true`

  has been measured to queue a job that reads back `IsExportVideo: true` and

  renders an mp4 with **no video stream** (issue #123). There is no way to detect

  this: the API documents neither `GetRenderSettings` nor

  `GetCurrentRenderPresetName`, so the inherited state cannot be read — only

  pinned. Verify the OUTPUT, not the job: ffprobe for a `codec_type=video`

  stream. A long timeline that "renders" in seconds is the tell.

- **Three render keys are 21.0.4+**: `UseFullExtents`, `AddFrameHandles`,

  `DataBurnIn` (issue #131). `SetRenderSettings` ignores unknown keys **silently**,

  so on an older build these are dropped with no signal rather than refused —

  which is exactly the failure mode that produces a deliverable missing handles

  nobody notices until the conform. Check `resolve_control check_version_support`

  before offering them, and note `AddFrameHandles` is also ignored when full

  extents is enabled, so it can do nothing for two different reasons.

## Gotchas

- Read refusals rather than retrying blindly. `render.verify_output` checks the actual output file, probe data, duration, frame range, and warnings. Use FFprobe separately for additional media measurements.

- Deliverable gates never auto-clear; surface the per-field verdict to a human.

- A render that fails at 0% ("Failed to render background job.") can leave the
  background helper holding the target file. Every retry under the same
  `CustomName` then fails too. Check
  `%APPDATA%/Blackmagic Design/DaVinci Resolve/Support/logs/HelperDebug.txt`
  for "Existing file can not be removed", and retry under a NEW name
  (Bunny Girl ep4, 21.1.0.17, 2026-11-01). A single 0% failure right after
  copying a new asset into Google Drive usually passes on a plain retry.

- Stopping a render loop: kill the loop, then call `StopRendering()` and check
  for a partial MP4, which a skip-if-exists loop would otherwise accept as done.
  Delete the partial file. On KT404 Highlights (21.1.0.17, 2026-11-04) the next
  script after `StopRendering()` hung and Resolve stopped responding (MCP
  `get_version` timed out). `resolve_recover.py` fixed it; work saved earlier
  was intact. A render loop should only skip outputs whose QC (frame count ==
  timeline) passed, not just any output that exists.

- Repeated 0% failures ("Failed to render background job.") that persist even
  under new output names, with renders ~6x slower than usual. If
  `davinci_resolve.log` shows `BgTranscribeManager: Helper disconnected, failed
  to transcribe job`, the background helper is crashing during a transcription
  job and taking the render with it. Fix: MCP `resolve_control
  disable_background_tasks_for_current_session` (session only; reset on
  restart), then render again (KT404 Highlights, 21.1.0.17, 2026-11-04).

### Background queue stalls with native Fusion graphics

When `StartRendering` returns true but the job stays `Ready for background
render`, do not treat it as running. If status reads time out, use the bounded
recovery workflow and re-verify the saved timeline before another render. Try
`resolve_control disable_background_tasks_for_current_session`, then a new
output name with a pinned `H.264 Master` preset and the live `H264` codec.
This combination completed a native-Fusion full render on Studio 21.1.0.17;
it does not establish whether the encoder or the background helper caused the
earlier stall. Require Complete, full-frame-count/output QC and protected-track
readback after recovery and rendering.

Allow enough time for a progressing native-Fusion render: a four-minute wall
limit can cancel valid work before completion. Record agent-requested stops as
Cancelled, not as render failures, and wait for Resolve to settle before saving
or restoring session state.

## Batch final export (p2 pattern)

`scripts/p2_export_final.py` is the verified loop for exporting many timelines: dry-run by default, `--apply` to render. **Render clip by clip: `--chunk N` (default 1)** prepares, queues, renders and verifies N clips, then writes `jobs.json`/`done.jsonl` before the next chunk, so a crash costs at most one chunk and a rerun resumes. Before every chunk `ensure_alive()` checks that Resolve still answers and that the render folder is still mounted; if either is gone it reopens Resolve through `resolve_recover.py` (which also restarts Google Drive when the project library path disappears) and continues rather than aborting. It calls `LoadRenderPreset("H.264 Master")` before every job and overrides only frame range, `TargetDir` and `CustomName`; it starts only the jobs it creates (the project queue holds old jobs). Vertical (`_9x16`) timelines are duplicated to `<name>__cover_tmp`, the matching `<name>.jpg` is laid on a new top video track for the first frames (nothing shifts), the copy is rendered then deleted; originals are never modified. `<name>_150s` variants (from `p2_trim_tail_150s.py`) replace their original in the output name. After render, verify Complete status, nonempty output and ffprobe video+audio; loudness comes from `p2_loudnorm_worker*.py` (I=-14, TP=-1.5). Export a verified `.drp` first (`backup_drp.py`). `AddRenderJob`/`SetRenderSettings`/`LoadRenderPreset` retry on a falsy answer, and the p2-only bad-GIF tail trim warns instead of aborting the batch.

## Source-media safety (AGENTS.md)

The shared [acceptance workflow](../../docs/EDIT-WORKFLOW.md) and
`scripts/edit_workflow.py` reconcile reviewer claims, required lanes and evidence
hashes. Missing checks remain unverified. A passed gate does not independently
verify evidence content, live timeline freshness, render status or audiovisual
quality; provide those actual checks from the tools above.

Render probes may render derivatives of *synthetic* fixtures, never user source

media. `media.rename_plan` refuses camera originals by design — do not override

without explicit approval. Preserve the camera-original-to-delivery chain.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
