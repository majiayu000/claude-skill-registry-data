---
name: color-map
description: "Paint a Revit floor plan room by room with Nano Banana 3, lines kept. Run only when the user types /color-map."
license: MIT
metadata:
  title: "Color Map"
  summary: "Paint a Revit floor plan room by room with Nano Banana 3, lines kept"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Color Map (/color-map)

Paint a Revit floor plan room by room with Nano Banana 3, lines kept.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the floor plan of the level the user names.
2. Read every room's name and department, group the rooms into four to seven types, and suggest one floor finish per type (offices, circulation, wet rooms, meeting rooms and so on).
3. Show the user the table before you go on.
4. Export the plan twice at about 2000 px wide: plain, and with each room filled in the flat colour of its type, with annotations hidden.
5. Cut one mask per room type.
6. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to paint each room with its finish, only inside its colour, as a clean presentation floor plan seen from above.
7. Walls, doors, furniture and every line stay exactly where Revit drew them.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/color-map-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
