---
name: layers
description: "Split a Revit render into layers, then move or recolour one layer, with Nano Banana 3. Run only when the user types /layers."
license: MIT
metadata:
  title: "Layers"
  summary: "Split a Revit render into layers, then move or recolour one layer"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Layers (/layers)

Split a Revit render into layers, then move or recolour one layer.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives, or render the Revit 3D view the user names first: export a copy of the view and have Nano Banana 3 turn it into a photorealistic render that keeps the camera and every object exactly where it is.
2. Then split the render into layers with Nano Banana 3, one layer per object (furniture, doors, stairs, lamps, plants) plus the background, and show the user the layers with their names.
3. When the user asks to change one, use that layer as the mask: to move it, paste the layer in the new place and fill the gap from the background layer; to recolour or replace it, ask Nano Banana 3 to change only the masked object.
4. Keep everything outside the chosen layer unchanged and tell the user what share of the image changed.

## Edit it in the preview

1. Save `render.png`, `layers/background.png`, one PNG per layer and `layers.json` (`size`, `background`, `layers` with `file`, `label`, `x`, `y`, `w`, `h`) in the run folder.
2. Run `python <this skill>/editor/serve.py <run folder>` and open the address it prints (the Code tab preview pane, or a browser). The user drags, hides or types a change for each layer, then presses Save.
3. When the user says apply, run `python <this skill>/editor/make_masks.py <run folder>` and run each job in `jobs.json` with its mask: the render as image 1, and the guide as image 2 for a move. Redraw a moved layer's old place with the image tool, never from the background layer.
4. Show the result next to the render, then stop the editor.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/layers-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Masks: `python scripts/nb3kit.py masks <plain.png> <key.png> <run folder>`. If the image tool takes no mask, send the mask as an extra image and add "Change only the area that is white in the mask image."
- Check each result with `python scripts/nb3kit.py check <in.png> <result.png> <mask.png>` and show the numbers. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
