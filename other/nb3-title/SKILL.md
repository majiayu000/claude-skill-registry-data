---
name: nb3-title
description: "An editable title on your render, with Nano Banana 3. Run only when the user types /nb3-title."
license: MIT
metadata:
  title: "Title"
  summary: "An editable title on your render"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Title (/nb3-title)

An editable title on your render.

Needs an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives.
2. Run Nano Banana 3 with the render as the first image and the output as SVG, asking it to add the title and subtitle the user gives, in the font and HEX colour the user gives, placed where the image has calm space, as live editable text. Do not change the image.
3. Save the SVG, and a PDF of it so the user can edit the text later in Canva or Illustrator.

## Rules

- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-title-<date and time>/` next to the model file.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
