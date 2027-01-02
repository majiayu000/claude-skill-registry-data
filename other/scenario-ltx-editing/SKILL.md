---
name: scenario-ltx-editing
description: "Use when changing an existing video with LTX models on Scenario via MCP: retake a time range, replace a spoken line or sound, extend a clip, carry edited frames through a shot, render a 3D layout, playblast or CG render to a finished shot, reframe without cropping, upscale to 4K or 8K, dub into another language, clean plate, alpha matte, day to night, colorize, deblur, restore, add water, SDR to HDR, blend a composite. Keywords: LTX Retake, Extend, Shot Edit, Render to Real, V2V."
license: MIT
---

# Scenario LTX Video Editing

## Overview

The LTX editing members on Scenario are fixed-job tools: each takes one existing clip and does one
thing to it. Pick the member by the job, then read its contract with `model_schema_get`: source
caps, output caps and the prompt each one expects differ member by member. Find them with `search`
(`target="models"`, `query="ltx"`, `public=true`).

Making a new clip (text, first frame, audio-driven, reference sheet) belongs to the `scenario-ltx`
skill. Deterministic operations (cut, split, concat, frame export, grade, chroma key) belong to the
`scenario-video-editing` skill, and joining clips with sound to `scenario-video-assembly`.
Connection and the core loop: see the `scenario` skill. If a sibling skill named here is missing
from your available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs that regenerate or add footage (field names from the live schema):

| Job                         | Member                   | Inputs that trigger it                                                 |
| --------------------------- | ------------------------ | ---------------------------------------------------------------------- |
| Redo a time range           | LTX 2.3 Pro Retake       | `video` + `prompt` + `startTime` + `duration` + `retakeMode`           |
| Add footage before or after | LTX 2.3 Pro Extend Video | `video` + `duration` (seconds added) + `extendMode`; `prompt` optional |
| Carry an edited frame       | LTX Shot Edit            | `video` + `keyframeImages` + `prompt`; `keyframeTimes`, `editStrength` |
| Layout or playblast to shot | LTX Layout to Render     | `video` + `image` (look) + `prompt`; `keyframeImages`, `keyframeTimes` |
| Same, seeded, short clip    | LTX-2.5 Layout to Render | `referenceVideos` + `prompt`; `firstFrameImage`, `seed`                |
| CG or game render to real   | Render to Real           | `video` + `numFrames`; optional `image` (look), `prompt`, `intensity`  |
| Blend a rough paste-up      | LTX-2.5 Compositing      | `video`; `prompt` optional                                             |
| Dub into another language   | LTX Video Translation    | `video` + `targetLanguages`; `mode`                                    |

Jobs with a fixed transform (source caps at 24 fps). All take a one-item `referenceVideos` array,
except the last two, which take `video`:

| Job                     | Member                             | Prompt                         | Source cap  | Output fits   |
| ----------------------- | ---------------------------------- | ------------------------------ | ----------- | ------------- |
| Remove the people       | Clean Plate                        | the empty scene                | 5.33 s      | 1920x1920     |
| Matte for compositing   | Alpha Gen                          | none                           | 6.33 s      | 1920x1088     |
| Day to night            | Day to Night                       | the night look                 | 4.33 s      | 768x768       |
| Add water               | Water Simulation (Distilled, Full) | `ADD WATER` template           | 4.04-8 s    | 1920x1920     |
| Color a clean B&W clip  | Colorization                       | `COLORIZE` template            | 5.33 s      | 1920x1920     |
| Refocus                 | Deblur                             | `DEBLUR` template              | 5.33 s      | 1920x1920     |
| Compression repair      | Decompression                      | `ENHANCE QUALITY` template     | 5.33 s      | 1920x1920     |
| Damaged archive film    | Restore                            | period, place, light           | 2.04-4.33 s | 960x960       |
| Add fine texture        | Refine Details                     | optional, generic detail terms | 10.33 s     | 1024x1024     |
| HDR frames for grading  | SDR to HDR                         | none                           | 21 s        | source size   |
| Upscale to a named size | Video Upscale                      | none                           | 10 to 100 s | 1080p, 4k, 8k |
| New aspect ratio        | Video Reframe                      | none                           | 60 s        | 720p, 1080p   |

Rules the tables do not show (authoring-time figures, re-read each session):

- `referenceVideos`, `firstFrameImage`, `keyframeImages` and `keyframeTimes` are arrays even for one
  value: a bare asset id is ignored.
- The templates are in each prompt field's description. Copy the template whole and fill the
  bracketed parts; the capitalized trigger stays. The Restore prompt describes the scene and ends
  with the closing words its field gives.
- On the `referenceVideos` tools the cap is a frame count, and the output length is rounded down to
  a multiple of 8 frames plus one. A frame larger than the size limit comes back scaled down. Cut a
  longer source first (`scenario-video-editing`), and check each join after reassembly.
- Sound: the catalog states that Shot Edit, Compositing, Video Upscale and Render to Real keep it.
  The `referenceVideos` schemas say nothing. Keep the source track and lay it back over the result
  (`scenario-video-assembly`) when it matters.
- Full Water Simulation adds `negativePrompt` to its Distilled twin. Day to Night has one too,
  pre-filled. Every `referenceVideos` tool takes `seed`.
- Video Upscale takes `video` and defaults to `4k`. Its length cap follows the target at 24 fps:
  about 100 s at 1080p, 25 s at 4k, 10 s at 8k. The short side of the source must be at least 480
  px. Set `resolution` on every run.
- Use only members whose schema opens. At authoring time `search` still listed the 22b Retake and
  the LTX-2.5 Spatial Upscalers, and `model_schema_get` refused them with a 403.
- Alpha Gen returns a black and white matte (subject white), not a transparent video, and picks the
  subject by itself. SDR to HDR returns a zip of 16-bit OpenEXR frames plus an SDR preview: set
  `outputColorspace` to the grading space.
- Video Reframe keeps the original whole and generates around it. `anchor` places it; away from
  `center` the original cannot be enlarged more than 2x. No prompt directs the fill.

## Retake and extend

**Retake** regenerates one section and blends it into the rest. The change is located in time only:
no mask, nothing held inside the section.

- **The rest comes back close, not identical.** On a 4 s clip at authoring time, the picture drifted
  up to 0.6 s outside a 2 s section, and `replace_video` changed its sound. For an exact rest, scale
  the output to the source size, match its brightness, join it where the two match again or blend a
  few frames inside a fixed window, and lay the source track over it (`scenario-video-assembly`).
- A new picture over speech gets new lips: place the section in a pause, or lip-sync afterwards.
- Left and right can swap: a wave asked from the right hand came from the left.
- Select only the span with the defect and reissue roughly the prompt that made the clip.
- Write events that enter and leave ("a whale swims past behind her"), and **write the whole
  section, not only the event**. At authoring time, a prompt with only the event returned the
  original action.
- `retakeMode` picks `replace_audio`, `replace_video` or `replace_audio_and_video` (default). The
  prompt carries new sound or dialogue, a line in quotation marks. Sections run from 2 s to about 21
  s. The source runs at least 3 s and at most 32 MB. The bill follows its whole length, and the
  output is 1920x1080 or 1080x1920: another shape is center-cropped.
- The member has no seed: a rerun is a new take.
- A new line of dialogue is typed, never supplied: no member here syncs lips to an audio file on
  existing footage. For that, run `recommend` with `video2video` and the user's words.

**Extend Video** adds 2 to 20 whole seconds before (`extendMode: "start"`) or after (`"end"`, the
default) a clip of at least 3 s and at most 100 MB. `duration` is the footage added, not the total.

- Describe the next actions only. Without a prompt the clip just continues.
- A clip that is not 16:9 or 9:16 is center-cropped to one of them. Conform the source first.
- A new camera angle asked by prompt reportedly does not appear: generate that shot apart, with
  `scenario-ltx`.
- Read the delivered length off `asset_get` before chaining a second extension.

## Carry an edited frame through a shot

Shot Edit applies a change you have already painted into one or more stills.

1. Export the frame with `model_scenario-video-to-image-seq`, the platform's one frame-export tool
   (see `scenario-video-editing` for frame order).
2. Edit that frame with an image editing model (`recommend` with `img2img`). Keep the clip's aspect
   ratio and everything outside the edit as in the source.
3. Run Shot Edit with `video`, `keyframeImages` and one short `prompt` that starts with a verb: add,
   remove, replace or relight. One frame is taken as the first frame; for several, give
   `keyframeTimes` in seconds in the same order.
4. Tune `editStrength` (0.5 to 1.5, default 1) when the change is too faint or spills.

The source must be constant 20 to 30 fps, at most 241 frames and 1920x1080 at authoring time.

## Renders and layouts to finished shots

**LTX Layout to Render** takes a gray blockout, previs or playblast and renders the whole picture.
It keeps motion, camera, framing, size, frame rate and length.

- Build only enough geometry for camera, composition and perspective.
- `image` (required) sets style, materials and light. It is center-cropped to the video's size.
- Up to 3 finished stills in `keyframeImages` pin given moments, with `keyframeTimes` in seconds and
  `keyframeStrengths` from 0 to 1.
- To keep a character consistent, repaint the first frame. Use it as `image` and as a keyframe at 0.
- The source is constant 20 to 60 fps, at most 385 frames (about 16 s at 24 fps). Its long side is
  at most 1920 px and its short side at least 512 px.

**LTX-2.5 Layout to Render** does the same up to 10.33 s and adds `seed`. Its optional
`firstFrameImage` lands on the first frame, so make it match the layout's opening frame. Write one
or two sentences describing the finished shot, without the words "clay", "3D" or "Unreal".

**Render to Real** takes a finished CG, 3D or game render and pushes it one way, toward photoreal.

- Set `numFrames` from the source: length is `numFrames` over `framesPerSecond`, and the default of
  121 at 24 fps is about 5 s. `720p` holds about 6 s and `480p` about 15 s.
- `intensity` sets how far (`light`, `strong`, `strong-v2`, the default). `image` sets the look of
  the opening frame; keep it close to the render's first frame.
- Open the prompt with the `3DREAL` trigger, then one sentence with subject, action, materials and
  light. The result follows the quality of the source animation.
- `enableDetailRefine` doubles width and height in a second pass at about four times the cost: draft
  with it off.

## Dub a talking video

Video Translation translates the speech, re-syncs the lips and keeps the music and effects. It takes
4 to 208 s, up to 1920x1080 and 200 MB.

- `targetLanguages` is an array: `en`, `fr`, `es`, `de`, `it`, `ko`, `pt`. One video comes back per
  language, and each one is billed. It defaults to `["es"]`: set it.
- `mode`: `audio_and_faces` (default), `audio_only` (picture untouched), or `audio_and_full_video`
  for faces that are hard to see, at about 2.7 times the price.

## When to look elsewhere

- An edit from a text instruction alone (swap an outfit, change the weather) has no member here.
  Shot Edit needs an edited frame; Retake changes a span of time, not a region.
- Most `referenceVideos` tools take only a few seconds and several return small frames. A
  delivery-size or long clip needs chunks, or another instrument.
- Among the one-step tools, relight means day to night, removal means people, added elements mean
  water. Any other change goes through Shot Edit, or Compositing for a pasted element.
- None of these members transfers motion from a pose or depth map.

Call `recommend` with `video2video` and the user's own words, and read the whole list: purpose-built
members can sit well below the top.

## Check the result

- `ffprobe`: size, audio stream, and length equal to the source (5.0 s in, 5.03 s out on Retake at
  authoring time).
- Look: frames every 0.5 s in one contact sheet.
- Section only, when the brief limits the edit to a window: the frame difference to the source (at
  the output size) rises inside, and shows how far the change spills outside.

## Worked example: retake a faulty two seconds

A 10 s clip is good except from 4 s to 6 s, where a hand deforms.

1. `search` with `target="models"`, `query="ltx"`, `public=true`, and take the Pro Retake member. No
   hit: stop and report.
2. `model_schema_get` with that id.
3. Check the source with `asset_get`: at least 3 s, under the size cap, 16:9 or 9:16.
4. `model_run` with that `model_id`, `dry_run=true`, and the exact
   `parameters={"video": "asset_clip", "prompt": "She lifts the cup with her right hand, takes a slow sip and sets it back on the saucer. Soft cafe ambience, the cup clinks on the saucer.", "retakeMode": "replace_audio_and_video", "startTime": 4, "duration": 2, "aspectRatio": "auto"}`.
   Unattended, run the billed step only inside a budget or count the task states; otherwise report
   the `dry_run` price and stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the job id in
   `job_ids`. On timeout, call it again with the returned `pending_job_ids`, never a second
   `model_run`.
6. `asset_download` the result. Check both joins, at 4 s and 6 s, and the sound against the source.

## What you can control and keep consistent

- **Time window** (Retake `startTime`, `duration`, `retakeMode`): redo one span, picture, sound or
  both. For an exact rest, lay the source back.
- **Edited frames** (Shot Edit `keyframeImages`, `keyframeTimes`, `editStrength`): a change painted
  on stills carried through the clip at chosen seconds.
- **Look and pinned moments** (Layout to Render `image`, `keyframeImages`, `keyframeTimes`; Render
  to Real `image`, `intensity`): motion and camera kept, look set by one image, up to 3 stills
  pinned.
- **Framing** (Video Reframe `anchor`, `aspectRatio`): where the original sits in the new shape.

## Common mistakes

- Sending Shot Edit an instruction with no edited frame, or an edited frame at another aspect ratio.
- Using Retake for a change that must persist to the end of the clip: the section rejoins the
  original. Set the section to run to the end, or regenerate the shot.
- Paraphrasing a template prompt and dropping its trigger word.
- Feeding a 1080p clip to Day to Night, Restore or Refine Details and expecting 1080p back.
- Asking Clean Plate to remove an object, or naming in its prompt what to take out.
- Passing a style reference as `firstFrameImage` on LTX-2.5 Layout to Render: it lands on the first
  frame. LTX Layout to Render takes a style reference in `image`.
- Trusting a generative upscale or detail pass on faces and text: both can be reinterpreted.
- Using Deblur for motion blur or camera shake: its template names defocus only.
