---
name: manim-technical-animation
description: Build precise mathematical, scientific, and technical explainer animations with Manim Community Edition. Use when diagrams, equations, plots, or geometric constructions must be authored and rendered from Python.
---

# Manim Technical Animation

Manim Community Edition is a Python animation engine. Check that the project uses Community Edition rather than assuming API compatibility with other Manim forks.

## Workflow

1. Inspect the installed Manim version and project dependencies. Follow the current installation guide for the operating system; Manim also needs external rendering dependencies.
2. Plan each scene as a sequence of visual states. Keep equations, labels, and diagram geometry synchronized with the spoken explanation.
3. Implement a small scene first, render it, and inspect the output before extending it.
4. Use the command shape below only after confirming the installed CLI supports these flags:

   ```bash
   manim -pql scene.py SceneName
   ```

   `-pql` requests a preview at low quality in common Community Edition releases. Consult `manim --help` if the command differs.
5. Set the target resolution and frame rate intentionally for the final render. Avoid rendering every iteration at final quality.
6. Check text legibility, equation correctness, pacing, and the final media with `ffprobe` and `video-qa`.

## Authoring guidance

- Prefer named objects and short, meaningful animation steps over one long opaque scene.
- Use vector shapes and native mathematical text for crisp diagrams; test fonts and LaTeX dependencies before building a long sequence.
- Use the scene's frame rate and duration for timing rather than wall-clock sleeps.
- Keep source code, render settings, and output in separate paths; do not overwrite source media.
- For narration, create audio first and align scene timing to it; see `voiceover-tts` and `audio-mixing`.

Official docs: [Manim Community documentation](https://docs.manim.community/en/stable/) and [project repository](https://github.com/ManimCommunity/manim).
