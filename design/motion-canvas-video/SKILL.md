---
name: motion-canvas-video
description: Create TypeScript-driven explanatory animations with Motion Canvas and its live timeline editor. Use when a video needs code-authored vector motion, precise timing, or narration-synchronized scenes in a TypeScript project.
---

# Motion Canvas Video

Motion Canvas combines TypeScript generator-based animation with a real-time preview/editor. Use it for designed, vector-heavy scenes; use Remotion for React-based compositions and Manim for math-first animation.

## Workflow

1. Inspect the existing Node.js project, package manager, Motion Canvas packages, and scripts. Follow the official quickstart if creating a new project; do not mix incompatible package versions.
2. Establish resolution, frame rate, scene order, and audio duration from the brief before implementing scenes.
3. Use the project/editor preview to iterate on timing and layout. Keep animation state tied to the timeline so scrubbing to a time produces the same frame.
4. Add reusable components for repeated visual elements, but keep individual scenes easy to review.
5. Configure the project's documented video exporter, render a short draft, and confirm audio sync, dimensions, and frame rate before the final render.
6. Run `ffprobe` and `video-qa` on the exported file.

## Timing and delivery

- Prefer explicit durations and timeline-driven animation over browser timers or uncontrolled asynchronous effects.
- Split a long video into scenes and use clear transition points; leave enough time to read labels and captions.
- If narration drives the edit, measure its duration and align visual beats to the audio rather than stretching speech to fit.
- Keep project dependencies and lockfiles consistent. Do not upgrade the toolchain just to make a one-off render work.
- Use `platform-export` only after a high-quality master has passed QA.

Official project: [Motion Canvas](https://motioncanvas.io/docs/quickstart/).
