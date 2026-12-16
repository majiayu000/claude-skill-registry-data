---
name: pixel-grid-recover
description: "Recover the original low-resolution pixel grid of scaled pixel art, sprites, game screenshots, and pixelated graphics — deterministic local estimation, no AI, no network. Use when an image is visibly enlarged pixel art (صورة بكسل آرت مكبّرة، استرجاع البكسلات، استخراج الشبكة الأصلية) and you need the true small original, the grid lines, or machine-readable provenance. Handles nearest-neighbour scaling, smooth/bilinear scaling, and JPEG-compressed pixel art; rejects photos and non-grid images with honest low confidence instead of inventing a grid. Not for AI upscaling, generative restoration, or OCR enhancement."
license: MIT
metadata:
  version: "1.0.0"
  author: aiZee
personas:
  - DEV
  - FORENSICS
triggers:
  - pixel art
  - pixel grid
  - recover pixels
  - depixelate
  - pixelate reverse
  - sprite extraction
  - scaled sprite
  - nearest neighbor upscale
  - pixel-grid-recover
  - بكسل آرت
  - استرجاع البكسلات
  - الشبكة البكسلية
  - استخراج الشبكة
  - صورة مبكسلة
---

# pixel-grid-recover

Recover the original small image hidden inside a scaled pixel-art image. When pixel art is enlarged (nearest-neighbour, smooth resampling, or JPEG-compressed afterwards), the tool finds the grid period and phase of the original pixels and samples each cell centre, reconstructing the true low-resolution sprite — deterministically, locally, with no AI model and no network access.

## When to use / not use

Use it when ALL of these hold:

- The input is pixel art or pixelated graphics that were scaled UP (game sprites, game-screenshot frames, pixel icons, upscaled retro graphics).
- You want the original small image, the detected grid, or evidence of what the scaling was.

Do NOT use it for:

- Photographs, scanned documents, or natural images — there is no grid; the tool will either refuse or report low confidence. Trust the confidence field, never the bare image.
- Making a small image bigger — that is AI upscaling, a different tool, and generative methods invent detail.
- OCR or document enhancement for audit evidence — see the evidence rules below before even considering it.

## Evidence and confidentiality rules (non-negotiable)

1. The original file is the evidence. Recovered outputs are derived aids, never evidence themselves.
2. Processing is fully local; never upload confidential material anywhere.
3. Never overwrite or modify the source. This tool never writes over an existing file — re-running it produces numbered outputs.
4. Always keep the `.recovered.json` sidecar next to the output: it carries the input SHA-256, parameters, grid metrics, and warnings — the provenance chain.
5. If a recovery is ever used to support reading of document content (unusual, e.g. a pixelated screenshot of text), mark every uncertain reading `[يحتاج تحقق]` and confirm against the original visually.

## Usage

Run with the `py` launcher on Windows (or the project's venv Python). Dependencies: `numpy` + `Pillow` only.

```powershell
# single image — writes beside the input by default
py D:\aizee\skills\pixel-grid-recover\scripts\pixel_grid_recover.py image.png

# batch + explicit output folder + overlay review images + JSON to stdout
py D:\aizee\skills\pixel-grid-recover\scripts\pixel_grid_recover.py frames\*.png -o out\ --overlay --json

# force the grid when you know it (skips auto-detection)
py D:\aizee\skills\pixel-grid-recover\scripts\pixel_grid_recover.py image.png --cells 253x141

# automation: fail when confidence is low
py D:\aizee\skills\pixel-grid-recover\scripts\pixel_grid_recover.py image.png --strict
```

Outputs per input `name.png`:

- `name.recovered.png` — the recovered small image.
- `name.recovered.json` — provenance: input SHA-256, dimensions, parameters, per-axis period/offset/concentration/leak, confidence, warnings.
- `name.grid.png` (with `--overlay`) — the source with detected grid lines drawn; the visual review artifact.

Importable as a module too: `recover_pixels(image_array) -> RecoveryResult` with `confidence` in `high/medium/low` and honest `RecoveryError` failures for flat or structureless inputs.

## Interpretation — read this before trusting output

- `high` confidence: strong periodic edge concentration on both axes. Still open the overlay once per batch type.
- `medium`: usable but verify visually against the overlay — JPEG noise, smooth scaling, or sparse edges weakened the signal.
- `low` or a warning about tiny cells / few cells: probably NOT scaled pixel art. Do not use the output as if it were the original.
- Correct grids look like crisp coherent sprites; wrong grids look like striped mush. When in doubt compare with `--cells` overrides in the neighbourhood of the estimate.
- Adjacent frames of the same source must produce the same grid — inconsistency across frames is a red flag.

## How it works (for reviewers)

1. First- and second-difference energy profiles per axis; circular edge-concentration scan over candidate cell counts (phase-free lattice detection).
2. Dual-regime scanning: impulse-edged inputs peak in first differences, smoothly resampled inputs in curvature. Squareness prior reconciles the two axes.
3. Phase from the circular centre of mass of first-diff energy; exact period `length/cells`.
4. Median of the central 50% of every cell, alpha preserved.
5. Confidence from concentration and leak; honest failure for flat or random inputs.

Design principles borrowed from production imaging tools: atomic writes (`.partial` then rename), never-overwrite numbering, bounded inputs, deterministic output, machine-readable provenance.

## Limits

- Heavily cropped or non-uniformly scaled inputs can shift phase at the edges; partial edge cells are kept but flagged small.
- Very small cells (under ~2 px) trigger a warning: the input is probably not scaled pixel art.
- Runtime is seconds per image (large 4K frames a few seconds). Batch of moderate frames is fine.
- Tested on nearest/bilinear/JPEG synthetic suites plus real game-screenshot frames; frames of one video consistently recover the same grid.
