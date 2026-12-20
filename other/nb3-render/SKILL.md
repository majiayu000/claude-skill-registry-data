---
name: nb3-render
description: "Turn any Revit 3D view into a photo-real render, with Nano Banana 3. Run only when the user types /nb3-render."
license: MIT
metadata:
  title: "Render"
  summary: "Turn any Revit 3D view into a photo-real render"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Render (/nb3-render)

Turn any Revit 3D view into a photo-real render.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Export the 3D view the user names (perspective or axonometric) at about 2000 px wide with shadows on.
2. Take the materials from the Revit model (the outside finish of each wall, floor and roof type, and the materials of doors, windows and furniture).
3. Where a material is generic, pick a realistic one and tell the user what you picked.
4. Run Nano Banana 3 with the export as the first image, asking it to turn the view into a photorealistic architectural photo with soft natural daylight, real materials and believable reflections, keeping the camera and every object, its size, shape and position exactly as drawn. No people, no text.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-render-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
