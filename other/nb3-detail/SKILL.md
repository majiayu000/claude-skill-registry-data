---
name: nb3-detail
description: "A rendered construction detail, labels kept, with Nano Banana 3. Run only when the user types /nb3-detail."
license: MIT
metadata:
  title: "Detail"
  summary: "A rendered construction detail, labels kept"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Detail (/nb3-detail)

A rendered construction detail, labels kept.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Copy the detail or wall section view the user names.
2. Keep the Revit text, tags and dimensions as they are.
3. Export it twice: plain, and with each material (concrete, block, insulation, membrane, gypsum, timber, metal, soil) cut pattern filled in its own flat colour. Cut one mask per material.
4. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to render each masked material as a textured technical illustration (real concrete, block, insulation, soil), crisp and readable at print size.
5. Keep every line, label and dimension exactly where Revit drew it.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-detail-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
