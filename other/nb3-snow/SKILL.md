---
name: nb3-snow
description: "Winter snow on the roof and site, with Nano Banana 3. Run only when the user types /nb3-snow."
license: MIT
metadata:
  title: "Snow"
  summary: "Winter snow on the roof and site"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Snow (/nb3-snow)

Winter snow on the roof and site.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render or axonometric the user gives.
2. Export the same view with the roof, ground, trees and paving in their own flat colours and cut the masks.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to cover only the masked roof, ground, trees and paving with a fresh even layer of snow, with roof edges and paths still readable.
4. Keep every line, edge and object exactly where Revit drew it, and keep everything outside the masks unchanged.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-snow-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
