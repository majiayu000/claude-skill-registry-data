---
name: hyperframes-html-video
description: Create deterministic videos and motion graphics from HTML, CSS, JavaScript, and media with HyperFrames. Use when a request calls for HTML-authored video, seekable web animation, or an alternative to React-based Remotion compositions.
---

# HyperFrames HTML Video

Use HyperFrames when the composition is naturally expressed as HTML and CSS. Use Remotion when the project already uses React components or needs its ecosystem.

## Workflow

1. Inspect the project and its installed HyperFrames version before changing files. If it is not installed, follow the current official setup guide; do not guess package versions or replace the project's package manager.
2. Read the current CLI help and composition documentation. Start from the smallest supported example so the HTML structure and timing contract match the installed version.
3. Plan the frame size, frame rate, duration, assets, and scene boundaries before authoring.
4. Build scenes with explicit timing and seekable animation. Do not rely on wall-clock timers, random values, or state that changes between renders.
5. Lint and preview using the project's documented CLI, then render a short draft before the full output.
6. Probe the render with `ffprobe` and run the `video-qa` checks. Keep source assets and project files.

## Animation and media

- Use the animation adapter and syntax supported by the installed HyperFrames release. Ensure any animation can be evaluated at an arbitrary timestamp, not only played forward in real time.
- Keep media paths local and stable; avoid remote assets that may disappear or change between preview and render.
- Add titles, captions, and exact product text as HTML overlays rather than asking a generative video model to render legible text.
- Reuse existing project dependencies and fonts. Check font, image, music, and footage licenses before delivery.

## Choose another route when

- The project is React-first or uses Remotion conventions: use `remotion-programmatic-video`.
- The request is primarily mathematical visualization: use `manim-technical-animation`.
- The request is a full 3D scene: use `threejs-video-scenes` or `blender-video-production`.
- The task is a simple trim, conversion, or transcode: use `ffmpeg-essentials`.

Official project and documentation: [HyperFrames](https://github.com/heygen-com/hyperframes).
