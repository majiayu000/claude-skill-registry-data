---
name: area-vfx
description: "Apeiron Engine, VFX: fire, smoke, sparks, glow, steam and volumes — the effect systems, and judging an effect over TIME rather than from one frame."
---

# VFX (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/vfx"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/vfx-from-reference` | Recreate a reference effect (fire, smoke, sparks, glow) with vfx.template + vfx.bake, judged over time. |

## Ops it names

`vfx.template`, `vfx.bake`, `vfx.bake_status`, `vfx.effect`, `vfx.param`, `vfx.capture`, `vfx.measure`, `vfx.explain`, `vfx.probe_fields`, `vfx.score`, `vfx.sweep`, `volume.generate`, `volume.spawn`, `render.set`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
