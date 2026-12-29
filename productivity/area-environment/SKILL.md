---
name: area-environment
description: "Apeiron Engine, Environments: terrain, erosion, cliffs, foliage, water, sky and atmosphere — which systems build an outdoor world and which recipes to read first."
---

# Environments (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/environment"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/terrain-worldgraph` | Terrain and world-graph authoring: metre units, surface chains, masks, cook polling. |
| `authoring/terrain-erosion` | Weather a terrain with the one erosion node: feature size first, stacking two scales, the knobs, masks, proof. |
| `authoring/procedural-cliffs` | Turn a terrain mask into cliff geometry: slope minus erosion, extruded and roughened into edit-proof rock. |
| `authoring/terrain-slab-lookdev` | Turn a heightfield into a finite BLOCK terrain (extrude down, never solidify), shade it from the auto_mask bus. |
| `authoring/vegetation` | Build any plant from Loom's vegetation nodes and a leaf texture: structure, cards, material, LOD, scatter. |
| `authoring/lighting` | Light a scene: pin the clock, aim the sun, fix ambient before lamps, budget shadows, bake probes. |
| `authoring/terrain-island` | Build a radial island in one terrain.create call: cosine dome, coastline noise, sea floor, surfaces, ocean. |
| `authoring/terrain-peak` | Build a ridged mountain on a plain in one terrain.create call: concave massif, ridged noise, rock and snow. |
| `authoring/terrain-river-valley` | A forested river valley in one worldgraph.author call: landform, river, erosion, masks, colours, trees, water. |

## Ops it names

`terrain.create`, `terrain.erode`, `terrain.describe`, `terrain.surface_add`, `terrain.surface_set_layer`, `terrain.surface_set_material`, `terrain.grass_type_create`, `worldgraph.author`, `worldgraph.terrain_status`, `loom.cook_status`, `pcg.scatter`, `env.set_time`, `wind.set`, `game.clock`, `env.apply_look`, `env.set_fog`, `env.set_clouds`, `qa.lint_scene`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
