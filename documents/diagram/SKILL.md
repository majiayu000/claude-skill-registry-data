---
name: diagram
description: Draw a flow, structure or plan as a color picture from Mermaid text, in the desktop app or a terminal.
---

# Diagram

1. Write the Mermaid text to `<name>.mmd`, in `.empstack/diagrams/` unless the diagram belongs in the repo's docs. Start with `flowchart TB` unless the picture is short and wide.
2. Color nodes by kind with `class` lines, such as `class A,B teal`. The colors are gray, purple, teal, coral, pink, blue, green, amber and red. Use gray for start and end, and at most three colors. Write no `classDef` or `style` line.
3. Keep a picture to about 12 nodes. Split a bigger one into an overview and one picture per part. A subgraph whose nodes have edges to the outside ignores its `direction` line and runs those edges through its boxes, so put the group's name in each node's label instead.
4. Run `node <skill dir>/scripts/diagram.mjs <name>.mmd --png`. It writes `<name>.svg` and `<name>.png` and prints the size.
   - Exit 3 → Pele, the renderer, is not installed. Tell the user in one line what the script says it will download and where, run the `--install` command it printed, then render again.
     - The install fails → give the user the error and the command, and show the Mermaid text in a ```` ```mermaid ```` block until then.
   - Exit 1 → fix the Mermaid line it names.
   - Wider than 1200 → it shrinks in a narrow pane. Turn the flow or split it.
5. Read the PNG. Redraw while a label is cut off, an edge runs through a box or a label, or an edge seems to start at the wrong box.
   - No PNG, such as without Chrome or Edge → say the picture is unchecked.
6. Show the SVG, never the `.mmd` file.
   - Desktop app, where `CLAUDE_CODE_ENTRYPOINT` is `claude-desktop` → send it with `SendUserFile`, display `render`.
   - Terminal → open it in the browser (`start "" <file>` on Windows, `open` on macOS, `xdg-open` on Linux) and give its path.

In a Markdown doc or PR body, use a ```` ```mermaid ```` block.
