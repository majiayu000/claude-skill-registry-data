---
name: scrolldirector
description: Build, edit and measure scroll-controlled video stories with responsive footage, frame sequences, timeline controls and optional WordPress shortcodes. Use for bidirectional scroll scrubbing, integrating a video section into an existing site, or diagnosing jumps, stalls and blank frames during scrolling.
license: MIT
---

# ScrollDirector

Resolve the directory containing this SKILL.md and use its absolute path for `SD` below. Run commands from the user's project. Quote paths containing spaces. Write builds outside the installed skill.

## Choose a workflow

- **Create** — Inspect the user's local footage and page. Identify the focal point, cuts, available aspect ratios, reading direction and action at the end. Use actual frames to choose copy changes. If footage is missing and a demo is requested, generate an original local clip. Do not fetch arbitrary media.
- **Integrate** — Read [integration.md](references/integration.md). Preserve surrounding DOM, forms, analytics hooks, navigation, focus order and the ability to scroll past the section in both directions. Use a staging build for comparisons.
- **Diagnose** — Read [lab.md](references/lab.md). Capture a baseline before modifying playback. Re-run the same scenarios after the change.
- **Edit** — Use the story JSON exported by the browser editor and the original build directory. Reuse prepared assets with the edit command.

## Build locally

1. Run `node SD/scripts/sd.mjs doctor`. Node 20+ runs the CLI. Building from video uses FFmpeg with libx264 and ffprobe. Sequence encoding also needs libwebp. Playwright is optional for building.
2. Run `node SD/scripts/sd.mjs inspect INPUT.mp4`. Check orientation visually, especially when rotation metadata is present. Use [the starter JSON](assets/example.json) to write a project-specific story. See [story.md](references/story.md) for all fields and media tradeoffs.
3. Build to a fresh directory. Include `--mobile portrait.mp4` when there is a separate cut with the same beats. Add `--wp short-slug` for WordPress. Use `--editor` for an editable preview. To make a full-screen film, choose a cover style from [story.md](references/story.md) and use `--mode video`. Verify the play button, manual takeover and text contrast over each cut.

Distinguish source production from page generation. Credit the footage or renderer separately. The CLI converts input clips and a story file into a page. Describe a frame-stepped browser capture as a preview, and use live playback traces for performance claims.

```sh
node SD/scripts/sd.mjs build --input INPUT.mp4 --story story.json --out preview --editor
node SD/scripts/sd.mjs serve preview
```

Open the loopback URL printed by the server, or open preview/index.html directly. The editor exports JSON locally. Rebuild the final version without editor controls unless requested.

```sh
node SD/scripts/sd.mjs edit preview --story revised.json --out final
node SD/scripts/sd.mjs audit final --out measurements --stress
```

Check the first and last frames, transitions in both directions, chapter controls, phone portrait and landscape, reduced motion and failure fallback. Test text clipping and media alignment on the actual host page. Do not treat callback frequency as displayed video FPS. If a tracking or transfer problem appears, compare `--mode video` and `--mode frames` with the same clip and smaller output sizes. Report tradeoffs and untested environments.

## Verify poster handoff

For overlapping posters, video and canvas, add a Playwright regression to the project's CI. Choose a high-displacement frame from the actual clip and include the suspect edge in the crop. Follow the [repeatability protocol](references/lab.md#poster-regression). Require zero changed pixels in every run at DPR 1 and 2. Report failures, median and worst case. Keep test probes out of the shipped player.

Deliver the working page or integration, editable JSON and measurements with their environment. Publishing, CMS installation and paid asset generation require a user request covering those actions.
