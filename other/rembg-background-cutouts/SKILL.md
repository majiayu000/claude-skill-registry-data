---
name: rembg-background-cutouts
description: Remove image backgrounds locally with rembg and prepare clean transparent cutouts for video overlays or compositing. Use when isolating a person or object from a still image, or preparing frame assets for an edit.
---

# rembg Background Cutouts

Use rembg for still-image subject isolation. It is not a temporal video segmentation tool; processing every video frame independently can produce flicker and changing edges.

## Workflow

1. Inspect the input format, dimensions, color profile, and intended use. Keep the original unchanged.
2. Check the installed rembg version and use its current CLI or Python API as documented by the project. Its inference runtime and model may need a one-time download.
3. Test on a representative still at the working resolution. Save to PNG or another alpha-capable format.
4. Inspect the alpha edge at 100% and against both light and dark backgrounds. Refine edge halos, hair, motion blur, and holes before using it.
5. Composite the cutout over the actual target background and check color spill and scale. For moving subjects, use a video-aware segmentation or rotoscoping workflow instead.
6. Keep the source, transparent output, and final composite as separate files.

## Video use

- Do not silently run an image model frame-by-frame on a full clip and present it as temporally stable.
- If the user specifically requests a prototype, process a short excerpt first and inspect adjacent frames for edge flicker.
- Use the `ffmpeg-essentials` skill to composite approved assets and `video-qa` for the final render.

Official project and installation guidance: [rembg](https://github.com/danielgatis/rembg).
