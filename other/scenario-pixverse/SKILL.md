---
name: scenario-pixverse
description: "Use when generating or editing video with PixVerse models on Scenario via MCP: one multi-shot clip up to 60 seconds, text-to-video, image-to-video from a first frame, reference images, clips and sounds held in a video, native sound and dialogue, extending a clip, swapping a person or a background, lip sync, a music video from a song, anime, 3D animation, clay, comic or cyberpunk presets. Keywords: PixVerse V7, V6, V6 Max, T2V, I2V, Extend, Swap, Lipsync, VibeMV."
license: MIT
---

# Scenario PixVerse Video

## Overview

PixVerse on Scenario is a video family that generates, continues, and edits. V7 is the current
general member: one clip of 3 to 60 seconds from text, a first frame, or references. The V6 members
and the single-job tools keep inputs V7 does not have: a seed, a negative prompt, preset styles, an
extension, a lip sync, a whole-song video.

Each member has its own contract. Read `model_schema_get` for the one you run; the numbers below are
authoring-time readings. **Before a V7 run, read
[references/pixverse-v7.md](references/pixverse-v7.md)**: what 38 clips showed on shot count,
dialogue, references, and failures.

Connection and the core loop: see the `scenario` skill; model-agnostic video work: the
`scenario-video` skill; joining clips, titles, and captions: the `scenario-video-assembly` skill. If
a sibling skill named here is missing from your available skills, load it with `skill_get` (Scenario
MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install); unattended,
proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Pick the member by the job. Find members with `search` (`target="models"`, `query="pixverse"`,
`public=true`); names are authoring-time hits.

| Job                                          | Member      | Inputs that trigger it                             |
| -------------------------------------------- | ----------- | -------------------------------------------------- |
| Text to video, up to 60 s, several shots     | V7          | `prompt` with timed beats                          |
| First frame to video                         | V7          | `prompt` plus `image`                              |
| Hold characters, products, places, or style  | V7          | `referenceImages`, tagged `@image1` in `prompt`    |
| Borrow motion, or swap inside a clip         | V7          | `referenceVideos`, tagged `@video1` in `prompt`    |
| Text or first frame, seed or negative prompt | V6 Max      | `seed`, `negativePrompt`, optional `image`         |
| A preset style                               | V6 T2V, I2V | `prompt`, `style` (`image` required on I2V)        |
| Continue a clip                              | V6 Extend   | `video`, `prompt`, `duration` = seconds added      |
| Replace a person or background, no prompt    | Swap        | `video`, `image`, `mode`                           |
| Re-sync lips to speech                       | Lipsync     | `video` plus `audio`, or `text` and `voice`        |
| Music video from a finished song             | VibeMV      | `audio` (10 s to 6 min), `style`, optional `image` |

Limits of the generating members:

| Member    | Duration (s)  | Resolution    | Aspect ratio               | Only here                                |
| --------- | ------------- | ------------- | -------------------------- | ---------------------------------------- |
| V7        | 3 to 60       | 480p to 2k    | 8 values, up to 21:9, auto | references; sound at no extra cost       |
| V6 Max    | 5, 8, 10, 15  | 360p to 1080p | 3 values; follows `image`  | multi-clip switch without a preset style |
| V6 T2V    | 1 to 15       | 360p to 1080p | 8 values, up to 21:9       | `style`, `thinkingType`                  |
| V6 I2V    | 1 to 15       | 360p to 1080p | follows `image`            | `style`, `thinkingType`                  |
| V6 Extend | 1 to 15 added | 360p to 1080p | follows `video`            | `style`, empty keeps the source look     |

- V7 has no `seed`, no `negativePrompt`, no `style`, and no multi-clip switch. The V6 members have
  `seed` and `negativePrompt`.
- `generateAudioSwitch` is off by default on every generating member. It adds to the price on V6.
- V6 Max caps the prompt at 5,000 characters, and at 2,048 with an `image`. Extend caps it at 2,048
  bytes. V7 takes 20,000.
- Swap outputs up to 720p. Its source fits 1920 by 1920.
- No member takes an end frame.
- `resolution` and `duration` carry a cost impact: `dry_run` the exact payload before a batch. At
  authoring time, 8 s with sound quoted lower on V7 at 480p than on V6 Max at 360p.

## V7: references and first frame

- Pass up to 30 images, 5 videos (3 to 30 s combined, 50 MB each, 1920 px a side) and 5 sounds (3 to
  30 s combined). Each field is an array, even for one asset: a bare value is ignored.
- Sounds need at least one reference image or video beside them.
- Tag each reference as `@image1`, `@video1`, `@audio1`, in upload order, with a space after the
  tag. Say what to take from each: "the coat in @image2 stays on", "only the camera move of @video1
  is used".
- A first frame (`image`) excludes every reference, and sets the aspect ratio.
- `aspectRatio: "auto"` follows the references and needs at least one.
- With a reference clip, the catalog description states two uses. It swaps a person or an object and
  keeps camera, cuts, and sound, or it borrows only the camera move. Name the one you want.

## V6: the style preset

- **Photoreal or any look the prompt sets itself:** V7 or V6 Max. They have no `style` field.
- **A listed preset look:** V6 T2V or I2V with `style` set to `anime`, `3d_animation`, `clay`,
  `comic`, or `cyberpunk`. The default is `anime` and the list holds no empty value.
- At authoring time the preset did not restyle a prompt about a real subject. On T2V at 360p, 2 s, a
  real golden retriever on a beach came back photoreal with `style` left out and with `anime`. A
  `3d_animation` run with a realistic prompt did too.
- So say the drawn look in the prompt as well ("anime cel-shaded, hand-drawn") and check the first
  take.
- **Exact wording:** T2V and I2V default `thinkingType` to `auto`, which can rewrite the prompt. Set
  `"disabled"` when the prompt is a shot script or holds written dialogue.

## Prompt structure

Write literal, visible facts in layers: subject and action, camera, light, sound. Mood words alone
("cinematic", "dramatic") give the model nothing to render.

- **Camera:** name the move, its speed, its angle, and its target: "a slow dolly-in from a slight
  low angle". Exclusions work the same way: "move straight toward it without rotating around it".
- **Light:** state direction, color, and how it falls on the key surface.
- **One shot, one move.** Short shots stay clean. Long single shots drift.
- **On-screen text, prices, counters, logos:** leave empty space and add them in assembly.

**Multi-shot.**

- On V7, write timed beats inside the duration ("0 to 5 s: ..."), one clear action each. Open with
  one sentence of story and each character's look and clothes. In a minute, 9 to 14 single-action
  shots held together at authoring time, and 15 busy ones did not.
- On V6 Max, T2V, and I2V, set `generateMultiClipSwitch: true` and mark each change with a cut
  phrase: "cut to", "then we see", "next shot". Without the switch, expect one continuous shot.
- Give every shot a change: an action, a camera move, a new angle. A static description gives the
  model no cut to make.
- Define each character once with fixed, checkable markers (one outfit and color, one distinctive
  feature) and repeat the same words in every shot. On V6 this is the only identity hold.

**Sound.** With `generateAudioSwitch` on, write the sound in the same prompt as the picture.

- Per shot: ambience, effects in screen order, music, spoken lines.
- Dialogue: one line and a short reply in quotes, with the delivery stated ("teasing, with a big
  smile"). With only speakers and topic, the model writes the lines itself.
- State what must be absent: "no music, no dialogue".

**First frame.** The clip opens on the image: prepare the still at the target ratio first.

- Prompt only what moves: one subject action, one secondary motion, the camera. For a portrait, add
  small life signs: "breathing, eye focus, subtle facial micro movements".
- Product photo: add a preserve clause naming the identifying parts ("keep the real shape, colors,
  and compartments, invent no features").
- Transformation: describe the end state of the subject.

**Extend.** Use a two-part prompt: what happens next, then a keep list.

> Continue the scene as the boy walks slowly forward across the hill. Keep the same character,
> clothing, environment, and anime style.

Leave `style` empty to keep the source look. Chain runs to pass the single-run cap.

## Single-job tools

- **Swap**: no prompt exists, the image is the whole instruction. Set `mode` on every run, since the
  schema states no default. `person` puts the subject of the image in place of the subject of the
  clip; `background` replaces the scene behind it. `originalSoundSwitch` defaults to true.
- **Lipsync**: `audio` wins over `text`. With `text`, `voice` picks one of 14 names or `Auto`. The
  price follows the length of the video.
- **VibeMV**: the video follows the song's length. `styleImage` counts only with `style: "Custom"`,
  and `lyrics` appear as subtitles. There is no shot or scene control, and no prompt.

Swap suits volume and pipeline steps: two inputs, a fixed operation. V7 suits a swap that needs
words, or an object rather than a person. When both fit, run one same-input test and compare.

## When to look elsewhere

- A shot that must land on a given end frame.
- A seeded run with references, or longer than 15 seconds.
- An edit confined to a mask or a time range.

Call `recommend` with the capability (`txt2video`, `img2video`, `video2video`, `audio2video`), the
user's own words, and the required input names in `features`.

## Worked example: a two-shot scene with dialogue

1. Member: V7, because the look is photoreal and the scene has two shots. `search` with
   `target="models"`, `query="pixverse"`, `public=true`, e.g. `model_pixverse-v7` (a live hit at
   authoring time: re-discover each session). No PixVerse hit: stop and report.
2. `model_schema_get` with that id confirms the durations, resolutions, and the audio switch.
3. `model_run` with `dry_run=true` and the draft payload:

   ```json
   {
     "prompt": "A fisherman in a yellow raincoat with a gray beard greets a late crew mate at a small harbor at dawn. Photoreal, low orange sun from the left raking across wet planks, no on-screen text. 0 to 4 s: wide shot, he coils a rope on the dock, slow dolly-in from a low angle. Sound: gulls, water lapping against wood, rope creaking, no music. 4 to 8 s: cut to a close-up of the same fisherman in the yellow raincoat with the gray beard, he looks up at the camera and says in a dry, amused voice: \"You're late. The fish aren't.\" Static camera. Sound: his voice, a distant boat engine starting.",
     "aspectRatio": "16:9",
     "duration": 8,
     "resolution": "480p",
     "generateAudioSwitch": true
   }
   ```

   This payload was priced, not run, at authoring time. Unattended, a billed run starts only inside
   a budget or count the task states. Otherwise report the estimate and stop.

4. `model_run` with the same payload and `wait=false`, then `jobs_wait` with the job id in
   `job_ids`. On a timeout, call it again with the returned `pending_job_ids`, never a second
   `model_run`.
5. `asset_display` the output. Check the cut, the raincoat and beard in both shots, the line against
   the lips, and the light direction.
6. Fix one thing at a time: change only the weak instruction and rerun. When the draft holds, set
   `resolution` to the final value, `dry_run` again, and run inside the same budget. V7 has no seed,
   so the final is a new take: check it again.
7. A take that ends mid-action goes to V6 Extend (`model_schema_get` first, same loop and budget
   rule) with the output as `video`, a next-action prompt with a keep list, and `duration` set to
   the seconds missing.

## Replaced members

Pixverse 5 and Pixverse 4.5 are tagged `Deprecated` and map to V7. V7 has no last frame, which both
had: for that input, use `recommend` with `img2video`.

## Check the result

Use what the job already returns, then one local look at the file.

- `ffprobe`: duration, size (V6 returned 640x360 at 360p at authoring time), audio stream present
  only when `generateAudioSwitch` is on.
- Look: extract frames at 4 per second into one contact sheet and judge drawn against photographic.
- Cuts: `ffmpeg -i clip.mp4 -vf "select='gt(scene,0.1)',metadata=print" -f null -` lists them, only
  when the brief asks for a single shot or a set number of shots.

## What you can control and keep consistent

- **References** (`referenceImages`, `referenceVideos`, `referenceAudios` on V7): hold characters,
  products, places, and style, borrow a camera move, or guide the sound.
- **First frame** (`image` on V7, V6 Max, I2V): the clip opens on it.
- **Shots** (timed beats on V7; `generateMultiClipSwitch` with cut phrases on V6 Max, T2V, I2V): one
  fixed character description repeated per shot.
- **Style preset** (`style` on T2V, I2V, Extend): a listed look, also stated in the prompt.
- **Extension** (`video`, `duration` on Extend): 1 to 15 s continued from the clip's ending.
- **Swap image and mode** (`image`, `mode` on Swap): which person or background enters the footage.
- **Seed and exact wording** (`seed` on V6; `thinkingType: "disabled"` on T2V, I2V): variations of a
  kept take; a shot script run verbatim.

## Common mistakes

- Sending `seed`, `negativePrompt`, `style`, or `generateMultiClipSwitch` to V7: none exists there.
- Combining `image` with references on V7. Pass the still as a reference instead.
- Forgetting `generateAudioSwitch`: the clip comes back silent.
- Counting on `style` to set the look with a real subject in the prompt.
- Turning the multi-clip switch on with a one-scene prompt: the model invents the cuts.
- Setting `aspectRatio` with a first frame: it is ignored. Resize the still.
- Reading Extend's `duration` as the total length: it is the seconds added.
- Accepting the first take: character details, camera moves, hands, and moving parts drift. Inspect
  each result against the brief.
- Fast action and fast camera moves show artifacts: simplify the move or run another take.
- A hinge or mechanism that bends wrong: rerun that shot with the action described step by step.
- Swap without `mode`, or with a source clip larger than 1920 pixels on a side.
