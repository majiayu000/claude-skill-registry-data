---
name: area-reference-recreation
description: "Apeiron Engine, Recreate a reference: rebuild a photo, concept frame or screenshot as a 3D scene — the recipe loop, the camera solve and the companion recipes."
---

# Recreate a reference (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/reference-recreation"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/lookdev` | Judge and drive a shot (values, silhouette, palette, depth) via environment, grade and fog. |
| `authoring/material-graph` | Build a surface in the material graph - slot vs template vs graph, one-call chains, pin types, G-buffer lanes. |
| `authoring/texture-graph` | Author a procedural material from a reference image: one-call spec, contact sheets, wiring rules, a numeric stop. |
| `authoring/vfx-from-reference` | Recreate a reference effect (fire, smoke, sparks, glow) with vfx.template + vfx.bake, judged over time. |

## Ops it names

`plugin.recreate.load`, `plugin.recreate.camera_match`, `plugin.recreate.camera_solve`, `plugin.recreate.overlay`, `plugin.recreate.extract_texture`, `texture_graph.match_reference`, `image.compare`, `lookdev.score`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
