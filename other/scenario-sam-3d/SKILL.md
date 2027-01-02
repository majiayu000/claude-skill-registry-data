---
name: scenario-sam-3d
description: "Use when lifting 3D out of a single photo with Meta's SAM 3D models on Scenario via MCP: reconstructing chosen objects from a scene photo as separate meshes, selecting them by noun phrase, mask, points or boxes, recovering a full-body human mesh in the pose held in the photo, or placing the body and an object from the same photo into one scene at matching scale. Keywords: SAM 3D, SAM3D Objects, SAM3D Human Body, SAM3D Align, img23d, 3d23d, photo to 3D, human mesh recovery, pose."
license: MIT
---

# Scenario SAM 3D

## Overview

SAM 3D, Meta's family on Scenario, rebuilds what one photograph shows. One member lifts selected
objects out of a scene photo, each as its own mesh. One member returns a full-body human mesh in the
pose held in the photo. A third member generates nothing: it places the body mesh, and optionally an
object mesh, in the space of the photo they both came from.

The family starts from an ordinary photo with a real background, and from a selection inside it. It
has no quality tier, no face count, no texture setting and no file format selector.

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

| Job                                    | Member           | Inputs                              |
| -------------------------------------- | ---------------- | ----------------------------------- |
| Chosen objects of a photo to meshes    | SAM3D Objects    | `image` + one selection (see below) |
| Person in a photo to a posed body mesh | SAM3D Human Body | `image`, nothing else               |
| Body mesh placed in the photo's space  | SAM3D Align      | `image` + `bodyMesh`                |
| Body and object combined in one scene  | SAM3D Align      | `image` + `bodyMesh` + `objectMesh` |

Selection inputs on the objects member, used when no mask is given:

| Input          | Shape                                                        | Cap            |
| -------------- | ------------------------------------------------------------ | -------------- |
| `mask`         | array of mask images, one per object                         | not stated     |
| `prompt`       | short noun phrase ("chair", "wooden lamp")                   | 120 characters |
| `pointPrompts` | rows of `x`, `y`, `label` (1 include, 0 exclude), `objectId` | 4 rows         |
| `boxPrompts`   | rows of `xMin`, `yMin`, `xMax`, `yMax`, `objectId`           | 4 rows         |
| nothing        | the whole image is used                                      |                |

`seed` exists on the objects member only. The align member takes optional `bodyMask` and
`focalLength`.

## Select the object, then lift it

- **Masks win.** When `mask` is given, the other selection inputs are not used. Pass an array even
  for one mask, one mask per object.
- **Noun phrase, not a sentence.** `prompt` names the thing: "ceramic vase", not "the vase on the
  left of the table that I want". It is capped at 120 characters.
- **Points and boxes carry `objectId`.** Rows that share an `objectId` describe one object. Each
  distinct `objectId` comes back as a separate mesh. Leave it blank for a single object.
- **Exclude with label 0.** A point with `label: 0` pushes the selection away from that spot, which
  separates an object from what it touches.
- **Coordinates** are measured from the left and top edges of the image. The schema does not state
  the unit. Read the image size from `asset_get`, send pixel values on a first run, and check the
  result before a batch.
- **Nothing selected means everything.** With no mask, prompt, point or box, the whole image is
  used. That is rarely the intent on a scene photo.
- **Precise cut.** When a noun phrase picks the wrong instance, make the mask first: `recommend`
  with `capability="img2img"` and "segment the object as a mask", then pass it in `mask`. When
  several look alike, pick a segmentation member that takes a point or a box: a name repeats the
  same mistake. Working format for `mask`, seen in one run: an 8-bit RGB PNG, white object on black,
  the same width and height as `image`, with both at about 1 megapixel (1248 x 832 in that run).
  Sent with `mask: ["asset_mask"]` and `seed` 7, it returned one GLB of 10,074 faces, one mesh, 1.07
  x 0.47 x 0.54: the sofa of a room photo, where the noun phrase route had returned 14 meshes. The
  same mask at the photo's full 2,496 x 1,664 failed twice with the hint "input images have
  incompatible dimensions", first as the 1-bit PNG a segmentation member returned, then as 8-bit
  RGB. At authoring time an 8-bit grayscale PNG upload and its RGB twin became one asset. So: resize
  the photo to about 1 megapixel, resize the mask to match (nearest neighbor, then threshold),
  convert it to RGB, upload both. For a combined scene, do this before the body run and use the
  resized photo in all three steps. Do not retry the full-size pair: it fails the same way.

The schema does not state whether object meshes come textured, their face count, or whether several
objects keep their positions relative to each other. One run with the prompt "chair" on a cafe photo
returned a single GLB of 153,848 faces holding 14 separate meshes, each with its own material and
texture image, in positions spread over about 1.9 by 2.5 m. About eight were chair sized; the others
were small items such as condiment holders, so a noun phrase picks several instances and some
neighbors. Open the first result with `asset_display` and read it before relying on any of this.

## The body member reads a pose

The human body member has one field. It returns a body mesh in the pose the person holds in the
photo. Use it to capture a pose or a body proportion from a reference photo, or as the body half of
a person and object scene.

- It is built for people. Send anything else to the objects member.
- A real person's photo needs that person's consent. Unattended, when the task does not state it,
  stop and report.
- The schema describes "body meshes" in the plural and states no person count. Send one clearly
  visible person, and test a group photo before relying on it.
- One run on a standing man in a raincoat returned a GLB of 36,874 faces with vertex colors, no UVs,
  no material, no skeleton and no animation.
- That mesh was a bare unclothed body with a uniform color, arms down and the torso turned as in the
  photo.
- No focal length was in the asset or job metadata, and the result came as two identical assets: use
  either.
- No texture, skeleton, rig or motion output is stated. A posed mesh is a static shape: to animate
  it, `recommend` a rigging member with `capability="3d23d"`.
- The pose cannot be asked for in words. It comes from the photo only.

## Align: one photo, two meshes, one scene

The align member registers meshes against the depth it estimates from the original photo. It is the
third step of a chain and takes this family's outputs by contract.

1. Run the human body member on the photo. Keep the mesh, and the focal length if the result's
   metadata carries one.
2. Run the objects member on the same photo for the object the person touches. Keep the `.glb`.
3. Run the align member with the same `image`, the `bodyMesh`, and the `objectMesh` for a combined
   scene. Pass `focalLength` when you have it: otherwise it is estimated. Pass `bodyMask` when
   several people are in frame: otherwise the full image is used.

Without `objectMesh` the run places the body alone. One body mesh goes in per run. Use the same
photo for all three steps: a crop or a resize between steps breaks the registration.

## When to pick this family, when to look elsewhere

Two lanes turn a picture into 3D. This family is the reconstruction lane: an unprepared photo, a
selection, and what the camera saw. The other lane is the image-to-3D generators that take an
isolated subject and expose geometry tiers, face counts and texture settings.

Hard limits that send the job elsewhere:

- A face count, quads, a low-poly budget or a texture resolution must be set.
- The input is text, a concept render on a plain background, or several views of one subject.
- A rigged or animated character is the deliverable.
- A walkable environment or a splat is wanted.

For each, call `recommend` with the capability (`img23d`, `txt23d` or `3d23d`) and the user's own
words, then `dry_run` on the real asset. When a clean isolated image of the object exists, run this
family and a generator on it and compare in the viewer before choosing.

## Worked example: a person on a chair, as one scene

1. `search` with `target="models"`, `query="sam3d"`, `public=true`: the body, objects and align
   members, e.g. `model_meta-sam-3d-objects` (a live hit at authoring time: re-discover each
   session). With no hit, stop and report.
2. `model_schema_get` on each of the three members.
3. `upload_asset` the photo once (see the `scenario` skill). Reuse that asset id in every step.
4. Body: `model_run` on the body member with `dry_run=true` and
   `parameters={"image": "asset_photo"}`, then report the estimate. Unattended, run only inside the
   task's budget (all three steps), else stop here. Real run with `wait=false` and `jobs_wait`. On
   timeout, call `jobs_wait` again with `pending_job_ids`, never a second `model_run`.
5. Object: `model_run` on the objects member with
   `parameters={"image": "asset_photo", "prompt": "wooden chair", "seed": 7}`, `dry_run=true` first,
   then the same wait loop.
6. `asset_display` both meshes. Confirm the chair is the right one and the pose matches the photo.
7. Align: `model_run` on the align member with
   `parameters={"image": "asset_photo", "bodyMesh": "asset_body", "objectMesh": "asset_chair"}`,
   `dry_run=true` first, then the same wait loop.
8. `asset_display` the combined scene and check contact: hips on the seat, feet on the floor plane.
   Measure it on the GLB, which holds body and object as two meshes: in one run the body came back
   about 1.3 times too large for the chair, through the seat, feet below the chair legs. No field
   corrects that: scale and move the body in a DCC, or report the gap.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- One open of the GLB with `trimesh` and `pygltflib`
  (`uv run --managed-python --with trimesh==5.2.6 --with pygltflib==1.16.5`) for Objects: the number
  of meshes (one per `mask` or `objectId`; a noun phrase gave 14), their extents against what the
  photo shows, materials and images present, no skin.
- Human Body, same read: faces (36,874 seen), vertex colors and no UVs, skins 0, animations 0.

## What you can control and keep consistent

- **Which object** (Objects `prompt` noun phrase, `pointPrompts`, `boxPrompts`): pick objects by
  name or position; rows sharing an `objectId` make one mesh; see "Select the object, then lift it".
- **Mask per object** (Objects `mask`): one mask decides each object exactly, the route when a noun
  phrase picks neighbors too.
- **Pose from the photo** (Human Body `image`): the body mesh holds the pose in the picture; the
  pose cannot be asked in words.
- **One shared scene** (Align `bodyMesh`, `objectMesh`, `bodyMask`, `focalLength`): body and object
  placed in the photo's space, the camera set instead of estimated; the same photo at every step.

## Related skills

- `scenario-tripo`: when a face count, quad topology or low-poly budget must be set on a clean
  isolated image.
- `scenario-rigging`: when the body or object mesh must be rigged or animated.
- `scenario-3d`: for the viewer comparison and engine import.

## Common mistakes

- Writing a full sentence in `prompt`: it takes a short noun phrase.
- Sending no selection on a scene photo: the whole image is reconstructed.
- Expecting two meshes from rows that share one `objectId`: give each object its own.
- Passing `mask`, `pointPrompts` or `boxPrompts` as a bare value: pass arrays.
- Adding a prompt next to a mask and expecting both to apply: masks take over.
- Sending an animal or a prop to the body member.
- Aligning meshes that came from different photos, or from a cropped copy.
- Feeding the align member a mesh from outside this family.
- Promising textures, a rig or a face count before a first result has been opened.
