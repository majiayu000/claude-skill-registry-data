---
name: nb3-detail-3d
description: "A 3D cut-away of a detail, with Nano Banana 3. Run only when the user types /nb3-detail-3d."
license: MIT
metadata:
  title: "Detail 3D"
  summary: "A 3D cut-away of a detail"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Detail 3D (/nb3-detail-3d)

A 3D cut-away of a detail.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Make a 3D view with a small section box around the detail the user names (for example a wall base, a parapet or a window head), fit the crop to the box, and look at it from a high corner.
2. Export the copy twice at about 2000 px wide: once as it is, and once with each material filled in its own flat colour (solid fill overrides, shadows off), then cut one black and white mask per colour.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to render the cut-away in real materials, with the earth showing soil layers and the cut faces showing their real texture.
4. Keep every line, edge and object exactly where Revit drew it, and keep everything outside the masks unchanged.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-detail-3d-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
