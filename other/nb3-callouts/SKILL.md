---
name: nb3-callouts
description: "Material callouts with leader lines, with Nano Banana 3. Run only when the user types /nb3-callouts."
license: MIT
metadata:
  title: "Callouts"
  summary: "Material callouts with leader lines"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Callouts (/nb3-callouts)

Material callouts with leader lines.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Read the materials of the parts shown in the view the user names (the outside finish of walls, roofs and floors) and write one short label per part.
2. Run Nano Banana 3 with the render or axonometric as the first image and the output as SVG, asking it to add clean callout labels in a neat column on one side, each with a thin leader line ending in a small dot on its part. Do not change the image.
3. Check that every leader points at the right part, and save the SVG and a PDF.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-callouts-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
