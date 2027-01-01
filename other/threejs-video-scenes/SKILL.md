---
name: threejs-video-scenes
description: Create and render 3D scenes, camera moves, and motion graphics with Three.js. Use when a video needs browser-based WebGL visuals, interactive 3D assets, procedural environments, or a code-controlled camera.
---

# Three.js Video Scenes

Three.js is a real-time WebGL renderer, not a video encoder. Build the scene in the project's existing app, then capture deterministic frames or use its established export pipeline.

## Workflow

1. Inspect the project, Three.js version, build scripts, renderer setup, and asset paths. Reuse its current renderer and package manager.
2. Define output aspect ratio, resolution, frame rate, duration, and camera path before building the scene.
3. Separate scene setup from frame evaluation. For repeatable capture, set animation state from an explicit time/frame value; do not rely on variable `requestAnimationFrame` deltas or wall-clock time.
4. Render a few test frames at the first, middle, and final timestamps. Check camera framing, lighting, materials, texture loading, and GPU performance.
5. Capture a numbered image sequence at the target size, or use the project's tested recorder. Convert the sequence to video with FFmpeg using the exact frame rate.
6. Probe the result and run `video-qa`; confirm frame count, duration, and audio sync.

## Scene and render practices

- Use `AnimationMixer.setTime()` or an equivalent explicit-time update where appropriate; verify all animated objects and shaders respond deterministically.
- Wait for models, textures, fonts, and environment maps to finish loading before capture.
- Avoid browser-dependent fonts and remote assets for final renders. Keep lighting and color management consistent between preview and export.
- Keep 3D scene output silent unless audio has been intentionally mixed in a later step.
- If browser capture is inconsistent, use Blender or a known offline rendering route instead of claiming reproducible output.

Official documentation: [Three.js docs](https://threejs.org/docs/) and [manual](https://threejs.org/manual/).
