---
name: scenario-sperid
description: "Use when turning one image into a 3D asset with Sperid Labs Idol models on Scenario via MCP: a Gaussian splat of a single object, a textured mesh from one image, roughness and metallic maps, a rigged character or creature with skeleton and skin weights, built-in walk, run, jump or idle loops in the same run, or choosing between Idol, Idol Max and Idol Max Turbo. Keywords: Sperid Labs, Idol, Idol Max, Idol Max Turbo, img23d, image to 3D, object splat, auto-rig, animated GLB, PBR."
license: MIT
---

# Scenario Sperid

## Overview

Idol, Sperid Labs' 3D family on Scenario, turns one image of one subject into a 3D asset. The base
member returns a Gaussian splat of a single object. The Max members go further in the same call: a
textured mesh, optional roughness and metallic maps, an optional skeleton with skin weights, and up
to four looping clips written into the rigged mesh.

No member takes a text prompt, several views, an existing mesh, a face count or a topology choice.
The picture is the whole brief.

Discover members with `search` and treat `model_schema_get` as the contract. Connection and the core
loop: see the `scenario` skill in this repo; model-agnostic 3D work (viewer, capture, engine
import): the `scenario-3d` skill. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                              | Member                   | Inputs                                      |
| -------------------------------- | ------------------------ | ------------------------------------------- |
| One image to an object splat     | Idol                     | `image`                                     |
| One image to a textured mesh     | Idol Max, Idol Max Turbo | `image`                                     |
| Add roughness and metallic maps  | Idol Max, Idol Max Turbo | `image` + `enablePbr: true`                 |
| Also return a rigged mesh        | Idol Max, Idol Max Turbo | `image` + `rig: true`                       |
| Write looping clips into the rig | Idol Max, Idol Max Turbo | `image` + `rig: true` + `animations: [...]` |

Settings:

| Parameter           | Idol                                 | Idol Max and Idol Max Turbo                |
| ------------------- | ------------------------------------ | ------------------------------------------ |
| `image`             | one file, 30 MB at most              | same                                       |
| `imageType`         | `synthetic` (default), `real`        | same                                       |
| `numGaussians`      | 32,768 to 1,048,576, default 262,144 | same range, for the intermediate splat     |
| `numInferenceSteps` | 1 to 50, default 50                  | same                                       |
| `guidanceScale`     | 0 to 10, default 3                   | same                                       |
| `seed`              | yes                                  | yes                                        |
| `meshResolution`    | absent                               | 128, 256, 512, 768, 1024 (default), 1536   |
| `enablePbr`         | absent                               | off by default, `cost_impact`              |
| `rig`               | absent                               | off by default, `cost_impact`              |
| `animations`        | absent                               | `walk`, `run`, `jump`, `idle`, needs `rig` |

Idol Max and Idol Max Turbo share one schema, defaults included. The difference is the tier: Turbo
is the faster one by name. `dry_run` both on the same payload and read speed off a first run. No
member has an output count or a format selector: read the delivered file type from `asset_get`.

## One subject, and say what kind of picture it is

- Send a clear image of ONE object, character or creature. The background is removed automatically,
  so a separate cutout step is not needed. Scenes, clutter and several objects are the stated wrong
  inputs.
- Set `imageType` to match the source. `synthetic` is for renders and generated images and crops
  tight. `real` is for photographs and crops looser. The default is `synthetic`: a photo sent
  without changing it gets the tight crop.
- A subject from a text idea takes two steps. `recommend` with `capability="txt2img"` and the user's
  words makes the concept image, isolated on a plain background, then this family meshes it.
- The hidden sides are invented from one view. When the back matters, generate candidates with
  different `seed` values and keep one.

## Splat or mesh

The base member returns a splat and no polygon mesh. A splat renders in a splat viewer or an engine
with a splat renderer. It cannot be rigged, remeshed, UV-unwrapped or 3D-printed. Pick it for a
view-only object or a proxy. `numGaussians` trades detail against file weight and is rounded down to
a multiple of 32.

The Max members return a polygon mesh with a base color texture. Pick them whenever the asset must
be edited, rigged or imported as geometry. On these members the splat is an intermediate step and
`numGaussians` trades detail against time.

## The speed and detail ladder

- `numInferenceSteps`: fewer steps run faster and lose some detail. Lower it for a draft.
- `meshResolution`: lower values are faster and coarser. The schema states that values above 1024
  mostly add time. Stay at 1024 or below unless a first result lacks surface detail.
- `guidanceScale` sets how strictly the object follows the image. Leave the default until a result
  drifts from the picture.
- Fix `seed` when comparing settings, so only the setting changes.
- `enablePbr` and `rig` carry `cost_impact`. Approve the plain mesh first, then rerun with the same
  `seed` and the options on.

## Rig and loops in the same run

- `rig: true` also returns the mesh with a skeleton and skin weights. It is built for characters and
  creatures: bipeds, quadrupeds, winged or tailed subjects. A rigid prop gets an unusable skeleton:
  leave `rig` off for props.
- `animations` requires `rig`. Pass an array even for one clip. The four names are fixed: `walk`,
  `run`, `jump`, `idle`. The clips are made to loop, and the engine turns looping on.
- A clip the skeleton cannot play is left out without an error. Walk, run and jump need legs. Count
  the clips in the returned file before promising them.
- `enablePbr` adds roughness and metallic maps and leaves the base color unchanged.
- There is no skeleton choice, no custom motion and no retargeting input. Those are other members'
  jobs.

## When to pick this family, when to look elsewhere

Two lanes cover a rigged, moving character from one image. This family is the single-call lane:
mesh, texture, rig and stock loops with almost no decisions. The other lane chains separate members:
a generator, then a rigging member, then a motion member, each with its own controls.

Hard limits that send the job elsewhere:

- A text prompt as the only input, or several views of the subject.
- A face count target, quads, or a low-poly budget set at creation.
- A motion outside the four loops, or a specific skeleton standard. An instruction rigger can add a
  named clip to the rigged file (`scenario-rigging`).
- A new texture, rig or remesh on a mesh that already exists.
- A whole scene or several objects in one picture.

For each, call `recommend` with the capability (`img23d`, `txt23d` or `3d23d`) and the user's own
words, then `dry_run` on the real asset. When the single call and a chain are close and the output
matters, run both on the same image and compare in the viewer. Unattended, only inside the task's
budget or count; otherwise report both prices.

## Worked example: a creature with idle and walk loops

1. `search` with `target="models"`, `query="sperid idol"`, `public=true`. Take the Turbo member,
   e.g. `model_sperid-labs-idol-max-turbo` (a live hit at authoring time: re-discover each session).
   With no hit, stop and report.
2. `model_schema_get` on that id. Confirm `rig`, `animations` and the `meshResolution` values.
3. `upload_asset` the creature image (see the `scenario` skill): one subject, full body, limbs
   visible.
4. Draft: `model_run` with `dry_run=true` and
   `parameters={"image": "asset_x", "imageType": "synthetic", "meshResolution": 512, "numInferenceSteps": 25, "seed": 7}`.
   Report the price. Unattended, run only inside the task's budget (draft and final), else stop
   here. Run it with `wait=false` and `jobs_wait` on the job id. On timeout, call `jobs_wait` again
   with `pending_job_ids`, never a second `model_run`.
5. `asset_display` the mesh and turn it. Reject on a fused limb or a wrong back, and change the
   `seed`.
6. Final: same image and `seed` with
   `"meshResolution": 1024, "numInferenceSteps": 50, "enablePbr": true, "rig": true, "animations": ["idle", "walk"]`,
   `dry_run=true` first since two options carry `cost_impact`, then `wait=false` and `jobs_wait`.
7. `asset_display` the result, play each clip, and confirm both clips exist. `asset_download` to
   save.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- Two GLBs come back and the first is the plain mesh with no skeleton: pick the rigged one by its
  skins and animations.
- One load of the rigged GLB (`trimesh`, `pygltflib` via
  `uv run --managed-python --with trimesh==5.2.6 --with pygltflib==1.16.5`): the delivered face
  count to report (no field sets it), joints in `gltf.skins` (22 in one run, 35 on a fox) and skin
  weights summing to 1.
- Clips: names, frame counts and lengths in `gltf.animations` (they vary by subject: idle 2.54 s and
  1.63 s, walk 1.67 s and 0.96 s in two runs). Equal first and last keyframes mean the clip can loop
  without a jump. glTF stores no loop flag: turn looping on in the engine and watch the seam.
- Look at frames of each clip: on the fox the rig drove the tail as a leg, so one hind leg stayed
  still in the walk and the tail tip tore. That needs a new rig or a fix in a DCC. The draft cannot
  show this, since it has no rig.
- With `enablePbr`, read the metallic map: it was 1.0 all over the fox's fur. Set metallic to 0 in
  the engine for fur, skin or cloth.
- Gaussian PLY: the `vertex` element count equals the Gaussian count asked (32,768) and there is no
  `face` element.

## What you can control and keep consistent

- **The source image** (`image`, one subject): the picture is the whole brief; the same image gives
  the same subject across draft and final.
- **Image type** (`imageType`: `synthetic` or `real`): fits the crop to a render or a photo.
- **Rig** (`rig` on Idol Max and Max Turbo): adds a skeleton and skin weights to a character or
  creature mesh.
- **Loops** (`animations`, up to four of `walk`, `run`, `jump`, `idle`, needs `rig`): stock looping
  clips written into the rigged mesh in the same run.
- **Seed** (`seed`): rerun an approved draft with the same image and seed at final settings, PBR and
  rig on (see The speed and detail ladder).

## Related skills

- `scenario-rigging`: when the rigged file needs a clip outside the four loops, such as an attack,
  or a mesh needs a rig, retargeting or a named skeleton standard.
- `scenario-tripo`: when a text prompt, several views, quad topology or a face budget drive the
  build.

## Common mistakes

- Sending a scene or several objects: the family expects one subject.
- Leaving `imageType` at `synthetic` for a photograph.
- Asking the base member for a mesh: it returns a splat only.
- Setting `animations` without `rig: true`.
- Passing `animations` as a bare string: it is ignored. Pass an array.
- Rigging a rigid prop: the skeleton comes back unusable.
- Promising walk, run or jump on a subject without legs: the clip is left out.
- Raising `meshResolution` to 1536 by default: it mostly adds time.
- Looking for a face count or topology field: none exists. Reduce or retopologize afterward with a
  member found through `recommend` and `capability="3d23d"`.
