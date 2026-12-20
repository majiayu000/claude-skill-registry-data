---
name: nb3-night
description: "Night view with lit windows, with Nano Banana 3. Run only when the user types /nb3-night."
license: MIT
metadata:
  title: "Night"
  summary: "Night view with lit windows"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Night (/nb3-night)

Night view with lit windows.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives, or render the Revit view the user names first.
2. Use the masks of the glazing, walls, roof and ground from the same view.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to show the same building at night: warm light from every window, deep blue night tones on the roof and ground, soft lamps along the paths.
4. Keep the building, its materials and every line exactly as they are.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-night-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
