---
name: nb3-detail-set
description: "Several details in the same textures, with Nano Banana 3. Run only when the user types /nb3-detail-set."
license: MIT
metadata:
  title: "Detail Set"
  summary: "Several details in the same textures"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Detail Set (/nb3-detail-set)

Several details in the same textures.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the detail the user approves as the reference.
2. For each other detail the user names, export the view and a key that uses the same flat colour for the same material in every detail.
3. Run Nano Banana 3 with the plain export as the first image and the masks, asking it to render each detail with the same texture for the same material as the reference image (sent as the second image), so the whole set matches.
4. Keep every line, label and dimension exactly where Revit drew it.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-detail-set-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
