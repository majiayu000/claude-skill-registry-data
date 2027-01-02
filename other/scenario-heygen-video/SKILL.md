---
name: scenario-heygen-video
description: "Use when generating or editing video with HeyGen models on Scenario via MCP: a shot with sound from text, a first frame, or references, b-roll, quoted dialogue, a presenter video written from one brief, a photo that speaks a script or an audio file, lip sync or translation of existing footage, short clips from a long talk, or a real face in a presenter's opening still. Keywords: HeyGen Video 1, Video Agent, Avatar 6, Talking Photo, Lipsync, Video Translate, AI Clipping, Image 1, presenter."
license: MIT
---

# Scenario HeyGen Video

## Overview

HeyGen's members on Scenario fall into two groups. Three work from a prompt or a brief:

- Video 1 is the shot generator. It makes a clip with sound from a prompt, a first frame, or
  references, and speaks any line written in double quotes. Next to a presenter it supplies the
  footage around the talking head: b-roll, product cutaways, an attention shot.
- Video Agent writes the script and assembles a presenter video from one text brief.
- Image 1 puts a person's face into a scene still. It returns an image, and is a way to build the
  presenter still that an avatar member then animates.

The others work from a photo, a speech file, or existing footage: Avatar 6, Talking Photo, Lipsync,
Video Translate, AI Clipping, and Filler Word Removal. See "Members that take a photo or footage".

Discover them with `search` (`target="models"`, `query="heygen"`, `public=true`) and treat
`model_schema_get` as the contract. Video 1 is the wrong instrument for a long scripted read, a
finished speech file, or lip sync on existing footage.

Connection and the core loop: see the `scenario` skill; model-agnostic video work: the
`scenario-video` skill; a voice track to use as a reference: the `scenario-audio` skill. If a
sibling skill named here is missing from your available skills, load it with `skill_get` (Scenario
MCP) or ask the user to install it (https://github.com/scenario-labs/skills#install); unattended,
proceed from tool schemas and flag the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Video 1's mode follows from the inputs (names from the live schema):

| Mode         | Inputs                                                 | Behavior                                       |
| ------------ | ------------------------------------------------------ | ---------------------------------------------- |
| Text         | `prompt`                                               | `aspectRatio` honored                          |
| First frame  | `firstFrameImage` + `prompt`                           | takes the image's shape, `aspectRatio` ignored |
| First + last | `firstFrameImage` + `lastFrameImage`                   | a last frame alone is not valid                |
| References   | `referenceImages`, `referenceVideos`, `referenceAudio` | a new shot that keeps what the references show |

Rules that hold across modes, at authoring time:

- A first frame excludes every reference. Choose one: open on this exact image, or keep these
  subjects in a new composition.
- `referenceAudio` needs at least one reference image or video, so it never goes with a first frame.
- Reference parameters are arrays, even for one asset. A bare value is ignored.
- The prompt addresses references by upload order: `<Picture 1>`, `<Video 1>`, `<Audio 1>`.
- Caps: 9 reference images, 3 videos, 3 audio. The model reads 15 seconds of reference footage in
  all, from the start of each video. Reference videos cost more per second.
- `duration` is a string: `"5"` (default) to `"30"`, or `"auto"`. Over 15 seconds needs
  `promptEnhancement` on `turbo` or `quality`; `ultraquality` and `disabled` stop at 15.
- `resolution` runs from 480p to 2k, default 768p. 1080p and 2k render in 16:9 or 9:16 only, and
  cost more.
- `aspectRatio` empty means 16:9 or follows the references; `adaptive` follows the first reference
  and needs one.
- `seed` repeats a result with the same inputs. Every clip comes with sound: there is no mute
  switch.

`dry_run` priced a 20 second run with enhancement disabled and a square 1080p run without refusing
either, so it does not check these combinations. Check them against the schema text yourself.

Set `duration` on every run. `"auto"` sets the length from the quoted dialogue and is charged at the
longest length it can reach: a dry run of a 5 second prompt on `"auto"` was priced as the full cap
at authoring time.

## Prompting

Describe the scene, its action, and its sound in one prompt. Give each reference a role in words:
"`<Picture 1>` is the bottle and its label. `<Picture 2>` is the kitchen. `<Video 1>` gives the
camera move only." A reference the prompt does not claim is easily ignored. Lines to be spoken go in
double quotes, with who says them. The voice is the model's own unless a `referenceAudio` supplies
one ("she speaks in the voice of `<Audio 1>`"). There is no voice list and no script field, and the
model performs no speech file as is.

`promptEnhancement` decides how much the prompt is rewritten before generation. Use `disabled` when
the wording must be followed word for word, for example exact dialogue or a prompt already written
shot by shot. Keep the default, `quality`, for a short idea.

Practitioners report these patterns on the provider's own app (untested on Scenario at authoring
time: check the first output):

- A b-roll prompt written as a director's shot in short fragments: subject, camera, light, mood
  ("Coins dropping into a jar. Macro, slow motion, soft window light.").
- Cutaways from one phone photo of the product, as first frame or as a reference image.
- An attention shot with the presenter: where, what happens, the camera move, the mood, a few
  seconds, no speech.
- A frame of the previous clip as a reference image for the next, to hold a location.

Passing an existing clip as `referenceVideos` with an instruction to change or continue it is
allowed by the inputs, but the schema states no edit or extend mode and only 15 seconds are read.
Treat it as an experiment on a cheap setting, not as a supported job.

## Video Agent: a presenter video from one brief

Video Agent takes one `prompt` and returns a finished presenter video: it writes the script and
assembles the scenes. Give it a full brief: subject, audience, tone, number of key points, scenes to
show, call to action. Set `duration` (approximate, 5 to 120 seconds, default 30) and `orientation`
(`portrait` by default, or `landscape`) as fields, not in the prompt, and pick `avatar` from the
list in the schema. The names describe outfit, setting, and camera angle ("Front", "Side"), so
choose the angle the brief needs. The presenter is a stock look: no own face, no own voice, no photo
or audio input, no control of the exact wording. For an exact script or the user's own face, use
Avatar 6 or Talking Photo. `duration` moves the price, so `dry_run` the chosen length.

## Image 1: the still a presenter video starts from

Image 1 takes `identityImages` (one to five photos of the same person, always an array) and an
`image`, a scene showing exactly one person. The scene's pose, clothing, light, and setting stay;
the person's face, hair, and expression come from the photos. It takes no prompt and no mask.
`aspectRatio` empty keeps the scene's shape. Ask for a few `numOutputs` (1 to 5, moves the price)
and keep the one that holds identity: the `seed` of the first image is the base and each next image
uses the next seed. A still that is itself the deliverable belongs to an image skill: run
`recommend` with capability `img2img` or `txt2img`. Use the person's photos with their permission,
and check the result at full size before it becomes an avatar's first frame.

## Members that take a photo or footage

| Job                                | Member                           | Inputs                                 |
| ---------------------------------- | -------------------------------- | -------------------------------------- |
| A photo speaks, scene kept         | Avatar 6, Avatar 6 Turbo         | `image` + `prompt` (script) or `audio` |
| A photo speaks, background removed | Talking Photo                    | `image` + `prompt` (script) or `audio` |
| New speech on a clip               | Lipsync Precision, Lipsync Speed | `video` + `audio`                      |
| Translate a clip                   | Video Translate Precision, Speed | `video` + `outputLanguage`             |
| Short clips from a long talk       | AI Clipping                      | `video`, optional `prompt`             |
| Cut ums, uhs and long pauses       | Filler Word Removal              | `video`                                |

- **Avatar 6 and Talking Photo.** Here `prompt` is the script read aloud, up to 5,000 characters, by
  one of 24 `voice` names. An uploaded `audio` (up to 300 s) wins over it and sets the length.
  Direction goes in `motionPrompt`.
- **Avatar 6** renders at 1080p or 2k. An optional `video` of the character drives the gestures. A
  driving video of a realistic person needs HeyGen Enterprise access.
- **Lipsync** takes video and audio up to 600 s each. `syncMode` is `loop` (default), `silence` or
  `cut_off`. Set it on purpose: the default follows the audio length, and the price follows the
  output length. `disableMusicTrack` removes the background music.
- **Video Translate** handles one `outputLanguage` per run, by name (`Spanish (Mexico)`), default
  `Spanish`. `translateAudioOnly` leaves the faces alone.
- **AI Clipping** takes up to 2 hours of speech, 100 MB at most. It returns captioned portrait clips
  unless `captions` or `aspectRatio` says otherwise.

## When to pick this, when to look elsewhere

Two lanes reach "a person says a line in a video":

- A generated shot (Video 1): the line is written in the prompt and performed by the model, 30
  seconds at most, with camera, action, and place free.
- The purpose-built presenter members (Avatar 6, Talking Photo): a script or a speech file is
  performed as given, for up to 300 s of audio, from one photo.

Hard limits to weigh against the request, for Video 1: 30 seconds, two aspect ratios at the top
resolutions, one first and one last frame with no keyframes in between, no negative prompt, no
per-shot fields. For other video generators, call `recommend` with the job in `prompt` and
capability `txt2video`, `img2video`, or `video2video`, and `features` naming a required input (for
example `["referenceImages"]`). When two candidates are close and the output matters, run both on
the same inputs at the lowest resolution. Unattended, only inside the task's budget or count;
otherwise report both prices.

## Worked example: a product cutaway from two photos

1. `upload_asset` the product photo and the location photo (see the `scenario` skill) to get
   `asset_product` and `asset_place`.
2. `recommend` with `capability="img2video"`, `features=["referenceImages"]`, and the job as
   `prompt`. Suppose the HeyGen video member comes back, e.g. `model_heygen-video-1` (a live hit at
   authoring time: re-discover each session). On `no_match`, stop and report.
3. `model_schema_get` with that id: confirm the reference arrays, `duration` values, and the
   `resolution` and `promptEnhancement` rules.
4. `model_run` with `dry_run=true` and the exact
   `parameters={"prompt": "<Picture 1> is the bottle, label facing camera. <Picture 2> is the kitchen counter it stands on. Slow push in on the bottle as a hand sets a glass beside it. Morning window light. Sound: glass on stone, quiet room.", "referenceImages": ["asset_product", "asset_place"], "duration": "5", "resolution": "480p", "aspectRatio": "16:9", "promptEnhancement": "disabled", "seed": 7}`.
   Unattended, run only inside a budget or count the task states; otherwise report the price and
   stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
6. `asset_download` the result and check the product against the photo: shape, parts, color, label.
   Once the shot is right, rerun at the delivery `resolution` after a new `dry_run`, inside the same
   budget, and check it again: the `seed` repeats a result only with identical inputs.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` duration, size and streams: one 5 s request returned 832x480, 5.17 s, with a 5.26 s
  audio track at authoring time. Seconds asked are a request; read them on the file.
- One contact sheet (`ffmpeg` tile, 1600 px wide): subject, scene, mouth moving, and for a cutaway a
  framing that is not a copy of either photo.
- A spoken line, only when a line is quoted: extract the audio
  (`ffmpeg -i clip.mp4 -vn -ac 1 -ar 16000 a.wav`) and `upload_asset` it: `asset_get` returned a
  `transcription` of clear speech at no charge at authoring time. With none (sound under the voice),
  use a `recommend` (`audio2txt`) member as a billed call. Lip sync and voice quality need a person.

## What you can control and keep consistent

- **First and last frame** (`firstFrameImage`, `lastFrameImage`, Video 1): fix the opening and guide
  the closing picture of a shot; excludes references.
- **References by role** (`referenceImages`, `referenceVideos`, `referenceAudio`, called
  `<Picture 1>` and so on, Video 1): keep a product, a place, a camera move or a voice from shot to
  shot.
- **Exact wording** (lines in double quotes, `promptEnhancement: "disabled"`, Video 1): the prompt
  is followed word for word, for 15 seconds at most.
- **Identity photos** (`identityImages`, 1 to 5, plus a scene `image`, Image 1): the same face in
  every presenter still, the scene's pose and light kept.
- **Script or speech** (`prompt` with `voice`, or `audio`, Avatar 6 and Talking Photo): one photo
  and one voice across a series.
- **Stock presenter** (`avatar`, `orientation`, Video Agent): one named presenter, outfit and angle
  across a series.

## Common mistakes

- Sending `firstFrameImage` with reference arrays: they exclude each other.
- Sending `lastFrameImage` alone, or `referenceAudio` with no reference image or video.
- Passing one reference as a bare value: the arrays ignore it.
- Leaving `duration` on `"auto"` for a silent shot: it is charged at the longest length.
- Asking for more than 15 seconds with `promptEnhancement` on `ultraquality` or `disabled`.
- Asking for 1080p or 2k in 1:1, 4:3, 3:4, or 21:9.
- Setting `aspectRatio` with a first frame: the clip takes the image's shape. Crop the image first.
- Sending `duration` as a number: the field takes a string.
- Expecting a voice picker or a performed speech file: use `referenceAudio` for the voice, or Avatar
  6 for an exact read.
- Trusting a passing `dry_run` as proof the combination is valid.
- Writing the exact words into a Video Agent brief and expecting them read as written: it writes its
  own lines for a stock presenter.
- Putting length or orientation in the Video Agent prompt instead of `duration` and `orientation`.
- Passing one identity photo to Image 1 as a bare value: `identityImages` is an array.
- Giving Image 1 a scene with several people, or expecting a prompt to change the scene: the scene
  comes from the image.
