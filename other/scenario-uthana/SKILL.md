---
name: scenario-uthana
description: "Use when animating or rigging a 3D humanoid character with Uthana models on Scenario via MCP: text to motion from a body-directed prompt, full, Lite, or Mini tier, markerless motion capture from one video of one person, applying the motion to an uploaded mesh auto-rigged in the same run, animation-only output without a character mesh, or auto-rigging a biped character. Keywords: Uthana Text to Motion 3.0, 3.0 Lite, 3.0 Mini, Video to Motion 3.0, Character Rigging, mocap, txt23d, video23d."
license: MIT
---

# Scenario Uthana Motion

## Overview

Uthana on Scenario is a character-motion family with three jobs:

- a motion clip written from text, in three tiers that share one prompt style;
- a motion clip captured from a video of one person;
- a rig for a humanoid mesh, with no animation.

Both motion lines accept your own mesh and auto-rig it inside the run, so a separate rigging step is
optional. Schemas are short: control sits in the prompt wording, the footage, and the tier.

Every member targets bipedal characters. No member takes an existing animation file, so nothing here
retargets, edits, extends, loops, or stitches a clip.

Discover the members with `search` (`target="models"`, `query="uthana"`, `public=true`) and treat
`model_schema_get` as the contract. A hit tagged `Deprecated` also carries
`deprecated:<successor id>`: run the successor.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic 3D work (viewer,
capture, engine import): the `scenario-3d` skill. If a sibling skill named here is missing from your
available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each:

| Job                              | Member                  | Trigger                                         |
| -------------------------------- | ----------------------- | ----------------------------------------------- |
| Motion clip from text            | Text to Motion, 3 tiers | `prompt`, `length`                              |
| Text motion on your own mesh     | Text to Motion, 3 tiers | `prompt` plus `characterFile`                   |
| Body capture from footage        | Video to Motion         | `video` alone                                   |
| Capture applied to your own mesh | Video to Motion         | `video` plus `characterFile`                    |
| Skeleton animation, no character | both motion lines       | `animationOnly: true` (plus a bone-marker mesh) |
| Rig a mesh, no animation         | Character Rigging       | `characterFile`, `autoRigFrontFacing`           |

Members and limits (caps at authoring time, read the live schema):

| Member                    | Limits to read first                                                      |
| ------------------------- | ------------------------------------------------------------------------- |
| Text to Motion, full tier | `length` 4 to 10 s, default 8; the slowest tier                           |
| Text to Motion Lite       | `length` 5 to 10 s, default 5; same fields as the full tier               |
| Text to Motion Mini       | `length` 5 to 10 s, default 5; same fields; the lightest tier             |
| Video to Motion           | one clip, 2 to 60 s, up to 100 MiB; character mesh up to 30 MB; no prompt |
| Character Rigging         | one mesh up to 30 MB                                                      |

`characterFile` is a 3D asset on every member. `fps` takes 24, 30, or 60 and defaults to 30. No
schema field picks the file format: confirm the format of the returned asset before promising an
engine target. With no `characterFile`, the clip comes back on a default figure: treat it as a
preview stand-in.

On one Text to Motion Mini run at authoring time the delivered file was a GLB. With `characterFile`
it carried the uploaded mesh with its texture and UVs, an auto-rigged skeleton, and one clip of 157
keyframes (5.2 s) for `length` 5 at 30 fps. With `animationOnly: true` it carried a skeleton and one
clip of the same length, and also a small skinned bone-marker mesh (about 1,900 faces, a material
named for joint markers) that is not a character, so the file is never mesh-free. Strip it in a post
step: open the GLB with `pygltflib` and set `mesh` and `skin` to `None` on the node named
`joint_markers`, then save. In that file, 163 nodes, 154 animation channels and the 5.2 s clip
stayed, with no mesh, skin or material left. The default figure's skeleton has 152 to 160 joints
(UE-style names), the uploaded-mesh run 52 (Mixamo-style).

Replaced members:

| Old member                 | Run instead                |
| -------------------------- | -------------------------- |
| Uthana Text-to-Motion      | Uthana Text to Motion 3.0  |
| Uthana Video to Motion 2.1 | Uthana Video to Motion 3.0 |
| Uthana Video-to-Motion     | Uthana Video to Motion 3.0 |

## Direct the body, not the mood

Write the prompt as direction to an actor. The provider's checklist, which is guidance and not
syntax, is action, sequence, pace, body, style. Use only the parts that change what the body does.

- Name the action, then order the beats with "then", "before", "after", "pauses", "turns", "stops".
- Describe style through the body. "Walk angrily" is too little. "Walk forward with quick, heavy
  steps, shoulders tense, arms held stiffly" gives the model something to perform.
- Treat counts and speeds as qualitative. "Five steps" and "slowly" steer the take and do not set
  numbers.
- Keep the beats related and short enough for the `length`. Some may still be skipped.
- Leave out the scene, props, and other characters. Only the subject's skeleton is generated, so a
  box or an opponent is mimed at most, never built.

`rewritePrompt` is on by default and rewrites the prompt into physical motion directions.
`prompt_spark` is a second, optional rewriter. For exact wording, set `rewritePrompt: false` and
skip `prompt_spark`.

Each result is one take: no seed, no output count, and a successful job can still miss the action.
Review every clip, then rerun or reword. For a turn, compare where the hips face with where the root
travels, on the file: one full-tier take came back to its start as asked, but never turned, so the
character walked out backwards.

## Tier ladder: draft light, finish on the full tier

The three text tiers take the same fields, so a payload moves between them unchanged apart from
`length` below 5. Draft the wording on Mini or Lite at 5 s. Move to the full tier for the final
take, and, on the provider's guidance (untested on Scenario), for compound actions, acrobatics, and
finger motion. The full tier defaults to 8 s and `length` moves cost: set `length` in every payload.
`characterFile` also moves cost, so draft on the default figure and add the mesh once the wording
holds. Keep the approved wording word for word: the take above was reworded after a Mini draft that
did turn. The clip length is close to `length`, not equal: 6.6 s on Mini and 5.97 s on the full tier
for 6. Trim it in the engine or the DCC.

## Footage and mesh hygiene

The capture member has no prompt and no trim, and `video` moves cost. Cut the clip to the action
before `upload_asset`: idle frames before and after are captured too. The provider's filming rules
(untested on Scenario): one person in one continuous shot, full body with feet visible, locked
camera, start standing, fitted clothing that contrasts with the background, even light, no motion
blur. Capture covers body and fingers and no face. Start with a short, simple clip: the provider
documents that a file that fails on memory or time is refused afterward, and renaming it does not
help.

- A real person's video needs that person's consent. Unattended, when the task does not state it,
  stop and report.

Give the auto-rig a readable biped: neutral standing pose, legs apart, arms off the torso, hands
empty, separated fingers. Long skirts, capes, large wings, tails, and held props confuse the rig. A
kneeling mesh deforms where a standing one rigs cleanly, and loose straps or braids may need to be
removed or rebuilt by hand. Keep `autoRigFrontFacing` true for a character modeled facing forward.

## When to pick this family, when to look elsewhere

Pick it for humanoid motion directed in plain language, for a draft-to-final tier ladder on one
prompt, and for long single-person capture. Most motion jobs have two lanes: purpose-built motion
and rigging members, this family among them, and general-purpose 3D builder members that take a
scene file plus a written instruction and rig or keyframe from it.

Look elsewhere for quadrupeds and creatures, mechanical or prop animation, face capture, several
performers, a loop or in-place switch, a chosen export format or skeleton template, several named
clips in one file, an existing animation to retarget, and reproducible takes. Call `recommend` with
`capability` `txt23d`, `video23d`, or `3d23d` and the user's own words, then `dry_run` the exact
payload. When two candidates are close and the clip matters, run both on the same character and
compare. Unattended, only inside the task's budget or count; otherwise report both prices.

## Worked example: a directed clip on your own character, drafted then finished

1. `search` with `target="models"`, `query="uthana"`, `public=true`. Note the three text tiers, e.g.
   `model_uthana-text-to-motion-3.0-mini` and `model_uthana-text-to-motion-3.0` (live hits at
   authoring time: re-discover each session). On `no_match`, stop and report.
2. `model_schema_get` on both ids: `length` bounds and defaults differ.
3. Draft on the lightest tier, default figure: `model_run` with `dry_run=true` and
   `parameters={"prompt": "A person crosses the room with slow, hesitant steps, shoulders hunched, pauses halfway, then turns around and walks back with quick, confident strides", "length": 6, "fps": 30}`.
   Unattended, start billed work only inside a budget or count the task states; otherwise report the
   estimate and stop.
4. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`. `asset_display`
   the take. If a beat is missing, reword and rerun the draft, not the final.
5. `upload_asset` the character mesh. `dry_run` the full tier with the same parameters plus
   `"characterFile": "asset_mesh"`, then run it within the same budget and wait the same way. Expect
   a longer job.
6. `asset_display`, then `asset_download`. Check foot contact, shoulders and hands on the mesh, the
   frame count at 30, and the delivered file format. A server error on a job is not a prompt
   problem: rerun once, then report.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- One `pygltflib` read (`uv run --with pygltflib==1.16.5`): one clip, and the largest keyframe time
  was 5.2 s for `length` 5 at 30 fps, so read the real length from the file.
- `animationOnly`: mesh count 1 (the bone-marker mesh, about 1,900 faces), skin joints 152; strip it
  when only the clip is wanted. With `characterFile`: the uploaded mesh's faces, texture and UVs, a
  52-joint skin.
- The action, only when the brief depends on a specific one: walk the joint hierarchy in Python
  (numpy and scipy) for `hand_l`, `hand_r` and `head`. For "raises both arms overhead and claps
  twice", the hands rose about 43 cm above the head and met twice.

## What you can control and keep consistent

- **Own character** (`characterFile` on both motion lines): the same rigged mesh receives every
  clip, auto-rigged in the run.
- **Ordered beats** (`prompt` on Text to Motion): actions in order with "then", pauses and turns,
  style described through the body (see Direct the body).
- **Exact wording** (`rewritePrompt: false`): the prompt runs as written, unchanged from draft tier
  to full tier.
- **Clip length** (`length`, 4 or 5 to 10 s by tier): set it in every payload.
- **Driving video** (`video` on Video to Motion): a filmed performance of one person becomes the
  animation.
- **Front facing flag** (`autoRigFrontFacing` on Character Rigging): tells the auto-rig the
  character faces forward.

## Related skills

- `scenario-rigging`: when only the rig is needed, or the subject is a quadruped, creature or
  mechanical object, or an animation must be retargeted.
- `scenario-video-to-motion`: when face capture or several performers are needed.

- `scenario-3d`: for viewer, capture and engine import.

## Common mistakes

- Sending `length: 4` to Lite or Mini: their floor is 5.
- Expecting the same take twice: no seed. A second character with the same motion needs a retarget
  in the host software, since a new run gives a new take.
- Asking for a loop, an in-place walk, a trim, or an FBX in the payload: no such field exists. Do
  them in the 3D software, or follow the look-elsewhere list.
- Reading a finished job as a correct clip: open it and check the action before delivery.
