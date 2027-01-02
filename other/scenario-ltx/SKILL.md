---
name: scenario-ltx
description: "Use when generating video with LTX models on Scenario via MCP: text-to-video, image-to-video from a first frame, first and last frame, multi-shot in one prompt, native sound and spoken lines, audio-driven video or lip sync from a voice or song track, camera presets, cinemagraph loops, slow motion from a still, reference sheet to video. Keywords: LTX-2.5 Pro and Fast, Lightricks, Audio to Video, T2V, I2V, A2V, 4K, 50 fps, 20 seconds."
license: MIT
---

# Scenario LTX Video

## Overview

LTX, Lightricks' video family on Scenario, is a set of separate members, each with its own input
contract. The member you pick decides the job, and the inputs you pass decide the mode. Find the
members with `search` (`target="models"`, `query="ltx"`, `public=true`) and treat `model_schema_get`
as the contract: the lines agree on little beyond `prompt`.

This skill covers the members that make a new clip. Changing a clip that exists (retake a time
range, extend, shot edit, reframe, upscale, restore, dub, render a layout) belongs to the
`scenario-ltx-editing` skill. Connection and the core loop: see the `scenario` skill; model-agnostic
video work: the `scenario-video` skill. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs, and the input that triggers each:

| Job                    | Member line                   | Inputs                                                    |
| ---------------------- | ----------------------------- | --------------------------------------------------------- |
| Text to video          | Pro, Fast                     | `prompt` alone                                            |
| First frame            | Pro, Fast                     | `image` + `prompt`                                        |
| First and last frame   | Pro, Fast                     | `image` + `lastFrameImage` + `prompt`                     |
| Multi-shot             | Pro, Fast                     | several connected shots written in the one `prompt`       |
| Sound and speech       | Pro, Fast                     | `generateAudio` (default true), sound written in `prompt` |
| Audio-driven video     | Audio to Video (Pro, Fast)    | `audio` (required) + `prompt` and/or `image`              |
| Cinemagraph loop       | Cinemagraph (Distilled, Full) | `image` + trigger `prompt` + `numFrames`                  |
| Slow motion from still | Slow Motion                   | `image` + `prompt` + `motionSpeed`                        |
| Reference sheet        | Reference Sheet               | `referenceVideos` (the sheet as a still clip) + `prompt`  |

Limits per line, at authoring time (re-read them on every session):

| Line                | Length                                | Size                     | Notes                                             |
| ------------------- | ------------------------------------- | ------------------------ | ------------------------------------------------- |
| Pro                 | 6, 8 or 10 s                          | 720p to 4k, 24 to 50 fps | every frame rate at every resolution              |
| Fast                | 6 to 20 s in steps of 2               | 720p to 4k, 24 to 50 fps | over 10 s only at 720p or 1080p with 24 or 25 fps |
| Audio to Video Pro  | the track, up to 10 s                 | 720p to 4k               | no `generateAudio`: the track is the sound        |
| Audio to Video Fast | the track, up to 20 s                 | 720p to 4k               | over 10 s only at 720p or 1080p                   |
| Cinemagraph         | 9 to 121 frames at 24 fps, default 25 | image size, fits 1920    | silent; `seed`; Full adds `negativePrompt`        |
| Slow Motion         | 9 to 121 frames, default 121          | image size, fits 1920    | silent; `seed`                                    |
| Reference Sheet     | not settable                          | fits 768x768             | `seed`; the only reference path of the family     |

Rules the tables do not show:

- The Pro and Fast lines, audio-driven members included, have no `seed`, no `negativePrompt` and no
  reference images.
- `lastFrameImage` requires `image`.
- `numFrames` counts in steps of 8 from 9. The Cinemagraph default of 25 is about one second: set
  121 for five.
- `cameraMotion` (Pro, Fast and their Audio to Video members) takes one preset per call: `dolly_in`,
  `dolly_out`, `dolly_left`, `dolly_right`, `jib_up`, `jib_down`, `static`, `focus_shift`. It
  defaults to `static`. A preset moves far on a short clip: `dolly_in` made a face 2.4 times larger
  in 3.8 s at authoring time. For a slow push, run `static` and zoom to about 1.15 in the edit.
- `aspectRatio` is `auto`, 16:9, 9:16, 1:1, 3:2 or 2:3. `auto` picks the shape closest to the first
  frame and falls back to 16:9 without one.
- `dry_run` prices a payload without checking the cross-field limits: a 20 s 4k 50 fps request on
  Fast returned a quote at authoring time. Check the combination against the schema text.

Members to avoid (an old id maps to its successor in the `deprecated:<id>` tag of the catalog hit):

| Listed member                   | Use instead                       |
| ------------------------------- | --------------------------------- |
| LTX 2.3 Pro                     | current Pro member                |
| LTX 2.3 Fast, LTX-2.3 22b Fast  | current Fast member               |
| LTX-2.3 Pro Audio to Video      | current Pro Audio to Video member |
| LTX-2.3 22b, 22b Audio to Video | current Pro or Fast equivalent    |

The 22b members still appear in `search` without a `Deprecated` tag. At authoring time
`model_schema_get` answered 410 for 22b Fast, naming LTX-2.5 Fast, and 403 for the others. Plan
around a 22b member only when its schema opens.

## Prompt structure

Practitioners report the patterns below, many on the previous generation: judge the first draft,
sound on.

Write one paragraph in present tense with five blocks: subject, action, setting, camera, sound.

- Write the action as ordered physical beats: "He lands hard, slides across gravel, regains balance,
  launches into the next jump."
- Size the action to the clip. Too much in a short clip gets dropped; too little in a long one gives
  idle stretches. Five or six core actions is the ceiling.
- Show emotion as filmable behavior (eyes, shoulders, breath), and skip intensity words.
- With a first frame, do not redescribe the image. Write what moves next, how the camera responds,
  and what sound emerges.
- Put readable text (labels, signs) in the first frame. Text asked for in the prompt tends to come
  out misspelled.
- When the end state is known, pass it as `lastFrameImage` and keep the prompt to the action between
  the two frames. The moment an event happens cannot be prompted; a last frame pins it.

**Multi-shot (Pro, Fast).** There is no switch and no per-shot field.

- Write two to four shots in order, label them (Shot 1, Shot 2) and name each cut in the text.
- At every cut, restate the shot size, the full subject description ("the same woman in the same
  yellow raincoat", never a pronoun) and the setting. Say whether the sound continues.
- Carry the action through the cut: "a hard cut continues her walk".
- At authoring time, a cut written inside one flowing paragraph ("A hard cut to a close-up of the
  same woman...") returned one framing and no cut. Labeled shots worked.

Recipe, run on Fast at 720p, 6 s:
`Two shots, one hard cut between them. Shot 1, wide shot: a woman in a yellow raincoat at a night market stall, rain pattering on the awning; she picks up an orange and turns it in her hand. Cut to Shot 2, close-up: the same woman in the same yellow raincoat at the same stall, the rain continuing; she looks up and says, "Two of these, please." No music.`
It returned a wide shot, then a hard cut at 3.25 s to a close-up of the same woman, her line at 4.5
s, the rain continuing across the cut.

**Sound and speech.** `generateAudio` is one switch for the whole track.

- Tie each sound to something visible and name it: "rain pattering softly on the wooden platform, a
  low distant train rumble".
- Write a spoken line in quotation marks after the action. Name who says what for two speakers. Add
  voice traits (gender, accent, tone).
- Exclusions are reported to work: "no music, voices, or narration" returned effects and ambience,
  and on Fast one authoring-time run with it carried no speech.
- The voice changes with every generation and no member takes a voice reference. For one fixed
  voice, record or generate the line first and use an audio-driven member.

**Audio-driven members.** The track is the soundtrack and sets the length.

- Pass `audio`, an `image` of the performer as first frame, and a short prompt: who performs, the
  action ("a woman sings into a microphone"), the camera and how much the body moves.
- Type the exact words heard in the track. "The person speaks" alone gives loose lip sync.
- Give the track half a second of silence first (`ffmpeg -i line.wav -af adelay=500:all=1 out.wav`).
  A line starting at 0 s played its first 0.3 s over the closed mouth of the still. The mouth can
  still lead the sound by 3 to 5 frames: start the track that much earlier.
- For a song, feed the isolated vocal, not the full mix, then lay the full mix back over the result:
  the track you feed becomes the soundtrack.
- The members take the whole file, within their cap. Cut a longer track first with
  `model_scenario-audio-cut` (the platform's one audio trimmer).

**Fixed-effect members.** Each schema prescribes its own wording; copy it from `model_schema_get`.

- Cinemagraph: include the trigger `CINEMAGRAPH_MOTION` and "tripod locked-off static camera ...
  seamless natural loop", then name only the parts that move. Full adds `negativePrompt` to hold
  areas still.
- Slow Motion: describe the scene with no speed words. `motionSpeed` sets the speed: 1.0 is normal,
  the default 0.2 is five times slower. Raise it when motion smears.
- Reference Sheet: outfits and sets hold better than faces.
  1. Lay characters, props and setting out as panels of one image.
  2. Turn that still into a static clip of at least 121 frames, 5.02 to 21 s.
     `model_scenario-image-seq-to-video` is the platform utility for images to video: repeat the
     sheet's asset id in `images` at 24 fps (not run at authoring time).
  3. Pass the clip as a one-item `referenceVideos` array. The prompt has two headed sections:
     `### Reference Sheet Description`, panel by panel, then `### Target Description`.

## Draft low, finish once

- Draft on the Fast tier at the lowest resolution and shortest length that shows the motion, then
  rerun on the tier and size the delivery needs. `resolution` and `duration` carry the `cost_impact`
  flag; `dry_run` the exact payload before each step up.
- Pro and Fast have no seed, so a rerun at a higher setting is a new take. To keep an approved take,
  upscale that clip (`scenario-ltx-editing`).
- Plan several takes.

## When to look elsewhere

Read the request against the hard limits first:

- Identity from reference images or reference clips: only the Reference Sheet member, at a small
  output size. For a character held from several reference images at delivery size, run `recommend`
  with `img2video` and say so in the prompt.
- A seeded or negative-prompted text-to-video run.
- One clip tops out at 20 s, and at 10 s on the Pro tier.
- Free camera paths, new angles of an existing shot, and per-shot timing fields do not exist here.

Call `recommend` with the capability (`txt2video`, `img2video`, `audio2video`) and the user's own
words. Test close pairs on the same input.

## Check the result

Use what the job returns, then one local look at the file.

- `ffprobe`: duration (6.04 s for 6), size, audio stream.
- Multi-shot, only when the brief asks for several shots:
  `ffmpeg -i clip.mp4 -vf "select='gt(scene,0.1)',metadata=print" -f null -` prints one line per cut
  with its time. No line means the cut did not happen.
- Spoken line, only when a line is quoted: transcribe it with `recommend` (`audio2txt`, billed). The
  text must equal the line.
- Ambience came out rough in two authoring-time runs: for clean ambience, add sound in a separate
  step (`recommend` a sound model). Music absence is not decidable from the file.

## Worked example: a lip-synced singing shot

1. `search` with `target="models"`, `query="ltx"`, `public=true`. Skip hits tagged `Deprecated`. No
   hit: stop and report. Pick the Pro or Fast audio-driven member by track length: the Fast member
   takes the longer track at authoring time.
2. `model_schema_get` with that id: the audio cap, the resolutions and the presets.
3. `upload_asset` the style frame of the singer and the isolated vocal slice (see the `scenario`
   skill) to get asset ids.
4. `model_run` with `dry_run=true` and the exact
   `parameters={"audio": "asset_vocal", "image": "asset_frame", "prompt": "The woman sings into the vintage microphone, lips in sync with the vocal: \"Hold the line, I'm coming home.\" She sways slightly, eyes closing on the last word.", "resolution": "720p", "cameraMotion": "static", "fps": 24}`.
   Unattended, run only inside the task's budget or count; otherwise report the price and stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the job id in
   `job_ids`. On timeout, call it again with the returned `pending_job_ids`, never a second
   `model_run`.
6. `asset_download` the result. Check the mouth against the words, in crops of every frame, before
   rerunning at the delivery resolution, `dry_run` first under the same budget rule.

## What you can control and keep consistent

- **First and last frame** (`image`, `lastFrameImage`): fix the opening and closing picture; on Pro
  and Fast a subject enters only by the first frame.
- **Camera preset** (`cameraMotion`, Pro and Fast lines): one dolly, jib or focus move per clip.
- **Labeled shots** (`prompt` on Pro and Fast): each cut written with its size and the full subject
  restated.
- **Audio track** (`audio` on the Audio to Video members): sets length and timing; one file per
  spoken line holds a voice across shots.
- **Reference sheet, held areas, speed** (`referenceVideos` on Reference Sheet, `negativePrompt` on
  Full Cinemagraph, `motionSpeed` on Slow Motion): carry a designed cast and setting, hold areas
  still, slow playback down to 0.025x.
- **Seed** (`seed` on the cinemagraph, slow motion and reference sheet members only): repeat a take
  with one setting changed.

## Common mistakes

- Sending a prompt alone to an audio-driven member, or a still alone to a generator, and expecting
  lip sync: the track is required on one and absent on the other.
- Asking Fast for more than 10 s at 1440p, 4k, 48 or 50 fps: `dry_run` does not flag it.
- Writing a camera move in the prompt while `cameraMotion` stays on its `static` default.
- Passing `seed`, `negativePrompt` or reference images to Pro or Fast: the fields do not exist.
- Leaving a Cinemagraph on its default `numFrames`: the loop lasts about one second.
- Redescribing the first frame instead of what happens next: the clip stalls on the image.
- Long, fast or physically complex action in one clip: motion blurs and breaks. Shorten or split it.
- Passing a plain image, or a moving clip, to the Reference Sheet member: it takes one still wrapped
  in a static clip, as an array.
- Speed words in a Slow Motion prompt, or a missing trigger in a Cinemagraph prompt.
