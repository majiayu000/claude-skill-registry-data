---
name: area-procedural-modeling
description: "Apeiron Engine, Procedural modeling: Loom, the procedural node graph — kitbashed architecture, arrays, curves, sweeps and reusable assets with published parameters."
---

# Procedural modeling (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/procedural-modeling"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/loom-kitbash-architecture` | Compose architecture (arches, towers, columns, stairs) from world-graph SOPs into a reusable Loom def. |
| `authoring/loom-subassets` | Turn a working graph chunk into a NAMED sub-asset with published parameters, then compose the model from those. |
| `authoring/vegetation` | Build any plant from Loom's vegetation nodes and a leaf texture: structure, cards, material, LOD, scatter. |

## Ops it names

`worldgraph.find`, `worldgraph.describe_node`, `worldgraph.dryrun`, `loom.author`, `loom.place`, `loom.set_param`, `loom.from_entities`, `loom.cook_status`, `graph.collapse_to_tool`, `worldgraph.inspect_rows`, `qa.lint_scene`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
