---
name: nb3-empty-room
description: "Empty the room, keep the architecture, with Nano Banana 3. Run only when the user types /nb3-empty-room."
license: MIT
metadata:
  title: "Empty Room"
  summary: "Empty the room, keep the architecture"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Empty Room (/nb3-empty-room)

Empty the room, keep the architecture.

Needs an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the interior render the user gives and split it into layers.
2. Join all the furniture, lamp and decoration layers into one mask.
3. Run Nano Banana 3 with the render and that mask, asking it to remove all of them and fill in the floor, walls and stairs behind, so only the architecture is left.
4. Keep the architecture exactly as it is.

## Rules

- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-empty-room-<date and time>/` next to the model file.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
