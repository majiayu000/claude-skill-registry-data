---
name: tags
description: "Tag a Revit detail with its materials using Nano Banana 3, as editable text. Run only when the user types /tags."
license: MIT
metadata:
  title: "Tags"
  summary: "Tag a Revit detail with its materials using Nano Banana 3, as editable text"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Tags (/tags)

Tag a Revit detail with its materials using Nano Banana 3, as editable text.

Needs the Revit MCP and an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Open the detail view the user names.
2. Read the layers of every wall, floor and roof in the view and the detail components, and write one short tag per material the way a drawing would (thickness first, then material, for example '200mm concrete block').
3. Show the user the list before you go on.
4. Export a copy of the view at about 2000 px wide.
5. Run Nano Banana 3 on the export, with the output as SVG, asking it to add clean tags: a thin straight leader line from each material to its label, labels in the empty space around the drawing, one clean font and size, aligned in neat columns, without changing the drawing.
6. Check that each leader points at the right material and that every label is live text in the SVG.
7. Save the SVG, and a PDF of it so the user can edit the text in Canva or Illustrator.

## Edit it in the preview

1. Save the SVG as `tags.svg` in the run folder.
2. Run `python <this skill>/editor/serve.py <run folder>` and open the address it prints (the Code tab preview pane, or a browser). The user drags a tag (its leader follows), double-clicks to retype it, and sets the font, size and colour, then presses Save.
3. When the user is done, print `tags_edited.svg` to `tags.pdf` with a headless browser so the text stays editable, then stop the editor.

## Rules

- Work on copies of the user's views and never save the model.
- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/tags-<date and time>/` next to the model file.
- Revit exports: load `scripts/revit_helpers.py` with `OUT = r"<run folder>"` set first.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
