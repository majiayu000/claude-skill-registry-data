---
name: scenario-pruna-video
description: "Use when generating or editing video with Pruna's P-Video models on Scenario via MCP: text-to-video and image-to-video with sound and dialogue, first and last frame, loops, reference-to-video, instruction edits of a clip, restyle, motion transfer from a driver video, replacing people in footage, a talking portrait, lip sync, upscaling, or frame interpolation. Keywords: Pruna, P-Video 2, P-Video 2 Pro, Reference, Edit, Animate, Replace, Avatar, Lipsync, Upscale, T2V, I2V, V2V, draft."
license: MIT
---

# Scenario Pruna Video

## Overview

P-Video, Pruna's video family on Scenario, covers generation and work on footage that already
exists. Nine members were current at authoring time:

- three generators: P-Video 2, P-Video 2 Pro, P-Video 2 Pro Reference;
- five that take a clip in: P-Video Edit, P-Video Animate, P-Video 2 Pro Replace, P-Video 2 Pro
  Lipsync, P-Video Upscale;
- one talking portrait: P-Video 2 Pro Avatar.

Each member has one job and its own field names, so the job picks the member and `model_schema_get`
is the contract.

Rules marked "to test" come from the provider's guidance or practitioner reports, untested on
Scenario at authoring time: check the first output.

Connection and the core loop: see the `scenario` skill; model-agnostic video work: the
`scenario-video` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

The job decides the member (input names from the live schema):

| Job                                          | Member                   | Inputs that trigger it                                                                  |
| -------------------------------------------- | ------------------------ | --------------------------------------------------------------------------------------- |
| Text to video with sound                     | P-Video 2, P-Video 2 Pro | `prompt`                                                                                |
| Animate a still                              | P-Video 2, P-Video 2 Pro | `image` plus `prompt`; the ratio comes from the image                                   |
| First and last frame, loop                   | P-Video 2, P-Video 2 Pro | `image` plus `lastFrameImage`; the same asset in both for a loop                        |
| Clip paced to an audio track                 | P-Video 2                | `audio`, up to 20 s; the clip lasts as long as the track                                |
| New clip from references                     | P-Video 2 Pro Reference  | `referenceImages`, `referenceVideos`, `referenceAudio`, named Image 1, Video 1, Audio 1 |
| Picture generated on a kept soundtrack       | P-Video 2 Pro Reference  | exactly one `referenceAudio`, `keepAudio: true`, and at least one image or video        |
| Edit a clip by instruction, restyle, relight | P-Video Edit             | `video` plus `prompt`, up to 4 `images` for identity or style                           |
| Move a character image with a driver clip    | P-Video Animate          | `video` (driver) plus `image`, optional `instructionPrompt`                             |
| Replace one or two people in a clip          | P-Video 2 Pro Replace    | `video` plus `images` (1 or 2), optional `instructionPrompt`                            |
| New speech on an existing clip               | P-Video 2 Pro Lipsync    | `video` plus `audio`                                                                    |
| Portrait that speaks                         | P-Video 2 Pro Avatar     | `image` plus `audio`, or plus `voiceScript` with `voice` and `voiceLanguage`            |
| Upscale, interpolate frames                  | P-Video Upscale          | `video`, `resolution`, `targetFps`, `turbo`                                             |

Generators at authoring time:

| Contract       | P-Video 2                           | P-Video 2 Pro                     | P-Video 2 Pro Reference                              |
| -------------- | ----------------------------------- | --------------------------------- | ---------------------------------------------------- |
| `duration`     | 1 to 20 s                           | 5 to 15 s                         | 5 to 15 s                                            |
| `resolution`   | 720p, 1080p                         | 480p, 768p                        | 480p, 768p                                           |
| Cheap lever    | `draft: true`                       | `mode: "cost"`, 480p              | `mode: "cost"`, 480p                                 |
| Top setting    | 1080p                               | `mode: "quality"`                 | `mode: "speed"` (no quality mode)                    |
| Prompt rewrite | `promptUpsampling` true or false    | `promptUpsampler` off, turbo, max | same; a first or last frame forces turbo             |
| Sound          | generated; `saveAudio: false` mutes | always generated, no switch       | generated, or the kept track                         |
| Only here      | `audio` input, `fps` 24 or 48       | `mode: "quality"`                 | 9 images, 3 videos, 3 audio; `aspectRatio: adaptive` |

Clip-in members at authoring time:

| Member                | Source                                     | Output                                                               | Switches                                 |
| --------------------- | ------------------------------------------ | -------------------------------------------------------------------- | ---------------------------------------- |
| P-Video Edit          | mp4, up to 15 s, 100 MB                    | source length; a draft came back 480p, 25 fps                        | `draft`, `promptUpsampling`, `saveAudio` |
| P-Video Animate       | MP4, up to 2 min, 100 MB                   | 720p or 1080p, as long as the driver                                 | `targetFps`, `saveAudio`                 |
| P-Video 2 Pro Replace | MP4, MOV, WebM, 1 to 120 s, 10 MB          | 480p to 4k; default 768p, higher is upscaled in the same run         | `saveAudio`, `ignoreAudio`               |
| P-Video 2 Pro Lipsync | face visible, up to 10 min, 200 MB         | the shorter of video and audio, up to 60 s; source size, up to 1080p | none                                     |
| P-Video Upscale       | up to 150 s, 512 MB, within a frame budget | 720p to 4k, up to 60 fps, audio copied                               | `turbo`                                  |

Facts an agent guesses wrong:

- Field names change per member: `promptUpsampling` against `promptUpsampler`, `images` against
  `referenceImages`, `prompt` against `instructionPrompt`, `fps` against `targetFps`.
- With `audio` on P-Video 2, `duration` is ignored.
- P-Video 2 Pro Reference rejects a prompt alone, and a prompt with audio alone.
- The P-Video Upscale budget is 2,400 processed frames at 720p, 1,200 at 1080p, 600 at 2K, and 300
  at 4K, counted at no more than 30 frames per second. It never shrinks a larger source.
- Reference videos run 2 to 15 s each and 15 s in total, at most 1920x1080 and 60 fps. Reference
  audio totals 15 s.
- P-Video 2 Pro Avatar takes 1 s to 3 min of audio, or a script of up to 3,000 characters. Audio
  wins when both are sent. `voicePrompt` directs the delivery, and the image is the first frame.
- File arrays stay arrays for one asset. Scene and instruction prompts cap at 2,048 characters.
- No member has a negative prompt, a camera parameter, a mask, or a time-range field.

## Generating: frames, references, sound

Settle the still first, then animate it. For a new still, call `recommend` with capability
`txt2img`.

- **Prompt.** Provider formula for P-Video 2 Pro: subject, action, scene, camera, lighting, style,
  audio. Write dialogue, music, and sound effects into the prompt: sound is generated with the
  picture. Put a spoken line in quotes and keep to one or two speaking faces.
- **From a still.** Describe motion only, with one camera move or a stable camera. At authoring
  time, P-Video 2 Pro held a still as `image` over 10 s in `mode: "quality"` at 768p with a lateral
  tracking camera. Walks toward the camera cropped heads and shoes, so leave headroom or keep the
  move lateral.
- **Loop.** One asset as both frames worked at authoring time.
- **Longer scenes.** No member extends a clip. Use the last frame of one clip as `image` of the
  next.
- **Audio in.** P-Video 2 is the one generator with an `audio` input. The provider advises writing
  the line in the prompt over importing a speech file for lip sync. For a talking portrait from a
  still plus a speech file, use P-Video 2 Pro Avatar.

On P-Video 2 Pro Reference, give each asset one role and name it by order: "Image 1 is the woman's
identity. Image 2 is the jacket material. Video 1 sets the camera rhythm. Audio 1 sets the timing."
Send the smallest set that covers the shot and remove competing references. References condition the
result and do not guarantee an exact copy. Its `image` and `lastFrameImage` are soft keyframes that
count among the 9 images, so use P-Video 2 or P-Video 2 Pro when the first or last frame must be
exact. Reference videos guide motion and are billed per second, up to the output duration. With
`keepAudio`, describe motion that follows the track and no other soundtrack. A shorter track plays
first and the model generates the rest; a longer one is cut at `duration`.

## Draft low, finish once

- Draft with `draft: true` on P-Video 2 and P-Video Edit, and with `mode: "cost"` on the Pro
  generators. Finish P-Video 2 Pro in `mode: "quality"` when fidelity matters.
- A draft settles the prompt and the action, and the final is a new take. Practitioners report that
  a seed reproduces only with `promptUpsampler: "off"` and does not carry across modes or
  resolutions (to test). Do not promise that a 480p draft previews the 768p composition.
- Set the rewrite on purpose: off when copy or dialogue is locked, the default for everyday prompts,
  `max` for short prompts. Compare the three on one seed before a batch.
- Deliver above 768p with a second run through P-Video Upscale. Its `turbo` costs about a third of
  the price, with slightly lower quality. A target above 30 fps costs twice as much, except with
  `turbo`.
- Run `dry_run=true` after any change to duration, resolution, mode, draft, or reference count. Read
  the delivered length with `asset_get`.

## Editing footage that exists

**P-Video Edit.** Make one principal change per run: "Change only [one thing]. Preserve [geometry,
motion, camera, lighting, unmentioned subjects]." Name the source element, quote exact strings for
text edits, and map each reference image by order. The provider lists three weak jobs: a brand-new
scene, a new object with its own motion (in a hand most of all), and a change of camera angle or
move. The whole clip is edited, so cut the range first with `model_scenario-video-cut` (fixed id:
Scenario's single deterministic cut tool). Two leads from image edits on a related model, to test: a
removal needs a description of what remains, and an element named but absent from the source gets
drawn.

**P-Video Animate.** The driver's motion, timing and camera move onto the character. Match framing,
pose, facing, and visible limbs between the still and the driver: a head-and-shoulders still under a
full-body dance does not gain limbs. Leave `instructionPrompt` empty, or use it for one concrete end
beat, and do not redescribe the still. Fast action, heavy occlusion, and extreme camera motion lower
consistency. Cost follows the driver's length, so split long drivers.

**P-Video 2 Pro Replace.** One picture replaces the main person. Two pictures map to two people from
left to right unless `instructionPrompt` says who replaces whom. The whole person changes, the voice
stays the source's, and with `ignoreAudio: false` the new face follows the source speech. The 10 MB
source cap is the practical limit: trim or compress first. `resolution` sets the output size. For
new speech on the result, run P-Video 2 Pro Lipsync.

## When to pick this family, when to look elsewhere

Hard limits decide first:

- 768p native and 15 s on the Pro generators; 1080p and 20 s on P-Video 2.
- 15 s sources on P-Video Edit; 10 MB and two people on P-Video 2 Pro Replace.
- No extend member and no time-range edit: `scenario-seedance` extends a clip.
- The provider rules P-Video 2 out for crash zooms, whip pans, multi-scene storytelling, and
  effects-led clips, and says speaker separation degrades past two speakers.

Each job then has two lanes. The purpose-built lane is a member with fixed inputs for the job
(motion transfer, people replacement, lip sync, upscaling, instruction edit), suited to volume and
to one step of a pipeline. The general-purpose lane is a frontier video model that generates, edits,
extends, and replaces from one prompt with references. Call `recommend` with capability `txt2video`,
`img2video`, or `video2video` and the user's own words, and let it order the candidates. When two
are close and the output matters, run the same input on both. Unattended, only inside the task's
budget or count; otherwise report both prices.

## Worked example: change the background of an existing clip

1. `search` with `target="models"`, `query="p-video"`, `public=true`. Take the edit member, e.g.
   `model_pruna-p-video-edit` (a live hit at authoring time: re-discover each session). No hit: stop
   and report.
2. `model_schema_get` with that id: the source caps, `draft`, and `promptUpsampling`.
3. `upload_asset` the clip as mp4, 15 s or less (see the `scenario` skill).
4. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"video": "asset_clip", "prompt": "Change only the background: replace the office behind the presenter with a sunlit greenhouse full of ferns. Preserve the presenter, her clothing, her motion and lip movement, the camera framing, and the desk in front of her.", "draft": true, "promptUpsampling": false, "seed": 1}`.
   Unattended, run it only inside a count or budget the task states; otherwise report the estimate
   and stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
6. `asset_display` the draft with sound, beside the source. Check what moved, then read the length
   and size with `asset_get`.
7. Run the approved prompt again with `draft: false`, `dry_run=true` first, inside the same budget.
   If delivery needs more pixels, finish with P-Video Upscale: `model_schema_get`, then the same
   loop.

## Replaced members

| Old name        | Use instead           |
| --------------- | --------------------- |
| P-Video         | P-Video 2             |
| P-Video Replace | P-Video 2 Pro Replace |
| P-Video Avatar  | P-Video 2 Pro Avatar  |

## Check the result

Use what the job already returns, then one local look at the file.

- `ffprobe` duration, size and streams (5.04 s at 848x480 with an audio stream in one run at
  authoring time). Read them on the file.
- One contact sheet against the source, last frames included: for a background change, the same
  subject and actions at the same moments, with the new background in every frame. One run at
  authoring time cut an action short within 5 s.
- A frame difference to the source shows which seconds changed, only when the brief limits the edit
  to a time range.

## What you can control and keep consistent

- **First and last frame** (`image`, `lastFrameImage` on P-Video 2 and 2 Pro): fix both ends of a
  shot; one asset at both ends loops.
- **Audio track** (`audio` on P-Video 2, 2 Pro Avatar and 2 Pro Lipsync): sets the length on the
  first two, the speech on the last two.
- **Named references** (2 Pro Reference): keep a character or product, borrow motion, follow a
  track.
- **Driver and character** (`video`, `image` on Animate): one driver gives several characters the
  same motion.

## Common mistakes

- Carrying a field name across members: `promptUpsampler: "off"` on one, `promptUpsampling: false`
  on the next.
- Setting `aspectRatio` beside `image` and expecting it to apply.
- Passing a reference clip to P-Video 2 Pro Reference to edit it: use P-Video Edit to keep footage.
- Expecting P-Video 2 Pro Lipsync to return more than 60 s: split the clip and the speech first.
- Leaving P-Video Animate on its 1080p default for a test pass.
