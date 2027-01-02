---
name: scenario-tripo
description: "Use when creating or processing 3D assets with Tripo models on Scenario via MCP: image-to-3D from one image or front, left, back, right views, text-to-3D, a low-poly mesh built to a face budget, quad topology, dense meshes for print or render, retexturing a mesh from a prompt or image, retopology, UV unwrap, splitting a mesh into parts, LEGO or voxel restyle, rigging a biped or creature with a preset clip. Keywords: Tripo P2, 3.1, H3.5, Smart Low Poly, PBR, delight, GLB, FBX."
license: MIT
---

# Scenario Tripo 3D

## Overview

Tripo on Scenario is two generator lines plus a set of mesh tools. The low-poly line builds a mesh
natively to a face budget, for games and rigging. The dense line builds a high-detail mesh, for
print, render and close-ups, or as a bake source. The tools take a finished mesh and do one job
each: texture, retopology, UV unwrap, part split, geometry restyle, rig with a preset clip. Work
runs as a pipeline: each stage is its own `model_run`, and the tool members take the 3D asset id of
the previous stage in `model`.

Discover members with `search` and treat `model_schema_get` as the contract: members rotate, and the
two lines disagree on defaults as basic as `pbr`.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic 3D work (viewer,
capture, engine import): the `scenario-3d` skill. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                         | Member                                  | Trigger and limits                                                         |
| --------------------------- | --------------------------------------- | -------------------------------------------------------------------------- |
| Low-poly mesh to a budget   | P2: image, Multi View, Text to 3D       | `faceLimit` 48 to 50,000 (25,000 with `quad`); `pbr` off by default        |
| Dense mesh, quads available | 3.1: image, Multi View (no text member) | up to 2,000,000 faces; `quad` caps at 150,000; `smartLowPoly`              |
| Densest mesh                | H3.5: image, Multi View, Text to 3D     | up to 5,000,000 faces with detailed geometry; no `quad`, no `smartLowPoly` |
| Parts at creation           | 3.1 and H3.5 generators                 | `generateParts`: pieces come untextured; not with `quad`                   |
| Texture or retexture a mesh | Texturing                               | `model` + `prompt` or `imagePrompt`; geometry kept, whole surface redone   |
| Rebuild topology            | Retopology v3                           | `model`, `faceLimit` 500 to 20,000 (10,000 with `quad`), `smartUv`, `bake` |
| New UVs, same topology      | Smart UV                                | `model` of 80,000 triangles or fewer; `bake` keeps the texture             |
| Split a mesh into parts     | Segmentation v2                         | `model`, `segmentationGranularity`, or a guide `image` that overrides it   |
| Regional geometry edit      | Mesh Edit                               | `model`, `image`, a bounding box; the output is untextured                 |
| Geometry restyle            | Stylization                             | `model`, `style`: `lego`, `voxel` or `voronoi`                             |
| Rig a humanoid, preset clip | Rigging 1.0 [Biped]                     | `model`, `animation` from 11 `biped:` clips, or empty for the rig alone    |
| Rig a creature, preset clip | Rigging 2.5                             | `model`, `rigType` (six body types), one clip per type, none for `avian`   |

Shared generator inputs: `texture`, `textureQuality` (`fast`, `standard`, `detailed`, `extreme`),
`pbr`, `delight`, `faceLimit`, `autoSize`, `seed`, `textureSeed`, and `quad` on P2 and 3.1 only.
Image members add `textureAlignment` and `orientation`. Multi View members take `frontImage` plus at
least one of `leftImage`, `backImage`, `rightImage`, as separate files. Text members take `prompt`
(1,024 characters) and `negativePrompt` (255).

Replaced members: a hit tagged `Deprecated` carries `deprecated:<successor id>`; run the successor.

| Old member         | Successor             |
| ------------------ | --------------------- |
| 3.0, 3.0 Multiview | H3.5, H3.5 Multi View |
| P1, P1 Multi View  | P2, P2 Multi View     |
| Retopology (first) | Retopology v3         |

## The reference image is the only steering

Image and Multi View members have no prompt. Everything is decided in the pictures:

- Send one subject, whole, on a plain background. Multi View inputs and the low-poly image member
  expect an isolated subject: remove a busy background first.
- No member has a pose input. A character headed for rigging needs a T-pose or A-pose in the image,
  full body included. A waist-cropped picture gave a waist-cropped mesh.
- A single image leaves the back, underside and hidden parts to invention. When they matter, use a
  Multi View member. `leftImage` is the subject's own left side (90 degrees), not the viewer's.
  Views must agree on pose. There is no top or bottom slot, and one turnaround sheet is not a set of
  views: slice it first.
- Fix the design at the image stage. An anatomy error in the reference is rebuilt in the mesh.
- Text members run an internal text-to-image stage (`imageSeed`) that is never returned. For control
  over the design, generate the image yourself and run the image member. When you do prompt, write
  object, style, material, then context, one subject per run. Asking for a neutral T-pose in the
  prompt returned arms-out geometry at authoring time.

## Budget and texture settings

- Pick the line by destination. Low-poly for real-time assets and characters to rig. Dense for
  print, render and close-ups: its output is too heavy for an engine as is.
- `faceLimit` is the setting that matters on the low-poly line. Set it per asset or per part, never
  leave the default for a kit. The result tracks it loosely: runs at authoring time landed from 4
  percent under to 16 percent over, and Smart Low Poly up to 88 percent over. Count faces on the
  returned file when an engine cap applies.
- A different budget is a different construction, not a denser copy. When topology matters, run two
  or three budgets with `texture` and `pbr` off, keep the lowest that holds the shape, then pay for
  texture.
- `quad` returns FBX and lowers the ceiling. Use it for meshes that will be rigged or edited by
  hand; triangles are fine for static props. Quads do not guarantee animation-grade edge loops.
- `pbr` is off by default on the low-poly line and on by default on the dense line. On the low-poly
  line, turning it on also turns `texture` on. For geometry only, set both to false.
- `delight` (on by default) removes the reference's baked light. Leave it on for anything lit in an
  engine.
- `textureQuality` and `geometryQuality: "detailed"` carry `cost_impact`. Pick the texture level by
  camera distance and `dry_run` the exact payload before a batch.
- Scale and facing are not reliable. `autoSize` targets meters, yet an object described as 90 mm
  came back about 1 m long, and the front axis differed between meshes of one set. Measure on
  import; `orientation: "align_image"` is the schema's lever for facing.

## Tools after generation

- Texturing is `model_tripo-v3-0-texturing` (titled 3.0, a live hit at authoring time: re-discover
  each session). No 3.1 texturing member was listed, so the 3.0 to H3.5 line above does not apply to
  it.
  - It takes exactly one of `prompt` or `imagePrompt`; `styleImage` needs one of them beside it.
  - It repaints the whole surface, with no mask and no part selector, and cannot add a part. A
    prompted repaint of a truck kept its geometry (28,714 faces against 28,898, same proportions).
  - To redesign a shape on the old volume, run a builder with "keep the bounding box" and check the
    extents on the file.
  - Use it as the second step of a geometry-first run or for color variants on one mesh.
  - The `imagePrompt` must show the same subject as the mesh. One run on a 199,902-triangle baton
    with its own image kept the count and returned base color, normal and metallic-roughness maps at
    2048 by 2048, close to the reference wood. A knight picture on a different figure came back as
    dark clothing.
- Retopology v3 always rebuilds, and stops at 20,000 faces. `smartUv: true` unwraps in the same run,
  and `bake` carries the old texture across. A 28,898-triangle textured mesh asked for 5,000 came
  back at 5,087, texture intact. A 389,890-triangle dragon asked for 10,000 came back at 10,257 in
  one call. Turn `bake` off on an untextured source.
- Smart UV keeps the topology and refuses more than 80,000 triangles. A dense mesh goes through
  Retopology v3 first, which can then unwrap by itself.
- Segmentation v2 cuts automatically at three granularity levels. It can free the wheels of a
  vehicle. The split can repack the texture into many maps and warp a part: inspect every piece.
  `generateParts` splits only at creation.
- Rigging has no field for markers or joint positions: the model places every joint, and no member
  took placed joints at authoring time. Rig, then move the joints in a DCC where placement matters.
  One run of 1.0 [Biped] with `animation` `biped:walk` on a knight gave 41 joints and one 2.37 s
  walk clip.
- Every tool takes one mesh per run. For a set of assets, loop one run per asset (Texturing for
  untextured meshes, Retopology v3 for heavy ones) and check each result.
- Rigging returns one clip per run. With `animation` set, only the animated file comes back unless
  `includeRiggedModel` is true. For several named clips in one file, use an instruction rigger
  (`scenario-rigging`) instead of merging runs. Preset clips may need retiming, and an idle can show
  head snapping: review each clip.
- The 1.0 [Biped] clips at authoring time: idle, walk, run, dive, climb, jump, slash, shoot, hurt,
  fall, turn.
- Rigid robots, an eight-legged spider and a character holding a staff failed the creature rig at
  authoring time: rig the body alone and attach rigid props to a bone later.

## When to pick this family, when to look elsewhere

Each tool job has two lanes. The purpose-built lane is the tool members above: fixed inputs, fixed
output, suited to volume and to a step inside a Scenario workflow. The general-purpose lane is the
3D builder members that take a mesh plus a written instruction. Call `recommend` with
`capability="3d23d"` and the job in `prompt` (`img23d` or `txt23d` for generation): its order and
prices move. When two candidates are close and the asset matters, run both on the same input.
Unattended, only inside the task's budget or count; otherwise report both prices.

Hard limits that send a job elsewhere:

- a remesh target above 20,000 faces, or a decimation that must hit an exact count;
- a clip outside the presets, or several named clips in one file (`scenario-rigging`);
- motion from text or video, retargeting your own clip, a named engine skeleton, finger control;
- a masked or per-part texture edit, or a regional change of geometry that keeps the texture;
- exact dimensions, watertight print constraints, or more than four views.

## Worked example: turnaround to a walking game character

1. `recommend` with `capability="img23d"` and the need (low-poly character, about 10,000 faces,
   front and back views). Take the low-poly Multi View member; if the list omits it, `search` its
   name. Stop and report on `no_match`.
2. `model_schema_get` with that id. `upload_asset` the front and back views: same A-pose, full body,
   plain background.
3. `model_run` with `dry_run: true` and
   `parameters={"frontImage": "asset_front", "backImage": "asset_back", "faceLimit": 10000, "texture": false, "pbr": false}`
   for the estimate. Unattended, run only inside the task's budget (all three stages), else report
   the price and stop. Run it with `wait=false` and `jobs_wait` with the job id. On timeout, re-call
   with `pending_job_ids`, never a second `model_run`.
4. `asset_display` the mesh. Check hands, feet and the back. If the form is wrong, change the views
   or the `seed`, not the texture.
5. Texture the kept mesh: `search` the Texturing member, `model_schema_get`, `dry_run`, then
   `model_run` with
   `parameters={"model": "<mesh asset id>", "imagePrompt": "asset_front", "pbr": true}` (the image
   of the same subject), `wait=false` and `jobs_wait`.
6. Rig it: `search` the biped rigging member, `model_schema_get`, `dry_run`, then `model_run` with
   `parameters={"model": "<textured asset id>", "animation": "biped:walk", "includeRiggedModel": true}`
   and `wait=false`.
7. `jobs_wait` (re-called with `pending_job_ids` on timeout), `asset_display`, then
   `asset_download`. Check scale, facing and face count on import.

## Check the result

Use what the job returns, then one local look at the file.

- Download a static mesh with `asset_download` and `format: "glb"`: without it, one run returned an
  AccessDenied XML file. Omit `format` for an animated file: the conversion resampled a 30 fps walk
  to 24 fps and broke its loop.
- One load with `trimesh` and `pygltflib`
  (`uv run --managed-python --with trimesh==5.2.6 --with pygltflib==1.16.5`): triangle count against
  `faceLimit` (and against the input for Texturing, which keeps it).
- Texture: `len(gltf.images)` and the average color of the base color image (the one
  `baseColorTexture` points to, not `images[0]`) against the reference; with `pbr` true on a metal
  subject, base color came out much darker in one run.
- Rigging: joint count of the skin (41 on biped) and animation length.

## What you can control and keep consistent

- **Views** (`frontImage`, `leftImage`, `backImage`, `rightImage`, Multi View members): each side
  follows your design (see "The reference image is the only steering").
- **Face budget** (`faceLimit`, `quad`, `smartLowPoly`; Retopology v3 adds `smartUv`, `bake`): one
  face count and topology for every asset of a kit.
- **Retexture** (`prompt` or `imagePrompt`, `styleImage`, Texturing): a new look on unchanged
  geometry, for color variants of one mesh.
- **Texture alignment** (`textureAlignment`, image members): the texture follows the picture or the
  shape.
- **Parts** (`generateParts` at creation; `segmentationGranularity` or a guide `image` on
  Segmentation v2): separate pieces, few or many.
- **Rig and clip** (`rigType`, `animation`, `includeRiggedModel`): the skeleton for the body type
  and one preset clip per run.

## Related skills

- `scenario-rigging`: when one file needs several named or custom clips, motion comes from text or
  video, or a named engine skeleton is needed.
- `scenario-3d`: for what all 3D families share.

## Common mistakes

- A prompt on an image member, or a casual pose sent to rigging: no member takes the first or
  reposes the second. Edit the reference image.
- The viewer's left in `leftImage`: the slot takes the subject's own left.
- `quad` with a `faceLimit` above the quad ceiling, or expecting GLB: quads return FBX.
- `generateParts` with `texture`, `pbr` or `quad` on: parts come untextured, triangles only.
- `pbr` left at its default on the low-poly line when the engine needs material maps, or
  `texture: false` beside `pbr: true` there: the job is billed as textured.
- `prompt` and `imagePrompt` together on Texturing: they exclude each other.
- Smart UV on a dense mesh, or Retopology v3 asked for 50,000 faces: both are refused by their caps.
- The biped rig on an animal, or the creature rig on a humanoid: each member has one body family.
- Several objects in one image: they share the budget and fuse.
- Text, logos and transparent glass in the reference: they fail as geometry. Remove them, or make
  glass opaque, and add them back downstream.
