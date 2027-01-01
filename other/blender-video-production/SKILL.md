---
name: blender-video-production
description: Create, animate, and render 3D video scenes in Blender, including through Blender's Python API or an available Blender integration. Use when the task needs 3D modeling, lighting, camera animation, compositing, or rendered assets.
---

# Blender Video Production

Use Blender for complete 3D scenes and offline rendering. A Blender MCP or other control integration is optional; when available, use it only through the user's configured integration and keep the project editable in Blender.

## Workflow

1. Check Blender's installed version, the `.blend` project, render engine, GPU availability, and output settings. Use the matching Blender API documentation.
2. Agree on frame size, frame rate, frame range, render quality, and delivery format. Save a working copy before modifying a supplied project.
3. Build or update the scene with named objects, organized collections, deliberate camera framing, and a simple lighting test.
4. Render a low-sample or low-resolution still/short preview first. Inspect materials, shadows, motion blur, and denoising before rendering the full sequence.
5. Prefer a numbered image sequence for long or expensive renders so interrupted work can resume. Encode approved frames and mix audio afterward with FFmpeg.
6. Preserve the `.blend` file, asset references, and render settings. Probe the final video and run `video-qa`.

## Automation

Blender can run Python through `bpy` and can render in background mode. Confirm the installed executable's `--help` and project version before scripting. A common pattern is:

```bash
blender -b project.blend -a
```

This renders the animation using settings saved in the project; set output paths and frame ranges explicitly in the project/script before running. Never write rendered frames over source assets.

## Delivery checks

- Confirm the frame range and frame rate before encoding; a correct frame sequence can still produce the wrong duration if the rate is wrong.
- Check for missing external assets and fonts on the target machine.
- Keep the requested output codec separate from Blender's editable project and image sequence.

Official references: [Blender Python API](https://docs.blender.org/api/current/) and [Blender manual](https://docs.blender.org/manual/en/latest/).
