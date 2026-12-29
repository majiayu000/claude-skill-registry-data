---
name: area-lighting-lookdev
description: "Apeiron Engine, Lighting & look: sun, sky, local lights, GI, exposure, grade and post — and the numeric loop that judges a shot instead of eyeballing it."
---

# Lighting & look (focus area)

This is a **router**, not the workflow. The area brief and its recipes live in the engine and
always match the build you are connected to, so load them from the running editor before you act:

    ngine.recipes {name: "areas/lighting-lookdev"}

It says which recipe to read first and which door answers which need. Then load the recipe the
task needs (`ngine.recipes {name: "<id>"}`), follow its numbered steps and read its warnings first.
The `recipes` skill lists every recipe, in every area.

## Recipes this area routes to

| Recipe | What it covers |
|---|---|
| `authoring/lighting` | Light a scene: pin the clock, aim the sun, fix ambient before lamps, budget shadows, bake probes. |
| `authoring/lookdev` | Judge and drive a shot (values, silhouette, palette, depth) via environment, grade and fog. |
| `authoring/post-process` | The post chain: read the live pass order, settle which volume wins, author a post material. |

## Ops it names

`env.set_time`, `env.lighting`, `env.apply_look`, `env.set`, `env.set_fog`, `env.set_hdri`, `place.actor`, `render.set`, `render.histogram`, `render.region_stats`, `render.explain_pixel`, `lookdev.begin`, `lookdev.score`, `lookdev.end`, `scene.spawn_post_process_volume`

Check each op's arguments with `ngine.describe` before the first call: the recipe is the
order and the discipline, the live schema is the spelling.

Start the session with `editor.context`. A `not_entitled` answer means the editor is not signed in:
the `apeiron-editor` skill has the steps. If `ngine.recipes` itself cannot be reached, ask the user
to run `/apeiron:status`.
