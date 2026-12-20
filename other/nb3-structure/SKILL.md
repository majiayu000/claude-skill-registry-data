---
name: nb3-structure
description: "Structure only, with slabs, columns and stairs, with Nano Banana 3. Run only when the user types /nb3-structure."
license: MIT
metadata:
  title: "Structure"
  summary: "Structure only, with slabs, columns and stairs"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Structure (/nb3-structure)

Structure only, with slabs, columns and stairs.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Make an axonometric 3D view with walls, glazing, doors, furniture, ceilings and site hidden, so only slabs, columns, beams and stairs remain.
2. Export the copy twice at about 2000 px wide: once as it is, and once with each part (slabs, columns, beams, stairs) filled in its own flat colour (solid fill overrides, shadows off), then cut one black and white mask per colour.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to render the structure in its materials (concrete, steel or timber, as in the model) as a clean structural diagram on white.
4. Keep every line, edge and object exactly where Revit drew it, and keep everything outside the masks unchanged.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-structure-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
