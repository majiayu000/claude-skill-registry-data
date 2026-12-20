---
name: nb3-evening
description: "Evening light, warm windows, with Nano Banana 3. Run only when the user types /nb3-evening."
license: MIT
metadata:
  title: "Evening"
  summary: "Evening light, warm windows"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Evening (/nb3-evening)

Evening light, warm windows.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render or axonometric the user gives, or render the Revit view the user names first.
2. Export the same view with the glazing, walls, roof and ground in their own flat colours and cut the masks.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to turn it into an evening scene: warm light glowing inside every floor and through the glass, walls and roof in blue dusk tones, small warm lamps on the ground.
4. Keep every line, edge and object exactly where Revit drew it, and keep everything outside the masks unchanged.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-evening-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
