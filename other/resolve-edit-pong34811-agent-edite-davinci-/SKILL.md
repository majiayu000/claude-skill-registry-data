---
name: resolve-edit
description: Editing, cutting, trimming, pacing, and timeline restructuring in the DaVinci Resolve MCP. Apply when duplicating or moving clips, copying ranges, building variants, tightening a cut, editing selects, or making a changelist in a running Resolve project. Routes to current edit tools and project craft guidance.
version: 0.3.2
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Editing, Timeline, Resolve]
---

# Resolve Timeline Edit

## Approved reference video styling via Python

For "เขียน Python script ใช้สไตล์ GIF/Video" or an explicitly approved
reference-clip fallback, use `scripts/apply_video_style.py`; read
`docs/guides/video-style-script.md` first. Capture the reference's exposed video
properties to JSON, dry-run exact project/timeline/target IDs, then apply only
with an approved backup directory. Require per-property and protected-content
readback, successful save, and a repeat no-op dry run.

This is not a native named Video Preset loader. Do not invent LoadVideoPreset,
label captured values as a loaded `vdo`, substitute `short`, or patch SQL without
separate approval. Preserve source/media/timing/audio/subtitles; visually check
every different GIF raster after applying the same numeric style.

Bridges editorial *craft* to this repo's *tools*. Open the right manual; don't

re-derive it here.

- **Craft / story** — `docs/guides/editorial-decision-guide.md`. The global

  `editor` / `assistant-editor` skills add editorial philosophy and cutting-room

  practice; use them for *why to cut*, not tool mechanics.

- **Live tool mechanics** — `docs/kernels/timeline-edit-kernel.md` (the `timeline`

  edit-kernel boundary: duplicate/copy/move, range ops, item-state copy).

## Live MCP route

Use `timeline`, `timeline_item`, `edit_engine`, and `timeline_markers` for supported actions on the open project. For offline decision-list planning, use `scripts/edit_workflow.py` as documented; it does not apply edits.

### Subtitle Track Editing & Conform QC

- **DRT Focus Track Injection**: When live generator insertion risks track-targeting or ripple bugs on complex timelines, export the timeline to DRT (`Timeline.Export(path, resolve.EXPORT_DRT, resolve.EXPORT_NONE)`), parse and inject the dedicated track via `scripts/drt_focus_track.py`, and import back into the Media Pool (`MediaPool.ImportTimelineFromFile(path)`). For many ranges on one track, or to rebuild clips whose heads were extended, use `scripts/drt_rebuild_focus_track.py`.
- **Conform QC Suite**: The upstream server's conform-qc vendor suite provides synthetic edit fixtures and automated golden comparison for multi-track timeline integrity.


## What this build cannot do (check before you offer it)

The scripting API changes per **patch** release, so "Resolve 21" is not a usable

label. Read `resolve_control get_version` → `build.unavailable_on_this_build`

before offering a gated surface; `check_version_support` asks about one named

symbol. Gated in *this* domain:

| Surface | Needs | If absent |
|---|---|---|
| `Timeline.GetSelectedClips` | 21.0.4 | No selection readback. Identify clips by track/index or id instead — this repo's selection helper duck-probes three names, so it degrades to "no selection" rather than erroring |
| `TimelineItem.SetName` | 20.2 | Clip names are read-only from a script |

An empty `unavailable_on_this_build` means **nothing recorded is missing**, not

that everything exists — most of the API has never been version-bisected. A

symbol with no gate returns `unknown`, which means probe it. Probe with

`name in dir(obj)`, never bare `hasattr`: on a Resolve object `hasattr` returns

`True` for every name, real or invented, so it can only say yes.

Treat an absent method as a finding on the measured build, not a promise about
future releases. Resolve 21.1 adds native speed, fades and transition creation;
see `docs/guides/resolve211-agent-guide.md` for routing and evidence limits.

## Live edit-kernel essentials

- Duplicate/relocate: `duplicate_clips` (modes `same_time`/`offset`/

  `at_playhead`/`track_above`/`after_source`/`next_gap`), `copy_clips` (alias),

  `move_clips` (duplicate-then-delete). `include_linked=True` carries linked audio.

- Ranges: `copy_range`, `duplicate_range`, `overwrite_range`, `lift_range`.

  **No public razor/split** — partial overlaps in `lift_range` are blocked unless

  `allow_partial_item_delete=True` (whole-item delete, not a trim).

- Item state copy: `copy_properties` (transform/crop/composite/audio/retime/

  markers/flags/grades/takes/keyframes …); scope with a group list.

- **Reading the user's selection is best-effort and version-dependent.** The

  selection helper duck-probes three method names; the documented one,

  `Timeline.GetSelectedClips`, is **21.0.4+** (issue #131), so on older builds

  selection resolves by luck or not at all. Never build a destructive operation

  on "the selected clips" without reading back what you actually got — an empty

  or partial selection is indistinguishable from a small one.

- **Speed and retime quality are separate.** On Resolve 21.1+, inspect
  `timeline_item set_speed` / native `TimelineItem.SetSpeed`; fades use
  `set_fades` / `SetFades`. Read `docs/reference/resolve211-speed-fades.md`
  before writing: ripple, reverse, freeze, pitch and keyframe behavior have
  narrower evidence than the documented options. Legacy `set_retime` controls
  quality (`RetimeProcess`, `MotionEstimation`), not percentage speed. On older
  builds check the version gate instead of guessing `SetProperty` speed keys.
  Native constant-speed support does not establish arbitrary speed-ramp support.

- **Routing to the UI is where issue #132 actually went wrong — and it was not

  a tool lie.** Having been told to hand off, the assistant improvised the

  handoff: it sent the user hunting for a dropdown "in the lower left of the

  clip" and never mentioned the keyframe tray. That direction came from nowhere

  in this repo. **This repo verifies API behavior, not UI geography, and has no

  mechanism to version-guard a UI claim** — Resolve's controls move between

  builds, pages and layouts, and every ledger entry here is stamped with the

  build it was measured on precisely because unstamped claims rot. So:

  **never improvise UI geography.** Say *what* the user needs to do ("set the

  clip's speed / build the speed ramp in Resolve's own retime controls") and say

  plainly that you cannot see their screen. Do **not** invent where a control

  sits, what it looks like, which corner of a clip to click, or a menu path or

  keyboard shortcut recalled from general knowledge — an invented location costs

  the user more than "I don't know where it is on your build" ever does, and it

  reads as authoritative because everything else you told them was measured.

  **The line is improvised vs. written down here.** A UI pointer that already

  exists in these skills (e.g. the playback-frame-rate path in

  `resolve-rough-cut`) was authored and reviewed deliberately — use it verbatim.

  If no pointer exists, that is not an invitation to supply one: name the

  operation and point at Blackmagic's manual for their build. The same rule

  covers every other "do it in the UI" handoff in these skills.

- `edit_engine` drives higher-level selects/tighten/swap flows

  (plan → confirm → execute); tighten variants can carry audio via `keep_ranges`

  mirror / `include_audio`. For a full dead-air pass over **one long single-take

  recording** — transcribe → plan → review → execute, with the source/record

  coordinate trap spelled out — use the `resolve-tighten-recording` skill.

## Show the gaps before cutting them (`edit_engine`)

- **`plan_dead_space_markers(timeline_name?, tightness?)`** — the review gate.

  Same calibrated detection as `plan_silence_ripple`, but it proposes **markers**

  instead of assembling a variant, so a human sees every gap before agreeing to

  lose it. **Use this whenever the ask is "mark the dead space so I can review

  and approve"** — that is a request for this verb, not for a tighten. Red =

  confident, Yellow = the gate only just cleared its separation floor. Nothing

  is written; pair the marker specs with `timeline_markers`.

- **`tightness`** on the dead-space planner: `generous` (default) | `balanced` |

  `tight`. Default is deliberately the loosest. A first assembly is supposed to

  be long — trimming a generous cut is fast and visible, while recovering

  material the machine already discarded is slow and invisible. Move to `tight`

  only when the editor asks for it.

- Guard bands are floored regardless of tightness: a removed gap always leaves

  frames before it (the outgoing word's decay) and after it (the incoming word's

  attack). `tight` removes *more gaps*, never *more speech*.

## Word-level editing and spoken search (`edit_engine`)

Silence-driven tightening cannot remove an audible "um" mid-phrase or a

stammered restart. These work on the words instead and are complementary to

`plan_silence_ripple`, not a replacement.

- **`plan_transcript_tighten(clip_ref)`** — fillers, false starts and long

  pauses, at word boundaries. Emits the same `keep_ranges` shape the variant

  assembler already takes, and **every removal states its reason**, so the plan

  can be argued with rather than only accepted. False starts are a flagged

  heuristic: tight repeats only, so "no, no, no" as emphasis survives.

- **`search_spoken_content(query, mode)`** — phrase / all_words / regex across

  every transcribed clip, returning timestamped hits with context plus

  `selects` (in/out with handles). A *lexical* axis; `find_similar` is the

  semantic-visual one. Use both — a shoot should be searchable either way.

  Deterministic order (clip name, then time), so an identical search gives an

  identical selects list.

- Needs `transcript_words`: run transcription, then strata backfill. Both

  actions say so rather than returning an empty plan.

## Trimming a timeline tail (no MCP trim setter)

No MCP action trims a timeline item's source range or razors. `scripts/p2_trim_tail_150s.py <index> [--apply] [--seconds 150]` makes a `<name>_150s` copy via DuplicateTimeline + DeleteClips + AppendToTimeline with a reduced `endFrame`: items past the cut are deleted, subtitle cues starting at/after or straddling the cut are deleted (not re-timed), originals untouched. Same pattern as `p2_trim_bad_gif_tail.py`.

## Source-media safety (AGENTS.md)

For an offline decision-list contract with source/record FPS, cut rationale,
and frame-bound checks, use `scripts/edit_workflow.py` as described in
[the shared edit workflow](../../docs/EDIT-WORKFLOW.md). The v1 contract
uses half-open source ranges at normal speed; it is not an apply tool.

Edit operations reference existing Media Pool items — they never transcode,

render, proxy, or create derivatives of source media. Keep it that way. Treat

generated probe reports as local scratch artifacts, not committed files.

## Pitfalls

- MCP `timeline.duplicate_clips` (v4.19.3) on a 24 fps timeline with 60 fps media copied 310 of 775 frames (it read timeline frames as source frames) yet reported `duplicate_verified: true`. Place the copy with `media_pool.append_to_timeline` and explicit SOURCE frames (`end_frame` = V1 `GetSourceEndFrame()+1` gave an exact match), then compare start/end with V1 yourself. Also `timeline.duplicate` and the first destructive call on a timeline each add a `<name>_archived_v01` timeline to the project: delete the ones you created when done (Armigon 2026-10, 2026-11-11).

- **AppendToTimeline endFrame is exclusive on 60 fps timelines.** Passing
  `endFrame = sourceStart + duration - 1` produces one frame less than
  requested. Pass `endFrame = sourceStart + duration` (exclusive source end)
  and read back the placed range before batching. Applies to MP4/MOV video
  and MP3 audio on Resolve 21.1.0.17.
- **Activate the target timeline before comparing track enable/lock state.**
  An inactive timeline's track inventory can differ from the active one;
  the inventory matches its immutable baseline only after activation. Read
  `Timeline.GetCurrentTimecode()` only after `SetCurrentTimeline`.
- **AppendToTimeline does not overlap on a single track.** Two clips whose
  trimmed ranges overlap on the same track push the later one to the
  earlier one's end. Keep SFX/GIF placements at least their trimmed length
  apart, or use a separate track.
- **Imported HyperFrames graphics on a 60 fps timeline need end-frame
  verification.** Read back every placed range before batching; do not
  assume the requested end frame matches the placed end frame.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
