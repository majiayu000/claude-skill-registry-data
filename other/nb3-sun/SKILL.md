---
name: nb3-sun
description: "Sun and shadows for a date and time, with Nano Banana 3. Run only when the user types /nb3-sun."
license: MIT
metadata:
  title: "Sun"
  summary: "Sun and shadows for a date and time"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Sun (/nb3-sun)

Sun and shadows for a date and time.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Set the Revit sun to the project location and the date and times the user gives, and export the same view once per time with shadows on, plus one flat-colour key.
2. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to render each export in real materials, keeping the shadows exactly where Revit cast them.
3. Lay the times out in a row with the time under each.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-sun-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
