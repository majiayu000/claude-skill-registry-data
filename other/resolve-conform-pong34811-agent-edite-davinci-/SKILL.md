---
name: resolve-conform
description: Conforming, relinking, and finishing prep in the DaVinci Resolve MCP. Apply when importing or relinking editorial, checking a conform, repairing subclips, building bounded relink plans, or reviewing a timeline in a running Resolve project. Routes to live conform tools and project craft guidance.
version: 0.3.1
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Conform, Relink, Resolve]
---

# Resolve Conform / Interchange

Bridges online-editing / finishing *craft* to this repo's *tools*.

- **Craft / finishing** — the global `online-editor` skill (conform, relink,

  finishing philosophy in Resolve and Flame). Use for *how a finishing editor

  thinks*, not tool mechanics.

- **Live tool mechanics** — `docs/kernels/timeline-conform-interchange-kernel.md`

  (the `timeline` conform/interchange boundary).

## No Resolve? The work does not have to stop

`timeline author_offline` writes an importable timeline (`drt` / `otio` / `edl`) from a

file-path clip plan without any connection, and every not-connected error now carries an

`offline_alternative` block pointing at it.

Say plainly what happened: the live operation failed and a file was written — the

timeline is not in a project until someone imports it. Read the warnings back too.

`media_tc_origin_assumed` is the one that matters: OTIO source frames are

timecode-absolute, and an event without `media_start_tc_frame` imports as an *empty*

timeline with no error at all.

Default to `drt` (Resolve-native, project version 17 / Resolve 21.0 — for older builds
author `otio` or `edl`). Pick `otio` when the plan carries retimes; a `.drt` flattens them.

## Live MCP route

Use only the current `timeline` conform and `media_pool` relink/import actions exposed by the attached schema. If Resolve is disconnected, report that the live operation did not run, then offer `author_offline`.

## What this build cannot do (check before you offer it)

The scripting API changes per **patch** release, so "Resolve 21" is not a usable

label. Read `resolve_control get_version` → `build.unavailable_on_this_build`

before offering a gated surface; `check_version_support` asks about one named

symbol. Gated on the relink/media side this domain leans on:

| Surface | Needs | If absent |
|---|---|---|
| `MediaPoolItem.LinkProxyMedia` | 17.0 | No script-side proxy attach |
| `MediaPoolItem.LinkFullResolutionMedia` | 20.0 | Cannot swap proxies back to full-res from a script |
| `MediaPoolItem.ReplaceClipPreserveSubClip` | 20.0 | Replacing a clip loses sub-clip boundaries; relink by path instead |
| `MediaPoolItem.MonitorGrowingFile` | 20.0 | No growing-file support during ingest |
| `MediaPoolItem.GetTimeline` | 21.0.4 | Cannot ask a clip which timelines use it; walk timelines and collect their items instead |

An empty `unavailable_on_this_build` means **nothing recorded is missing**, not

that everything exists — most of the API has never been version-bisected. A

symbol with no gate returns `unknown`, which means probe it. Probe with

`name in dir(obj)`, never bare `hasattr`: on a Resolve object `hasattr` returns

`True` for every name, real or invented, so it can only say yes.



## Live conform essentials

- Inspect before touching: `probe_timeline_structure`, `detect_gaps_overlaps`,

  `source_range_report`, `conform_boundary_report`.

- Interchange: `export_timeline_checked` / `import_timeline_checked` (temp-guarded).

  **`drt` is the only lossless project-native round-trip**; EDL/FCPXML drop

  Resolve-specific relationships.

- **XML import via the scripting API goes _offline_** (missing-media/generators

  abort the import). Use `import_timeline_checked` with media **sanitize**

  (FCP7/FCPXML) so the API imports with links intact, then exact-path relink.

  A running MCP server must be restarted to pick up the sanitize fix.

- Missing media: `detect_missing_media` → `build_relink_plan` (read-only, bounded;

  skips broad scans when the source volume is unmounted) → execute only via

  `media_pool.safe_relink` with approved paths.

## Gotchas that bite

- **`.drt` compatibility.** When importing a file produced by another workflow, confirm its project version matches the target Resolve build and verify the imported timeline structure.

- **AAF** is an honest refuse in `editorial.parse_interchange`, not a silent

  empty result.

- Check the attached tool schema for supported actions. Use FFmpeg/FFprobe only for a separately documented repo workflow; there is no standalone Advanced capability tool.

## Source-media safety (AGENTS.md)

Relink plans are read-only until you execute them; never relink, replace, or

create derivatives of source media without explicit approval. Preserve the chain

from camera original to final delivery.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
