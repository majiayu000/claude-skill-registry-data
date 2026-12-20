---
name: nb3-people
description: "Add people at the right scale, with Nano Banana 3. Run only when the user types /nb3-people."
license: MIT
metadata:
  title: "People"
  summary: "Add people at the right scale"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# People (/nb3-people)

Add people at the right scale.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render or axonometric the user gives.
2. Export the same view with the floors and paving in one flat colour and cut that mask, so people are only placed where they can stand.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to add a few people at the correct scale, standing and walking on the masked floors, dressed for the season and the building's use.
4. Keep everything else exactly as it is.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-people-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
