---
name: scenario-viggle-video
description: "Use when moving a character with existing footage using Viggle video models on Scenario via MCP: motion transfer from a dance, fight, or action clip onto one character image, character replacement of one to five people in a clip, a character alone on a solid color or with an alpha mask video for compositing, or a fixed 2x video upscale. Keywords: Viggle V4, Video Remix, Viggle Animate, Video Upscale, video to video, swap, recast, driving video, green screen."
license: MIT
---

# Scenario Viggle Video

## Overview

Viggle's video family on Scenario edits footage that already exists. Every member is video-to-video
(`video2video`): a clip always goes in, and the output follows that clip's motion, timing, and
length. Three jobs are covered: motion transfer onto one character image, replacement of the people
in a clip by character images, and a 2x upscale. Nothing here generates a shot from text or from a
still alone.

Discover the members with `search` and treat `model_schema_get` as the contract. The same search
returns Viggle members of other output types. For skeleton animation as GLB or FBX from the clip,
hand off to `scenario-video-to-motion`.

Connection and the core loop: see the `scenario` skill; model-agnostic video work: `scenario-video`.
If a sibling skill named here is missing from your available skills, load it with `skill_get`
(Scenario MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install);
unattended, proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

| Job                                     | Member        | Required inputs                   | Optional inputs                     |
| --------------------------------------- | ------------- | --------------------------------- | ----------------------------------- |
| One character copies a clip's motion    | Video Remix   | `characterImage`, `motionVideo`   | `backgroundMode`, `backgroundColor` |
| Replace 1 to 5 people in a clip         | Animate       | `characterImages`, `drivingVideo` | `prompt`                            |
| Double the width and height of any clip | Video Upscale | `video`                           | none                                |

Limits read from the schemas at authoring time (read them again before a run):

- Video Remix: no clip length limit stated; even width and height, each at least 64 px. A 3.75 s
  clip ran, so this is the member for a clip under Animate's 5 seconds.
- Animate: clip of 5 to 15 seconds; `characterImages` is an array of 1 to 5; prompt up to 4,096
  characters.
- Video Upscale: clip of 0.5 to 600 seconds; even width and height.
- Every video input carries `cost_impact`: the price follows the clip, so trim before pricing.
- Videos cap at 100 MB and images at 20 MB on every member.
- No member exposes a seed, a resolution, a duration, or an aspect ratio: the source clip decides.
- No schema says whether the clip's audio survives. Check the output, and lay the original track
  back with `model_scenario-compose-video` when it is missing.

## Pick the member by what must come back

- **The character inside the original scene, one performer.** Video Remix with `backgroundMode` left
  at `original` keeps the background of the motion video. The character kept the light of its still
  at authoring time, so start from a still lit like the scene.
- **The character alone, for compositing.** Video Remix is the only member with a background switch.
  `solid` fills the background with one color and requires `backgroundColor` as a hex code
  (`#00FF00`); that field is valid only with `solid`. `transparent` also returns an alpha mask video
  next to the clip: expect two video assets and keep both. One run at authoring time returned two
  1280x720, 5 s, 25 fps videos for a 5 s source: the character on black and a white-on-black mask.
  The schema does not state an embedded alpha channel, so composite with the mask.
- **Several people replaced at once.** The schema says each image replaces one person "in order". At
  authoring time, three runs on a 5 s clip of two performers side by side (woman left, man right,
  gray studio) applied only the first image in the array, to the performer it resembles.
  - [woman, man] changed the woman, [man, woman] changed the man; the other performer came back
    unchanged and the second image was unused.
  - With a prompt telling it to replace both, both performers became the first character.
  - Reordering does not make both land. For two characters in one clip, run Video Remix once per
    person on a clip cropped to one performer (`model_scenario-compose-video` with a custom canvas
    and a negative `x` or `y`, the one deterministic compositor, so the id is fixed) and lay both
    results back at their place on the original clip with the same compositor, or run `recommend`
    with `video2video` and say "replace the two people with my two characters".

With one character on the original background, Video Remix and Animate overlap. When both fit, run
the same clip and image through each once and keep the better take.

The Animate `prompt` is "guidance on the style or content of the video". Character images stay
required, so a prompt cannot edit a clip alone, and the schema states no prompt-driven change of
outfit, scene, or object.

## Inputs that transfer well

The schemas say one thing about the character image: a full-body shot works best. The points below
are reported by practitioners on the provider's own app (untested on Scenario at authoring time:
check the first output).

- Character image: full body, facing forward, standing, arms at the sides, clean background, sharp,
  not a distant shot.
- Driving video: every performer clearly visible for the whole clip, smooth movement, a
  high-resolution source.
- Variants: keep one driving video and change only the character image to get several versions with
  identical movement.
- The output is a moving clip and nothing more. Sound design, background changes, and assembly are
  separate steps.

Prepare the clip before the first `dry_run`: `asset_get` returns its duration and dimensions. Trim
it with `model_scenario-video-cut` and resize it to even dimensions with
`model_scenario-resize-video`. For footage longer than the Animate window:

1. Cut it into sections with `model_scenario-video-split`.
2. Run each with the same character array.
3. Join the results with `model_scenario-video-concat`.

Every `model_scenario-*` id here is fixed: each is Scenario's single deterministic tool for the
operation.

## When to pick this family, when to look elsewhere

Hard limits: no text-to-video or image-to-video, no instruction-only edit, no face-only swap, no
audio input, at most five people replaced per run, and no control over resolution or frame rate.

Two lanes do motion transfer and character replacement. The purpose-built members here take fixed
inputs and need no prompt, which suits volume and pipeline steps. General-purpose video models that
accept a reference video plus character references take a prompt and can change more of the shot
(Kling Motion Control, for example). Do not pick between the lanes from memory: call `recommend`
with `capability: "video2video"` and the user's own words ("replace the two dancers with my
characters, keep the camera and the room"). Ask with the capability of the input you really hold (an
edit that starts from one frame can be asked as `img2video`), and read the whole list: purpose-built
members can sit below the first three. When two candidates are close and the output matters, run one
same-input test. Unattended, only inside the task's budget or count; otherwise report both prices.
For an upscale to a named resolution, call `recommend` with the same capability and the target
stated in the prompt.

## Worked example: one dancer replaced by a character

The user has a 22-second clip of one dancer and one image of the new character.

1. `search` with `target="models"`, `query="viggle"`, `public=true`. Take the hit whose description
   states replacement of people (Animate at authoring time). Re-discover each session; no hit: stop
   and report.
2. `model_schema_get` with that id. Confirm the clip window, the array length, and the field names.
3. `upload_asset` the clip (`kind: "video"`) and the character image per the `scenario` skill.
4. `asset_get` the clip. At 22 seconds it exceeds the window. Ask which part to keep, or split it
   and join the results (`scenario-video-assembly`). Here the user keeps 12 seconds, cut with
   `model_scenario-video-cut`. Unattended, with no part named, split.
5. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"characterImages": ["asset_char"], "drivingVideo": "asset_clip_12s", "prompt": "A stylized character dances in the same room, lighting and camera unchanged"}`.
   Unattended, run only inside a budget or count the task states; otherwise report the price and
   stop.
6. Run the same payload with `wait=false`, then `jobs_wait` with the returned job id, re-called with
   `pending_job_ids` on timeout. A timeout is not a failure and never justifies a second
   `model_run`.
7. `asset_display` the result. Check the hands and faces on turns and whether the audio is present.
8. Optional: pass the approved clip as `video` to the upscale member, with its own
   `model_schema_get` and `dry_run` first, inside the same budget.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe`: duration within 0.1 s of the driving video, size (at authoring time 1280x736 for a
  1280x720 source, 854x480 kept), frame rate (a 24 fps clip came back at 25), audio stream present
  or not.
- One contact sheet of four frames: every performer checked against its character image; an
  unchanged performer means that image was not used.

## What you can control and keep consistent

- **Driving or motion video** (`drivingVideo` on Animate, `motionVideo` on Video Remix): the output
  keeps its motion, timing and length; one clip with several character images gives variants with
  identical movement.
- **Character image** (`characterImage` on Video Remix, `characterImages` on Animate): who performs.
  On Animate only the first image was applied at authoring time, so plan one character per run.
- **Background mode** (`backgroundMode`, `backgroundColor` on Video Remix): original scene, a solid
  hex color, or transparent with a separate alpha mask video.
- **Guidance prompt** (`prompt` on Animate): style or content guidance; character images stay
  required.

## Common mistakes

- Asking this family for a clip from a prompt or a still alone: every member needs a source video.
- A bare string in `characterImages`: one image goes as `["asset_x"]`.
- Sending Animate a clip shorter than 5 or longer than 15 seconds: trim or split first.
- Setting `backgroundColor` without `backgroundMode: "solid"`, or `solid` without a color.
- Expecting one file with an alpha channel from `transparent`: the schema describes a clip plus a
  separate alpha mask video.
- Odd pixel dimensions on a clip: resize to even width and height before the run.
- Pricing on the untrimmed clip: the clip drives the cost, so `dry_run` the final payload.
- Asking the upscaler for a named resolution: it is 2x, whatever the source size.
