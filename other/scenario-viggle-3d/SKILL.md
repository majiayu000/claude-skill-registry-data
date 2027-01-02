---
name: scenario-viggle-3d
description: "Use when making 3D character animation data or a rigged splat character with Viggle 3D models on Scenario via MCP: text to motion from a short movement prompt, markerless motion capture from a video, skeletal animation as GLB or FBX on a Mixamo or MetaHuman skeleton for retargeting in Blender, Maya, Unreal, or Unity, or a rigged Gaussian splat character from one full-body image. Keywords: Viggle Character 3D, Text to Motion, Video to Motion 3D, mocap, vsplat, joint set."
license: MIT
---

# Scenario Viggle 3D

## Overview

Viggle's 3D family on Scenario has three members, and none of them returns a polygon mesh. Two
return motion alone on a named skeleton: one from a text prompt (`txt23d`), one captured from a
video (`video23d`). The third builds the character itself from one image (`img23d`), as a Gaussian
splat skinned to a joint set. No member takes a mesh, rigs an uploaded model, or retargets inside
the run: retargeting onto your own rig happens afterward in a DCC.

Discover the members with `search` and treat `model_schema_get` as the contract. Connection and the
core loop: see the `scenario` skill in this repo; meshes, rigging, and model-agnostic 3D work:
`scenario-3d`; capture members that animate an uploaded mesh: `scenario-video-to-motion`. These
members return 3D data, never a rendered video. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

| Job                            | Member             | Required input | Returns                                 |
| ------------------------------ | ------------------ | -------------- | --------------------------------------- |
| Motion from a description      | Text to Motion     | `prompt`       | Animation on a skeleton, `glb` or `fbx` |
| Motion captured from a clip    | Video to Motion 3D | `video`        | Animation on a skeleton, `glb` or `fbx` |
| Rigged character from an image | Character 3D       | `image`        | Skinned Gaussian splat, optional PNG    |

Limits read from the schemas at authoring time (read them again before a run):

- Text to Motion: prompt of 1 to 400 characters; `duration` 3 to 60 seconds, default 5.
- Video to Motion 3D: video up to 100 MB with even width and height; `targetFps` 1 to 120, 25 when
  empty.
- Character 3D: one image up to 20 MB; `jointSet` `body`, `expression`, or `full`.
- No member has a seed. The motion members have no loop and no in-place switch, and Text to Motion
  has no frame rate field.
- Video to Motion 3D states no clip length cap, no people count, and no face or finger option. An
  absent cap is not a promise: capture a short clip first.
- `video` on the capture member and `enhance` on the character member carry `cost_impact`.

## Match the skeleton to where the motion lands

Both motion members share one `rig` field. Choose it from the destination, before the run:

| Destination                                    | `rig`            | Joints |
| ---------------------------------------------- | ---------------- | ------ |
| Your own rigged character, retargeted in a DCC | `mixamo`         | 50     |
| A splat character made with `jointSet: "full"` | `metahuman`      | 441    |
| A splat character made with `jointSet: "body"` | `metahuman_body` | 86     |

- The `expression` joint set (119 joints, body and face) has no matching `rig` value. Choose it only
  when the motion comes from elsewhere.
- Pick `outputFormat` in the run: `fbx` for Blender, Maya, Unreal, or Unity, `glb` for general use.
- On one authoring-time run with `rig: "metahuman_body"` and `outputFormat: "fbx"` the file held one
  armature with 85 bones (the table says 86), no mesh, and one 75-frame action at 25 fps for
  `duration` 3. With `rig: "mixamo"` and `glb` the file held a template figure too (a 28,272-face
  surface plus a joint-marker mesh, three skins of 64 to 65 joints) beside a 53-channel clip:
  inspect the file, and leave any figure out when retargeting onto the user's rig.

Mixamo output from both motion members retargets onto a character rig in Blender. Plan a cleanup
pass after the retarget: check the frame rate, grounding, foot rotation, and hands rolled a quarter
turn. Set `targetFps` to the project frame rate on the capture member.

## Motion prompts and capture footage

**Text to Motion.** Describe the movement only: actions, direction, pacing, and the body parts
involved. The schema's own example is "walks forward, then jumps and waves." It gave no jump in two
authoring-time runs. At 3 s: a continuous walk and a raised hand, pelvis height between 0.98 and
1.05. At `duration` 8 with `guidanceScale` 12 and "jumps high with both feet": the Hips rose
steadily to 4.0 (glTF units) by 4.4 s and never came back, with the right arm raised from 4.8 s.
This member does not deliver a jump or any flight phase: walks, turns and arm actions arrive, so do
not promise a jump. For one, capture a clip that contains it with Video to Motion 3D (not tested on
a jump), or call `recommend` for a motion member outside this family. The member has no character or
scene input, so spend the 400 characters on movement.

- `guidanceScale` (0 to 30, default 5) sets how strictly the motion follows the prompt.
- `smooth` is on by default. Turn it off to keep sharper movement.
- A loop or an in-place cycle is not a setting: build it in the DCC.

**Video to Motion 3D.** There is no prompt, and the clip is the performance.

- A real person's photo or video needs that person's consent. Unattended, when the task does not
  state it, stop and report.
- Keep the whole body in frame for the whole clip, with one performer and feet visible. A moving
  camera, as in a film shot, gives an unclear capture.
- A generated clip works as a source. Generate it full body on a plain background with a fixed
  camera.
- Resize to even width and height and trim to the move that ships.
- `enableSmoothing` is off by default. Turn it on for jittery captures; `smoothVelocityThreshold`
  (0.12 when empty) tunes it.
- `applyStdJoints` (default true) normalizes the skeleton to standard joint positions.

## The character is a splat, not a mesh

Character 3D turns one image into a Gaussian splat skinned to the chosen joint set. There are no
polygons, no UVs, no texture maps, and no prompt. The schema says a full-body shot works best. The
catalog entry describes the file as `.vsplat` for the provider's splat engine in Unity; an
authoring-time run returned one asset of type `model/x-vsplat` (about 300 KB with `prunePreset`
`draft`). Confirm the target engine reads it before a batch.

- `renderThumbnail: true` adds a PNG preview (512 by 512 at authoring time, a posed render of the
  same character). The splat cannot be previewed in Scenario, so turn it on for every review run.
- `enhance` (default true) extracts at higher fidelity and is the one field that raises the price.
  Draft with it off, finish with it on, and `dry_run` both: at authoring time the same payload
  quoted a higher price with `enhance` true than with it false.
- File weight: `variant` `optimized` prunes and compresses, `original` keeps every Gaussian.
  `quality` (default 0.7) is the share kept and applies to `optimized` only. `prunePreset` takes
  `geometric`, `draft`, `balanced` (default), `quality`, `compact` or `compact_hq`, and
  `pruneBudget` caps the Gaussian count.
- Decide `jointSet` from the motion source first (table above): another set means another run.

## When to pick this family, when to look elsewhere

- A mesh with polygons, UVs, or textures: `recommend` with `capability: "img23d"` or `"txt23d"`,
  then `scenario-3d`.
- Your own mesh rigged and animated in one run: `recommend` with `capability: "video23d"`, then
  `scenario-video-to-motion`.
- Several performers, face capture, or finger capture: not stated by these schemas. Ask `recommend`
  with those words.
- A finished video of the character moving: `recommend` with `capability="img2video"`.

Motion on a skeleton is a technical format, so there is one lane: purpose-built motion members,
which differ in skeleton, formats, clip length, and options. Call `recommend` with the capability
and the user's words, and price with `dry_run`. When two members fit and the motion matters, run the
same prompt or clip on both once.

## Worked example: a generated performance onto an existing rig

The user has a rigged character in Blender at 24 fps and an 8-second clip of the move.

1. `search` with `target="models"`, `query="viggle"`, `public=true`. Take the `video23d` hit.
   Re-discover each session. On `no_match`, stop and report.
2. `model_schema_get` with that id: confirm `rig`, `outputFormat`, and `targetFps`.
3. `upload_asset` the clip, then `asset_get` it. Resize if a side is odd.
4. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"video": "asset_clip", "rig": "mixamo", "outputFormat": "fbx", "targetFps": 24}`.
   Unattended, start billed work only inside a budget or count the task states; otherwise report the
   price and stop.
5. Repeat `model_run` with the same payload and `wait=false`, then `jobs_wait` with the returned job
   id, re-called with `pending_job_ids` on timeout. Never launch a second `model_run` on a timeout.
6. `asset_download` the FBX and import it in the DCC, with the traps under "Check the result". Check
   the frame count against the clip, the facing, and foot contact. Drop any template figure, then
   retarget from the Mixamo-named skeleton to the user's rig. Report the cleanup still needed:
   grounding and foot rotation are the usual ones.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- Read the file with `pygltflib` (GLB) or import the FBX in Blender headless: skeleton and bone
  count (85 on `metahuman_body`, not 86), one action, its length against `duration`.
- Whether any mesh came along (`rig: "mixamo"`, GLB and FBX: yes, a template figure).
- One `mixamo` FBX at `targetFps` 24, read at authoring time:
  - It was ASCII. Blender's `import_scene.fbx` refuses that; `bpy.ops.wm.fbx_import` opens it.
    `asset_download` with `format: "glb"` failed on it too: for a GLB, set `outputFormat: "glb"` in
    the run.
  - The keys were 1/24 s apart but the header said 30 fps, so Blender placed them on fractional
    frames. Set the scene to 24 fps and scale the keys by 24/30 around frame 1.
  - It held 65 `mixamorig:` bones, end bones and fingers included. The schema says 50 joints.
- Each requested action in the motion data (Hips translation Y rises and returns for a jump, one arm
  rotates far from frame 0 for a raised hand; a jump is the usual missing one), only when the brief
  names actions.

## What you can control and keep consistent

- **Skeleton** (`rig` on both motion members, `jointSet` on Character 3D): one skeleton across every
  clip and the character it drives (see "Match the skeleton to where the motion lands").
- **Ordered actions and length** (`prompt`, `duration` 3 to 60 s, `guidanceScale`, Text to Motion):
  the sequence of moves and how strictly it is followed; no jump.
- **Driving video** (`video`, Video to Motion 3D): the filmed or generated performance sets the
  motion.
- **Frame rate** (`targetFps`, Video to Motion 3D): matches the project rate so clips line up.
- **File format** (`outputFormat`): `fbx` or `glb` for the DCC that retargets it.

## Related skills

- `scenario-rigging`: when motion must be retargeted onto an engine skeleton or your own rig.
- `scenario-3d`: for what all 3D families share.

## Common mistakes

- Expecting a mesh from Character 3D: it returns a splat, so mesh tools and mesh exports do not
  apply.
- Choosing `metahuman` for a `body` splat, or `metahuman_body` for a `full` one: 441 pairs with
  `full`, 86 with `body`.
- Choosing `expression` and then looking for a matching `rig` value: there is none.
- Capturing a clip where the body leaves the frame or the camera travels.
- Leaving `targetFps` empty for a 24 or 30 fps project: the default is 25.
- Asking for a loop, an in-place walk, or a fixed seed: none is a schema field.
- Skipping `renderThumbnail` and then having nothing to review in Scenario.
