---
name: scenario-flux-video
description: "Use when generating, extending, editing, or upscaling video with FLUX models on Scenario via MCP: text-to-video with native sound and dialogue, image-to-video, reference images, clips or audio held in a video, first and last frame, keyframes pinned to exact frames, continuing a clip, instruction edits (relight, restyle, new setting), video upscaling, 4K. Keywords: FLUX 3.1, FLUX.3 Video, FLUX.3 Max, FLUX Video Upscale, Black Forest Labs, T2V, I2V, R2V, V2V."
license: MIT
---

# Scenario FLUX Video

## Overview

FLUX video members on Scenario are single-purpose: each one takes one input shape and does one job.
Picking the member is picking the job. Three generations of contract coexist:

- **FLUX 3.1**: text, first frame, and references, up to 2160p, each with a Fast twin.
- **FLUX.3**: the jobs 3.1 does not have (two frames, keyframes, extend, edit) and a sound switch.
- **FLUX.3 Max**: text, image, and keyframes with a `seed` and a `reasoningLevel`.

Discover members with `search` and treat `model_schema_get` as the contract.

Connection and the core loop: see the `scenario` skill; model-agnostic video work: `scenario-video`;
cutting clips together: `scenario-video-assembly`. If a sibling skill named here is missing from
your available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by the input that triggers them (member names and caps at authoring time):

| Job                                | Input that triggers it                        | Member                               |
| ---------------------------------- | --------------------------------------------- | ------------------------------------ |
| Shot from text                     | `prompt` alone                                | 3.1 Text to Video, or its Fast twin  |
| Animate a still                    | `image` as the opening frame                  | 3.1 Image to Video, or its Fast twin |
| Hold a subject, place, or voice    | `referenceImages`, `-Videos`, `-Audio`        | 3.1 Reference to Video, or Fast      |
| Text or still, silent or seeded    | as above, plus `generateAudio` or `seed`      | FLUX.3 (sound switch), Max (both)    |
| Open on one image, land on another | `image` plus `endImage`                       | FLUX.3 First Last Frame to Video     |
| Same, with a seed                  | `image` plus `lastFrameImage`                 | FLUX.3 Max Image to Video            |
| Pass through pinned images         | `keyframes`, each an `image` and `frameIndex` | FLUX.3 Keyframes to Video, or Max    |
| Continue a clip                    | `video` plus a prompt for what happens next   | FLUX.3 Extend Video                  |
| Change a clip by instruction       | `video` plus one instruction                  | FLUX.3 Edit Video                    |
| Change a clip toward a reference   | `referenceVideos` plus `referenceImages`      | 3.1 Reference to Video, or Fast      |
| Upscale a clip                     | `video` plus `upscaleFactor`                  | FLUX Video Upscale                   |

Member contracts:

| Members                      | `duration`                       | `resolution`       | Extras or source limits                   |
| ---------------------------- | -------------------------------- | ------------------ | ----------------------------------------- |
| 3.1, all six                 | string, `"auto"` or `"5"`-`"20"` | 720p to 2160p      | sound always on, no seed                  |
| FLUX.3 text, image           | string, `"auto"` or `"5"`-`"20"` | 720p, 1080p        | `generateAudio`                           |
| FLUX.3 first-last, keyframes | number, 5 to 20, default 5       | 720p, 1080p        | `generateAudio`                           |
| FLUX.3 Max (all three)       | number, 5 to 20, default 5       | 720p, 1080p        | `generateAudio`, `reasoningLevel`, `seed` |
| FLUX.3 Extend                | string, length of the new part   | 720p, 1080p        | source under 15 s and 50 MB               |
| FLUX.3 Edit                  | follows the source               | follows the source | MP4 under 15 s and 50 MB, prompt only     |
| FLUX Video Upscale           | follows the source               | 1.5x to 5x         | source up to 60 s and 50 MB               |

- **Set `duration` on every member that has the field** (Edit does not). It defaults to `auto` on
  the string members, and `auto` is priced as 20 seconds.
- `duration` is a string on some members and a number on others. Copying a payload across members
  breaks on this field first.
- `resolution` defaults to `1080p`. On 3.1, anything above 720p is generated at 720p and upscaled.
- `aspectRatio` defaults to `auto`. The range is 21:9 to 9:16, and 3.1 adds 9:21.
- Only the Max members take a `seed`. No member takes a mask or a negative prompt.
- The prompt cap is 4,096 characters on Edit and 10,000 on the others.

## References (FLUX 3.1 Reference to Video)

- Give 1 to 8 references in total across `referenceImages`, `referenceVideos`, and `referenceAudio`.
  At least one is required: `dry_run` still prices a call without any, and the job then fails. Each
  field is an array, even for one asset: a bare value is ignored.
- Name each one in the prompt by type and order: "the monk from image 1", "the camera move of video
  1", "the voice in audio 1". State what to take from it.
- Only the first 20 seconds of each clip or track are used. A video reference is an MP4 of at most
  50 MB.
- A reference video is either edited or used to drive motion: the prompt says which. The schema does
  not tie the output length to the clip, so set `duration` to match it.
- An audio reference is guidance. The schema promises no lip sync to it, though authoring-time runs
  gave usable sync. When the mouth must follow a given track exactly, run `recommend` with
  `audio2video`.

## Frames pin the shot, the prompt moves it

- **Start frame**: the clip opens on the image. The prompt describes motion, camera, and sound, not
  the picture again.
- **Two frames**: the dedicated FLUX.3 member requires `endImage`. The Max image member takes
  `lastFrameImage`, optional. The first frame is required on both, so an end frame alone is not
  possible.
- **Keyframes**: 1 to 10 entries on a 24 fps timeline, each with a unique `frameIndex` between 0 and
  24 times `duration`. An image at 4 seconds is index 96. Set `duration` first: it bounds the
  indexes. Pass an array even for one entry.
- Keyframes are frames the shot passes through in order. They are not subject references: a
  character sheet or a product cutout pinned as a keyframe appears on screen as is. Use the 3.1
  reference member for those.
- **A continuous move needs keyframes that are views of one place.** One authoring-time run used a
  16:9 still of a room and two push-in crops of it (68 and 42 percent, scaled back to full size).
  They were pinned at indexes 0, 60, and 120 with `duration` 5, 720p, and the prompt "One continuous
  take, no cuts. The camera pushes slowly forward toward the vase on the table." It returned one
  smooth push-in through the three views, with no cut.
- Three unrelated stills (a woman, a cafe, a bottle) pinned the same way gave a slideshow at
  authoring time: hard cuts in two runs, a crossfade in another, and an extra generated shot in one.
- A portrait image pinned in a 16:9 clip was center-cropped, not stretched, at authoring time.
- Make every frame at the ratio of the clip and set `aspectRatio` to it. The first-last-frame member
  once returned a frame size that differed from its input images. Check the dimensions of the first
  output before a batch.

## Sound, dialogue, and prompt shape

There is no script field: speech, effects, and ambience are all written in the prompt.

- **FLUX.3 and Max**: `generateAudio` is on by default and included at no extra cost. Set it to
  false for a silent clip.
- **FLUX 3.1**: no switch exists. The catalog description states that sound is always on and mono,
  and that asking for silence in the prompt does not remove it. For a silent clip, drop the track in
  the edit or use a FLUX.3 member.

**Before a FLUX 3.1 run, read [references/flux-3-1.md](references/flux-3-1.md)**: what about 100
clips showed on prompts, references, speech, and failures. In short: one subject, one slow action,
one slow camera move. Live action with people acting, crowds, and complex action often fail.

Practitioner reports on FLUX.3, not run on Scenario at authoring time:

- A one-line intent prompt can return a multi-shot clip with invented dialogue. Write every line,
  with its speaker, when the words matter or captions must match.
- Cuts appeared inside shots requested as one take. Watch the result.
- Ask for a non-cinematic look by name (home video, handheld, animation).
- Audio was the weak part: crackle and rushed dialogue. For a clean track, build sound separately
  (`recommend` with `video2audio` or `txt2audio`).
- Fast camera moves such as a whip pan were not followed. Keep one move per shot.

## Draft to final

`resolution` and `duration` are the cost inputs. `dry_run` the exact payload at every step.

1. Draft at `720p` with `duration` at its minimum. At authoring time, on one 5 s 720p text payload,
   3.1 Fast quoted lowest, then 3.1. Fast saves little and drifts more from the prompt and the
   still. FLUX.3 and FLUX.3 Max quoted the same, above both.
2. So a FLUX.3 draft saves nothing over Max. When the job needs Max, draft on Max: fix `seed` while
   you adjust the prompt, so one change is visible at a time.
3. Without a seed, a rerun at a higher setting is a new take. To keep an approved take, upscale that
   clip instead of rerunning it.
4. `reasoningLevel` defaults to `high`, which reasons about and expands the prompt and runs slower.
   Try `low` when the prompt is already complete (untested at authoring time).
5. Upscale last. The price follows the long edge of the result.
   - `creativity` 0 (the default) stays faithful, up to 3x. Only this mode reads the optional
     prompt.
   - `creativity` 1 adds detail, up to 5x, and ignores the prompt.

## Continue or change an existing clip

- **Extend** continues from the final frames of the source. The prompt describes what happens next,
  not the whole scene.
- Extend returns the new part alone. At authoring time, a 5 s source with `duration` "5" came back
  as a 5 s clip that opens on the source's last frame without a jump. So extensions chain, and the
  pieces are joined afterwards (`scenario-video-assembly`).
- **Edit** re-renders the clip with its motion, timing, and framing. It suits a relight, a change of
  weather or setting, a restyle, and a new material. A swap can only be described in words. When a
  picture shows the new object or character, use the 3.1 reference member.
- Whether Edit and the upscaler keep the source audio is not stated in the schema. Check the first
  result and keep the original track for a remux.

## When to look elsewhere

Run `recommend` with the capability (`txt2video`, `img2video`, `video2video`) and the user's own
words before committing. A member too new to be measured is missing from the ranking, not ranked
low. When two picks are close and the output matters, run one same-input test. Unattended, only
inside the task's budget or count; otherwise report both prices.

Hard limits that send the request elsewhere:

- Lip sync to a supplied track: `audio2video`.
- An edit confined to a mask or a time range, or an exact seed on a reference run.
- A source of 15 seconds or more to edit or extend: cut it first with `model_scenario-video-cut` (a
  fixed platform utility), then rejoin the parts.
- A single generation longer than 20 seconds, or extending a clip backward.

## Worked example: relight a composited clip

A 6 second MP4 shows a car keyed from a studio shoot and placed over a sunset road plate. The light
on the car does not match the plate.

1. `recommend` with `capability="video2video"` and the user's request as `prompt`. It also ranks
   purpose-built compositing members. Continue here when a FLUX member is chosen or the user asked
   for FLUX. Stop and report on `no_match`.
2. `model_schema_get` on the edit member, e.g. `model_bfl-flux-3-edit-video` (a live hit at
   authoring time: re-discover each session with `search`, `target="models"`, `query="flux"`,
   `public=true`). Confirm that `video` and `prompt` are the only fields, and read the source
   limits.
3. `upload_asset` the clip (see the `scenario` skill) for its asset id.
4. `model_run` with `dry_run=true` and
   `parameters={"prompt": "Relight the car to match the sunset road: warm low sun on the roof and windshield, a darker body, and a contact shadow under the car on the asphalt.", "video": "asset_x"}`.
   The price follows the length of the source. Unattended, run only inside a budget or count the
   task states. Otherwise report the price and stop.
5. Run the same call with `wait=false`, then `jobs_wait` with the job id in `job_ids`. On timeout,
   call it again with the returned `pending_job_ids`, never a second `model_run`.
6. `asset_display` the result beside the source. Check the light, then the motion and framing, then
   whether the audio survived.
7. If one fault remains, such as a green edge on the glass, add one sentence that names it and rerun
   from the original clip.
8. `asset_download` the final, or upscale it first.

## Check the result

Use what the job already returns, then one local look at the file.

- `ffprobe` the file: size (FLUX.3 returned 1280x704 for 720p at authoring time), duration (5.04 s
  for `duration` 5), audio stream present or absent as asked.
- Keyframes: extract the frames at index / 24 seconds into one contact sheet and look once.
- Cuts, only when the brief asks for one continuous shot:
  `ffmpeg -i clip.mp4 -vf "select='gt(scene,0.05)',metadata=print" -f null -` lists candidates
  (frame 2 is usually false).

## What you can control and keep consistent

- **References** (`referenceImages`, `referenceVideos`, `referenceAudio` on 3.1 Reference to Video):
  hold a character, product, place, or sound, or borrow a clip's motion.
- **First and last frame** (`image` plus `endImage` on First Last Frame, `lastFrameImage` on Max
  Image to Video): fix where a shot opens and lands.
- **Keyframes** (`keyframes`): decide when each image appears.
- **Continuation from a clip** (`video` plus `duration` on Extend): the new part starts on the
  source's last frames, so pieces chain.
- **One instruction on an existing clip** (`prompt` on Edit): change the look while motion, timing,
  and framing are kept.
- **Seed** (`seed`, Max only): move one prompt clause at a time on the same take.

## Common mistakes

- **Leaving `duration` on `auto`**: it is priced at the 20 second maximum. Set the seconds.
- **Pinning a character sheet as a keyframe or start frame**: the image is shown as a frame, white
  background included. Pass it as a reference on 3.1, or build the actual frame first (`recommend`
  with `img2img`).
- **Using `endImage` on the Max member or `lastFrameImage` on the first-last-frame one**: the
  end-frame field has a different name per member.
- **Describing the whole scene to Edit**: write the change, and name what must stay only when it
  drifted.
- **Stacking edits on an edited clip**: each pass re-renders every frame. Go back to the original
  with one fuller instruction.
