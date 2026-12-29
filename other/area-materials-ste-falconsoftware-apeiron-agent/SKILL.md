---
name: area-materials
description: "Apeiron Engine, Materials: material graphs, procedural texture graphs, vector (SVG) art, tiling, cut-outs and surface breakup — and how to judge a surface."
---

# Materials (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/materials"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/material-graph` | Build a surface in the material graph - slot vs template vs graph, one-call chains, pin types, G-buffer lanes. |
| `authoring/texture-graph` | Author a procedural material from a reference image: one-call spec, contact sheets, wiring rules, a numeric stop. |

## Ops it names

`material.create`, `material.set_texture`, `material.author`, `material.describe`, `material.set_svg`, `material.apply`, `material.apply_template`, `material.snapshot`, `material.compile`, `texture_graph.author`, `texture_graph.match_reference`, `texture_graph.contact_sheet`, `texture_graph.apply_to_material`, `texture_graph.score`, `qa.lint_scene`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
