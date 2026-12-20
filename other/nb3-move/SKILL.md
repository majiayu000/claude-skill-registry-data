---
name: nb3-move
description: "Move one object, the room fills in behind it, with Nano Banana 3. Run only when the user types /nb3-move."
license: MIT
metadata:
  title: "Move"
  summary: "Move one object, the room fills in behind it"
  discipline: "visualization"
  tags: "Visualization, Revit, Nano Banana 3"
  disable-model-invocation: "true"
---

# Move (/nb3-move)

Move one object, the room fills in behind it.

Needs an image tool the user has connected. An MCP that runs Nano Banana 3 works best; other image models work, with different results. Look for it in your own tools. If something is missing, say what to connect and stop.

## Steps

1. Take the render the user gives and split it into layers with Nano Banana 3, one layer per object plus the background.
2. Move the object the user names to the place the user describes: paste its layer there, fill the gap it leaves from the background layer, and add a soft contact shadow under it.
3. Keep every other layer exactly as it is.
4. Show the user before and after side by side.

## Rules

- Before anything goes to the image tool, say what will be sent and what it costs, and wait for a yes.
- Keep every export, mask, result and prompt in `<model name>-nb3/nb3-move-<date and time>/` next to the model file.
- Compare each result with what went in. If lines moved or parts were invented, say so and offer one more run.
- Stop after 10 minutes or two failed jobs, and tell the user what happened.
