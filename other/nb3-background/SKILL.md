---
name: nb3-background
description: "New background, same building, with Nano Banana 3. Run only when the user types /nb3-background."
license: MIT
metadata:
  title: "Background"
  summary: "New background, same building"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Background (/nb3-background)

New background, same building.

Needs an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives and split it into layers with Nano Banana 3, so the building and the trees in front are separate from the background.
2. Replace only the background layer with the setting the user describes (a season, a city, a landscape, a sky), matching the light direction of the building.
3. Keep the building and foreground layers exactly as they are.

## Rules

- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-background-<date and time>/` next to the model file.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
