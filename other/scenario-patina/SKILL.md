---
name: scenario-patina
description: "Use when making materials and textures with PATINA models on Scenario via MCP: a seamless tileable PBR material from text, basecolor, normal, roughness, metalness and height maps, a variation or masked inpaint of an existing texture, a tileable material extracted from a surface in a photo, PBR maps predicted from a flat texture, map upscale to 4K or 8K, tiling on one or both axes. Keywords: PATINA Material, Material Extract, Image to Maps, PBR, seamless texture, texture maps."
license: MIT
---

# Scenario PATINA

## Overview

PATINA is a material family on Scenario. Its output is a flat surface with its PBR maps, never a
picture of an object or a scene. Three members reach that output from three starting points:

- from text, with variation and masked inpainting of a texture you already have;
- from a photo, pulling one named surface out of a scene and flattening it into a repeating tile;
- from a flat texture that exists, predicting its maps and leaving the texture unchanged.

Discover members with `search` (`target="models"`, `query="patina"`, `public=true`) and treat
`model_schema_get` as the contract. Connection and the core loop: see the `scenario` skill in this
repo; model-agnostic texture work and engine sizing: `scenario-textures`; applying sets to the
materials of a mesh in Blender: `scenario-patina-retexture`. If a sibling skill named here is
missing from your available skills, load it with `skill_get` (Scenario MCP) or ask the user to
install it (https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas
and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                                       | Member            | Trigger                                        |
| ----------------------------------------- | ----------------- | ---------------------------------------------- |
| Tileable material with maps from text     | Material          | `prompt` naming the material                   |
| Texture plus one map                      | Material, Extract | `maps: ["basecolor"]`                          |
| Variation of a texture you have           | Material          | `prompt`, `image`, `imageStrength`             |
| Repaint one region of a texture           | Material          | `prompt`, `image`, `mask`                      |
| Flat tileable material from a scene photo | Material Extract  | `image` plus a `prompt` naming the one surface |
| Maps for an existing flat texture         | Image to Maps     | `image`, `maps`                                |
| Larger maps                               | Material, Extract | `upscaleFactor` 2 or 4                         |
| Repeat on one axis only                   | Material, Extract | `tilingMode`                                   |

Member differences:

| Contract     | Material                               | Material Extract               | Image to Maps     |
| ------------ | -------------------------------------- | ------------------------------ | ----------------- |
| Capability   | `txt2img`, `img2img`                   | `img2img`                      | `img2img`         |
| Required     | `prompt`                               | `prompt`, `image`              | `image`           |
| `mask`       | yes, needs `image`                     | no                             | no                |
| Size         | 512 to 2,048 px, steps of 16           | the same                       | follows the input |
| Tiling       | `tilingMode`, `tileSize`, `tileStride` | the same                       | none              |
| `numOutputs` | 1 to 4                                 | 1 to 4                         | one set           |
| Prompt       | 2,048 characters, expansion on         | 2,048 characters, expansion on | no prompt         |

All three take `maps` (any of `basecolor`, `normal`, `roughness`, `metalness`, `height`; all five by
default; always an array) and `seed`. Each map is returned as its own image asset. `maps`, `width`,
`height`, `upscaleFactor` and `numOutputs` carry `cost_impact`, and on Image to Maps the `image`
does too: price the exact payload with `dry_run`.

## Settings that travel together

- `tileSize` follows the output size: 64 for about 512 px, 128 (default) for about 1,024 px, 256 for
  about 2,048 px. A 2,048 px request with the default 128 leaves the repeat window out of step with
  the texture.
- `tileStride` (default 64) is how far that window steps. Smaller than `tileSize` adds overlap and
  usually smoother seams. Larger is faster and can show a grid.
- `upscaleFactor` enlarges the predicted maps only, up to 8K from a 2,048 px texture. The base
  texture keeps its size. It is not an upscale of an input image.
- `tilingMode`: `both` (default), `horizontal` or `vertical`. Use one axis for planks, corrugation
  or a wall course that must not repeat vertically.
- `imageStrength` (0.01 to 1, default 0.6): higher changes the texture more. On Material Extract it
  sets how far the tile may drift from the photo while it is made tileable.
- `mask`: white is regenerated, black is kept. It needs an `image`.
- `numInferenceSteps` runs 1 to 8 and defaults to the maximum.
- `enablePromptExpansion` is on by default. Turn it off when the wording is deliberate.

Start at 1,024 px. At authoring time some 2,048 px runs failed (refunded) where the same payload
passed at 1,024, while other 2,048 px sets succeeded. When a large run fails, rerun at 1,024 and
raise the maps with `upscaleFactor`.

## Prompt the surface, never the object

Material prompts work when they describe one physical surface and nothing else: one call per
material (stone, plaster, wood, fabric, paper, metal foil, ground covers).

- Name the material and its finish: "aged lime plaster, fine mineral grain", "wet cobblestones",
  "brushed brass". Leave out objects, lighting and scenes.
- Put one finish in one material. "Mirror-polished steel with rust patches" came back as cloudy
  steel in every authoring-time run, with specks of rust or with large drips. For two contrasting
  finishes, make two materials and blend them with a mask that wraps at the edges. One
  authoring-time run did this locally: polished steel and rust, no visible seam.
- Do not name the product the material is for. A suede prompt written around a shoe came back as a
  whole sneaker.
- Say whether there is a pattern. A wood asked for without that came back as planks, and a road as
  tiled slabs. Ask for "a single continuous solid piece" when no joints are wanted.
- Look at the basecolor before using the set. In single runs a fresh sandstone read as creased paper
  and a travertine read as wood; both were replaced by a second run.
- On Material Extract the prompt only names which surface to take: "the brick wall", "the wooden
  floor". There is no mask. At authoring time one extraction was refused by the provider's content
  check. A room photo with the prompt "the floor" returned a flat top-down oak-plank tile with no
  perspective, no furniture, and no visible seam in a 2 by 2 tiling. Test your own photo before
  planning a batch.
- Image to Maps expects a flat texture or a straight photo of a surface. For a surface seen in
  perspective inside a scene, use Material Extract.

## Reading the maps

Identify each returned asset with `asset_get` and its `metadata.type`, never by position. At
authoring time the labels were `texture-albedo`, `texture-normal`, `texture-smoothness`,
`texture-metallic` and `texture-height`, plus the base texture on the generating members.

- The roughness request comes back labeled smoothness, and the label does not settle which way the
  values run. At authoring time, on Material sets of steel with rust, one map had rust bright and
  steel dark (176 against 46: roughness), and another had them 10 levels apart, too flat to tell. An
  Image to Maps run on brick looked like smoothness. On each set, measure the map at two finishes
  you know (polished against matte). Invert only when the polished one is clearly brighter. When
  they are close, the map does not separate them: set each finish from a color mask instead.
- The schema says clearing every map skips the PBR step and returns the texture alone. An
  authoring-time run disagreed: an empty `maps` list on Material Extract returned six assets, the
  five maps and the base texture. Count what comes back.
- A one-entry list is honored: `maps: ["basecolor"]` returned the base texture
  (`inference-txt2img-texture`) and `texture-albedo`. To keep the texture alone, send one map and
  ignore it. `dry_run` prices fewer maps lower.
- Metalness can be wrong both ways. On Image to Maps a pearl surface can read as metal, and all four
  steel-with-rust Material runs, and one of plain polished steel, returned a metallic map black at
  every pixel. Check it, and when it is wrong rebuild the metal mask from color. Drop `metalness`
  from `maps` for surfaces that are plainly dielectric.
- Image to Maps derives usable normal maps from existing color textures.

## Worked example: a cobblestone set for a street scene

1. `search` with `target="models"`, `query="patina"`, `public=true`. Take the Material member, e.g.
   `model_patina-material` (a live hit at authoring time: re-discover each session). With no hit,
   stop and report.
2. `model_schema_get` on the Material member. Read the size bounds, the `maps` values and the
   `tileSize` note.
3. `model_run` with `dry_run=true` and
   `parameters={"prompt": "wet granite cobblestones, rounded worn tops, dark mortar joints, flat, evenly lit, seamless", "width": 1024, "height": 1024, "tileSize": 128, "maps": ["basecolor", "normal", "roughness", "height"], "enablePromptExpansion": false, "seed": 41}`.
   Metalness is left out: stone is not metal. No upload is needed for text. Unattended, start billed
   work only inside a budget or count the task states; otherwise report the estimate and stop.
4. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` on the job id,
   re-called with `pending_job_ids` on timeout, never a second `model_run`.
5. `asset_get` each returned asset and map `metadata.type` to its role. `asset_display` the
   basecolor: check that it is a flat surface and that the stones are the size intended.
6. `asset_display` the smoothness-labeled map. Wet stone tops are the smooth finish: dark there
   means roughness values, bright means smoothness. Settle it before wiring.
7. For 4K maps, repeat the same payload and `seed` with `"upscaleFactor": 4` after a new `dry_run`,
   under the same unattended rule, and wait as in step 4. For a wall course that repeats sideways
   only, set `"tilingMode": "horizontal"`.
8. `asset_download` each map and name the files by role.

## When to pick this family, when to look elsewhere

Two lanes make a texture, and `recommend` orders them for the request at hand:

- Purpose-built, this family: a full map set per call, seamless by construction, a fixed output
  shape for a batch or a pipeline step.
- General-purpose image members: a color texture with art direction, a stylized or hand-painted
  look, a motif or lettering in the surface. The maps then come from Image to Maps as a second step.

Call `recommend` with `capability="txt2img"` (or `"img2img"` for a source texture) and the user's
words about the material, then `dry_run`. A set can keep this family's maps and take one finish's
color from another member. When the look matters, run the same brief on both lanes once.

Look elsewhere when the request is one of these:

- a picture of an object;
- a texture painted onto a specific mesh with its UVs: `recommend` with capability `3d23d`;
- a base texture above 2,048 px;
- an upscale of an existing color texture.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `asset_get` each returned asset and read `metadata.type`; count them against the maps you asked
  for (one extra for the base texture on the generating members).
- Look at the basecolor once for a flat surface with no perspective, furniture or lighting gradient.
- Tile the base texture 2 by 2 with PIL and look at the join for a seam.

## What you can control and keep consistent

- **Maps** (`maps`, always an array): choose which of the five PBR maps come back, the same list for
  every material of a set (see Reading the maps).
- **Image and mask** (`image`, `mask` on Material): vary a texture you have, or repaint only the
  white area.
- **Image strength** (`imageStrength`): how far a variation, or an extracted tile, may move from its
  source.
- **Surface named in the prompt** (`prompt` on Material Extract): which surface of a photo becomes
  the tile.
- **Tiling axes and window** (`tilingMode`, `tileSize`, `tileStride`): repeat on both axes or one,
  matched to the output size (see Settings that travel together).
- **Seed** (`seed`): the same payload and seed rerun with `upscaleFactor` gives larger maps of the
  approved set.

## Related skills

- `scenario-patina-retexture`: when an existing GLB or Blender scene must be retextured with PATINA
  maps per material, geometry untouched.
- `scenario-textures`: for model-agnostic texture work and engine sizing.
- `scenario-image-editing`: when an existing color texture needs upscaling.

## Common mistakes

- Leaving `tileSize` at 128 on a 2,048 px set. Match it: 256.
- Expecting `upscaleFactor` to enlarge the base texture or an input image. It enlarges the maps.
- Passing one map as a bare string. `maps` is an array, and a bare value is ignored.
- Sending a `mask` without an `image`, or painting the kept area white. White is regenerated.
- Naming an object or a scene in a material prompt. The result stops being a flat surface.
- Wiring the smoothness-labeled map as roughness, or inverting it, without looking at it first.
- Trusting metalness, on pearl, glazed or wet non-metals and on bare metal alike. Check it.
- Sending a scene photo to Image to Maps. Flatten the surface with Material Extract first.
- Mapping outputs by order. Read `metadata.type`.
- Re-running because `jobs_wait` timed out. Re-call it with `pending_job_ids`.
