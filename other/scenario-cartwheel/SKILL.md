---
name: scenario-cartwheel
description: "Use when animating or rigging a 3D humanoid character with Cartwheel models on Scenario via MCP: text to motion from a short action prompt, markerless motion capture from one video, facial capture, up to four performers, auto-rigging an uploaded FBX, GLB, or OBJ mesh, building a rigged character from one image, looping or in-place game clips, fixed hand pose or face expression, or exports for Blender, Maya, Unreal, or Roblox. Keywords: Cartwheel, mocap, txt23d, video23d, auto-rig."
license: MIT
---

# Scenario Cartwheel Motion

## Overview

Cartwheel on Scenario is a character-motion family with four 3D members:

- Text to Motion writes one motion clip from text.
- Swing Choreo writes a longer performance from text, for up to four people.
- Video to Motion captures motion from footage.
- Character Rigging returns a rigged character with no animation.

All four accept your own mesh or one reference image as the character, so rigging happens inside the
motion run. A fifth member, Mascot, returns a video, not 3D. Every 3D member targets human-shaped
characters. In one run a truck came back with a 52-joint humanoid skeleton and no wheel or bed
joint. No member takes an existing animation file, so nothing here retargets, edits, or extends a
clip.

Discover the members with `search` (`target="models"`, `query="cartwheel"`, `public=true`) and treat
`model_schema_get` as the contract. The rigging member lists the `3d23d` capability only, so an
image-to-3D query does not surface it.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic 3D work (viewer,
capture, engine import): the `scenario-3d` skill. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each:

| Job                                   | Member             | Trigger                                            |
| ------------------------------------- | ------------------ | -------------------------------------------------- |
| Text motion on your own mesh          | Text to Motion     | `prompt` plus `characterModel`                     |
| Text motion on a character from image | Text to Motion     | `prompt` plus `characterFile`                      |
| Body capture from footage             | Video to Motion    | `video` alone                                      |
| Capture applied to your character     | Video to Motion    | `video` plus `characterModel` or `characterFile`   |
| Face capture                          | Video to Motion    | `facialCapture: true` with `comicModel: "comic4"`  |
| Several performers from footage       | Video to Motion    | `numPeople` above 1                                |
| Several performers from text          | Swing Choreo       | `prompt` naming how many people and what each does |
| Dance, fight or scene told in steps   | Swing Choreo       | `prompt`, `duration` 5 to 15 s                     |
| Seamless loop, travel removed         | all motion members | `loop: true`, `moveInPlace: true`                  |
| Rig a mesh, no animation              | Character Rigging  | `characterModel`                                   |
| Rigged character from one image       | Character Rigging  | `characterFile`                                    |

Members and limits (caps at authoring time, read the live schema):

| Member            | Limits to read first                                                                     |
| ----------------- | ---------------------------------------------------------------------------------------- |
| Text to Motion    | `duration` 3 to 8 s; `cfgScale` 1 to 9; no seed                                          |
| Swing Choreo      | `duration` 5 to 15 whole seconds; prompt up to 4,096 characters; no `cfgScale`, no seed  |
| Video to Motion   | one clip up to 30 s and about 30 MB; no prompt, no duration, no trim; `numPeople` 1 to 4 |
| Character Rigging | two inputs and no setting: no skeleton choice, no export format, no face count           |

`characterModel` is a 3D asset (FBX, GLB, or OBJ) and wins when both character inputs are sent.
`characterFile` is an image here, never a mesh. Send one of the two: with neither, a Text to Motion
run was refused with 400 "Provide a reference image or a 3D model.", while the Swing Choreo schema
animates a default character.

## Prompt the motion, set the rest in fields

Keep `prompt` to the movement: one clear action and its manner, or two beats joined with "then". The
schema's own example is "walks forward, then jumps and waves". Start with a short action phrase,
review, then add detail. Check spelling: practitioners report that a one-letter typo produced a
different walk (untested on Scenario at authoring time: check the first output).

Everything that is not movement has a field. Do not write it into the prompt.

- Character: `characterModel` or `characterFile`.
- Hands and face: `handPose` (one fixed pose for the whole clip, such as `fist` or `pointing`) and
  `faceExpression` (one fixed expression). Neither animates over time. `handPose` is on Text to
  Motion and Swing Choreo, `faceExpression` on Video to Motion as well. Read the allowed values in
  the schema (a smile is `Pleased` or `DelightedGrin` at authoring time).
- Game use: `loop` for a seamless repeat, `moveInPlace` when the engine drives travel. `duration` is
  exact when `loop` is false: 3 s asked, 3.0 s back (91 keys at 30 fps) on a knight GLB. With `loop`
  true the clip came back longer than asked in every run: 4.0 s for 3 asked (at 24 and at 30 fps)
  and 5.2 s for 5. A loop clip keeps the root on the spot and its last pose lands on the second
  frame (frame 0 is a rest pose). To fit a set length, read the returned length and set the engine's
  loop range from the second frame to the last, or ask for `loop` false and close the loop in the
  engine.
- In place or traveling is the `moveInPlace` field alone, never prompt wording: the same walk prompt
  moved the Hips bone 0.000 m horizontally in place (0.057 m of vertical bob) and 4.1 m forward when
  false.
- Several people: Swing Choreo returns each performer as its own asset. Set `restPose: false`, or
  they overlap on the first frame.
- Length: `duration` on the text members. On the capture member the clip length is the footage
  length.
- Prompt adherence: raise `cfgScale` toward its cap to follow the wording more strictly.

No member has a seed or an output count. Each run is one take: for variety, send the same payload
several times. For two to four people who interact, use one Swing Choreo run.

## Footage decides the capture

The capture member has no prompt and no trim, and `video` moves cost. Cut the clip to the action
before `upload_asset`. Pacing carries straight through: slow footage gives a slow animation.

- A real person's photo or video needs that person's consent. Unattended, when the task does not
  state it, stop and report.

Practitioners report these footage rules (untested on Scenario at authoring time): one fixed camera,
the whole body in frame including the feet, a plain background, and clothing that contrasts with it.
Hands and fingers are the least reliable part, and crossed arms or motion blur keep only the main
beat. A generated clip can serve as the motion source when it follows the same rules.

`facialCapture` and `numPeople` both move cost. Leave face capture off unless the face is needed. It
requires the default `comicModel`. `numPeople` is a maximum, and the schema does not say how several
performers map onto one character input: inspect the returned file before promising a layout.

## Export for the host

`outputFormat` names the destination: `glb`, `fbx-blender`, `fbx-maya`, `fbx-unreal`, `fbx-roblox`,
`ma`, or `mb`. Set `frameRate` to the rate of the target project, since the default is 24. Change
`forward` and `up` only when an import arrives turned. `ikFeet` and `ikHands` act on the Maya
exports only. `keyframeCleaning` and `frameStepSize` thin the keys for hand editing.

## When to pick this family, when to look elsewhere

Pick it for humanoid motion written to a named host format, for several people from text or footage,
for face capture, and for loop and in-place switches set in the run. Most motion jobs have two
lanes: purpose-built motion and rigging members, this family among them, and general-purpose 3D
builder members that take a scene file plus a written instruction and rig or keyframe from it.

Look elsewhere for quadrupeds and creatures, mechanical or prop animation, a skeleton template or
placed joints, several named clips in one file, an existing animation to retarget or edit, clips
longer than the caps above, and reproducible takes. Call `recommend` with `capability` `txt23d`,
`video23d`, or `3d23d` and the user's own words, then `dry_run` the exact payload. When two
candidates are close and the clip matters, run both on the same character and compare. Unattended,
only inside the task's budget or count; otherwise report both prices.

## Worked example: a looping in-place walk on your own mesh, for Unreal

1. `search` with `target="models"`, `query="cartwheel"`, `public=true`. Take the text member, e.g.
   `model_cartwheel-text-to-motion` (a live hit at authoring time: re-discover each session).
2. `model_schema_get` with that id: field names, enums, and caps come only from here.
3. `upload_asset` the character mesh in a neutral standing pose to get its asset id.
4. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"prompt": "relaxed walk, arms swinging loosely", "characterModel": "asset_mesh", "duration": 3, "loop": true, "moveInPlace": true, "frameRate": 30, "outputFormat": "fbx-unreal"}`.
   Expect a clip longer than 3 s with `loop` true (see "Game use"). Unattended, start billed work
   only inside a budget or count the task states; otherwise report the estimate and stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout. Never send a second `model_run` for a job
   still in flight. On `no_match` from discovery, stop and report.
6. `asset_display` the result, then `asset_download`. Check three things before delivery: the bones
   sit inside the arms and legs, the last frame flows into the second (frame 0 is a rest pose), and
   the root stays in place. If the take misses the action, rerun: there is no seed to adjust.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- One `pygltflib` read of the delivered GLB (`uv run --with pygltflib==1.16.5`): one animation, 52
  joints in the skin at authoring time, the uploaded mesh's face count and texture image unchanged.
  For an FBX, `asset_download` with `format: "glb"` gives a copy to read.
- One `fbx-unreal` run had 88 joints (52 carry weights) with `pelvis` in place of `Hips`. It kept
  the base color and normal maps and dropped the metallic-roughness map: reconnect that one from the
  source.
- Clip length is the largest keyframe time of the animation samplers: equal to `duration` with
  `loop` false, longer with `loop` true.
- With `moveInPlace` true, the Hips translation has no horizontal range (0.000 m seen).

## What you can control and keep consistent

- **Character** (`characterModel` mesh or `characterFile` image, all members): the same character
  performs every clip of a set, or is rigged once.
- **Action order** (`prompt`, Text to Motion): one action, or beats joined with "then"; see "Prompt
  the motion, set the rest in fields".
- **Length, loop, in place** (`duration`, `loop`, `moveInPlace`): one clip length and repeat
  behavior across a game's motion set.
- **Hand and face** (`handPose`, `faceExpression`, Text to Motion and Swing Choreo): one fixed pose
  and expression held through the clip.
- **Driving footage** (`video`, `numPeople` up to 4, `facialCapture`, Video to Motion): the footage
  sets motion and pacing, with expressions copied when face capture is on; see "Footage decides the
  capture".

## Related skills

- `scenario-rigging`: when the subject is a quadruped, creature or mechanical object, or a skeleton
  template, finger bones, or several named clips in one file are required.
- `scenario-uthana`: when a humanoid needs text to motion or capture from one video.
- `scenario-3d`: for the viewer, captures and engine import of the exported clip.

## Common mistakes

- Taking this family for a job beyond a humanoid and one take per run. At authoring time `recommend`
  returned it for a truck (humanoid skeleton, no wheel joint), for varied takes of a large crowd (no
  output count) and for eight directions of a walk (no existing clip as input). Check subject, take
  count and input clip first; if one fails, call `recommend` again and run a general 3D builder.
- Passing a mesh as `characterFile`: on this family that field is an image. The mesh goes in
  `characterModel`.
- Uploading untrimmed footage: idle seconds are captured and billed, and no field cuts them.
- Turning on `facialCapture` with `comicModel: "comic3"`: face capture needs the default engine.
- Auto-rigging a character made of rigid plates or armor and shipping it as is: automatic skin
  weights can bend the metal. Keep the skeleton and bind rigid parts to single bones in your 3D
  software.
- Rigging a character by sending marker positions: Character Rigging has no marker or joint field,
  only the mesh or the image.
- Rerunning for a second character and expecting the same motion: a new run is a new take. Retarget
  in the host software.
