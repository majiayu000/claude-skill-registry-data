---
name: resolve-media-pool
description: Media pool ingest and organization in the DaVinci Resolve MCP. Apply when importing media, organizing or relinking clips, normalizing metadata, setting clip marks, or preparing multicam in a running Resolve project. For source analysis use resolve-media-analysis; for deliverable checks use resolve-delivery.
version: 0.3.1
author: Warit (pong34811), Hermes Agent
license: MIT
platforms: [windows]
metadata:
  hermes:
    tags: [Media, Pool, Ingest, Resolve]
---

# Resolve Media Pool / Ingest

Thin router; depth stays in the kernel.

- **Live tool mechanics** — `docs/kernels/media-pool-ingest-kernel.md` (the

  `media_pool` ingest boundary) + `docs/guides/multicam-setup-guide.md`.

## Boundaries & safety (AGENTS.md)

- Non-media files are not imported; the kernel never creates proxies, transcodes,

  or derivatives of source media.

- Resolve 21.1+ supports native `media_pool create_multicam_clip` and
  `timeline_item flatten_multicam`. Read `docs/reference/resolve211-multicam.md`
  for options, Media Pool reorganization defaults and validation limits.
  `setup_multicam_timeline` remains a separate stacked-prep helper for manual
  conversion; it is not the native creation action.

- **`ImportMedia` has no destination parameter** — clips always land in the

  *current* folder, and an unrecognized destination argument is silently ignored.

  Create the bin, `set_current_folder` to it, **then** import. Getting this

  backwards puts clips wherever the current folder happened to be, which is

  routinely somewhere an automated step moved it.

- **`MediaPoolItem.GetTimeline` is 21.0.4+** (issue #131) and is not reachable

  through this server yet. A media-pool entry that *is* a timeline cannot be

  turned back into a timeline object on older builds — check

  `resolve_control check_version_support` rather than assuming.

- **Never rename or derive camera originals** without explicit approval;

  `rename_plan` refuses them by design.

## Tool selection (MCP first)

Before any script, check the davinci-resolve MCP catalog; write a Resolve Python scripting-API script only after a stated `MCP-GAP:` line shows the MCP lacks the tool/action. Follow `AGENTS.md` "Tool selection" and run `python scripts/resolve_preflight.py --need <tool[.action]>`.
