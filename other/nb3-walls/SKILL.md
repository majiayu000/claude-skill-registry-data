---
name: nb3-walls
description: "Change only the walls, nothing else moves, with Nano Banana 3. Run only when the user types /nb3-walls."
license: MIT
metadata:
  title: "Walls"
  summary: "Change only the walls, nothing else moves"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Walls (/nb3-walls)

Change only the walls, nothing else moves.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives, or render the Revit view the user names first.
2. Export the same view with the walls in one flat colour and everything else in other colours, and cut a mask of only the large wall areas (leave out walls seen through glass).
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to change only the masked walls to the material the user names, at the right scale for the building, with real light and shadow.
4. Keep everything outside the mask exactly as it is.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-walls-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
