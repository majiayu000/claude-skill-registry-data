---
name: 8k
description: "Render a Revit view with Nano Banana 3 and upscale it to 8K. Run only when the user types /8k."
license: MIT
metadata:
  title: "8K"
  summary: "Render a Revit view with Nano Banana 3 and upscale it to 8K"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# 8K (/8k)

Render a Revit view with Nano Banana 3 and upscale it to 8K.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Export the 3D view the user names at about 2000 px wide, and have Nano Banana 3 turn it into a photorealistic render that keeps the camera, every object and the Revit materials.
2. Then upscale that render with Nano Banana 3 to 8K (the longest side about 10,000 px), asking it to keep the image exactly as it is and only add sharpness and fine detail.
3. Show the user the full image and two crops at 100 percent, one of a detail and one of an edge, next to the same crops from the 2K render, and save all of them next to the model file.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/8k-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
