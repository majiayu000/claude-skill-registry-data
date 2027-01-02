---
name: scenario-veed
description: "Use when lip-syncing, dubbing, reframing or animating a talking portrait with VEED models on Scenario via MCP: making a still image speak a supplied speech file, re-syncing the mouth in a talking video to a new voice track, translating a video with synced lips, regional accents, keeping brand names intact in a dub, or turning a landscape talk into captioned 9:16. Keywords: VEED Fabric 2.0 and 1.0, Lipsync v2, Dubbing Pro, Reframe, lip sync, talking avatar, video translation, video to video."
license: MIT
---

# Scenario VEED

## Overview

VEED's family on Scenario does four jobs on speech and faces:

- Fabric 2.0 and Fabric Lipsync 1.0 make a still image speak a supplied audio file.
- Lipsync v2 reshapes the mouth in an existing talking video to match a new audio track.
- Dubbing and Dubbing Pro translate the speech of a video, re-voice it and re-sync the lips in one
  run.
- Reframe turns a landscape video with speech into 9:16, following the active speaker.

No member takes a text prompt, a script, a voice choice or a camera instruction. Every input is a
file, plus a few settings. Speech is never written or voiced here: a typed line is voiced first by
another member, then passed in as audio.

Discover members with `search` and treat `model_schema_get` as the contract. Connection and the core
loop: see the `scenario` skill; model-agnostic video work: the `scenario-video` skill; making the
speech file: the `scenario-audio` skill; length modes or a re-acted performance on footage: the
`scenario-sync-labs` skill. If a sibling skill named here is missing from your available skills,
load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs and the input that triggers each (names and caps from the live schema, at authoring time):

| Job                                      | Member                  | Required inputs            |
| ---------------------------------------- | ----------------------- | -------------------------- |
| Still image speaks a speech file         | Veed Fabric 2.0         | `image` + `audio`          |
| Same, with a 480p draft setting          | Veed Fabric Lipsync 1.0 | `image` + `audioUrl`       |
| Existing talking video, new speech track | Veed Lipsync v2         | `video` + `audio`          |
| Translate, re-voice and lip-sync a video | VEED Dubbing            | `video` + `targetLanguage` |
| Same, with regional accents              | VEED Dubbing Pro        | `video` + `targetLanguage` |
| Landscape talk to 9:16                   | VEED Reframe            | `video`                    |

Settings and limits per member:

| Member                  | Optional settings                                    | Stated limits                                  | Price follows            |
| ----------------------- | ---------------------------------------------------- | ---------------------------------------------- | ------------------------ |
| Veed Fabric 2.0         | none, 720p output                                    | audio up to 300 s and 100 MB, image 20 MB      | audio length             |
| Veed Fabric Lipsync 1.0 | `resolution`: 480p, 720p (default)                   | none stated                                    | audio length, resolution |
| Veed Lipsync v2         | none                                                 | none stated                                    | the video                |
| VEED Dubbing            | `sourceLanguage`, `keyterms`                         | video 8 s to 600 s, 512 MB                     | the video                |
| VEED Dubbing Pro        | `sourceLanguage`, `keyterms`, `voiceCloningStrength` | video 8 s to 600 s, 512 MB                     | the video                |
| VEED Reframe            | `captions`, `accentColor`                            | video up to 600 s, 512 MB, with an audio track | the video                |

The audio field is `audioUrl` on Fabric 1.0 and `audio` on Fabric 2.0 and Lipsync v2. All take an
uploaded asset. No member has a seed, an output count, an aspect ratio or a duration field: the clip
length comes from the files.

## Lip sync: a still or a clip

- **Still image.** Pass the person or character as `image` and the finished speech as the audio. The
  video matches the audio length, and the price scales with it. Fabric 2.0 is described with facial
  expression and body movement, at 720p with no setting. Fabric 1.0 costs nearly twice as much at
  720p as at 480p.
- **Which Fabric.** On one same-input `dry_run` at authoring time, Fabric 2.0 was quoted below
  Fabric 1.0 at 720p and above it at 480p. Use 1.0 at 480p for a cheap test of the pair.
- **Existing clip.** Pass a video of a person talking as `video` and the new voice or speech track
  as `audio`. The mouth is reshaped to match the audio. There is nothing to tune, so the result is
  decided by the two files.
- **The schema says speech.** Every audio field is described as speech or voice. A song as driving
  audio is not stated: treat it as a test, not a route.
- **Length mismatch is undocumented.** The clip member has no setting for a video and an audio of
  different lengths. Cut both to the same length first, with `model_scenario-video-cut` and
  `model_scenario-audio-cut` (fixed ids: Scenario's single deterministic timeline tools).
- **Check the delivered file.** Read frame rate and size from `asset_get` after the run. At
  authoring time, the clip member returned 25 fps and a visibly open mouth on a closed consonant.
  When the edit timeline needs another rate, conform it afterwards.

A typed line takes two steps. `recommend` with `capability="txt2audio"` and the user's words finds a
speech member; its audio asset is then the audio input here.

## Dubbing: one video in, one language out

The dubbing members read the speech already in the video's audio track. They translate it, voice it
per speaker and sync the speakers' lips to the dubbed voices. There is no audio, script or voice
input, and no switch for a voice-only dub without lip sync.

- **One target per run.** `targetLanguage` is required and holds one code. Its schema default is
  `es`: set it explicitly every time. Five markets are five runs.
- **Pick the member by the code you need.** The two lists differ in both directions, so Pro is not a
  superset. At authoring time the standard member alone carried `ast`, `bn`, `ga`, `lb`, `ln`, `mi`,
  `mt`, `ny`, `oc`, `or`, `ps`, `so`, `sr` and `tl`. Pro alone carried regional variants (`en-GB`,
  `es-MX`, `fr-CA`, `pt-BR`, `zh-TW` and others) and more languages, such as `am`, `eu`, `sq` and
  `zu`. Read `allowed_values` on both schemas before routing.
- **`sourceLanguage`** auto-detects by default. Set it when detection picks the wrong language, for
  example on a short clip or one with mixed speech. It takes no regional code, even on Pro.
- **`keyterms`** keeps names as written: brands, products, people. Pass an array even for one term.
  Each term holds at most 50 characters and 5 words, up to 1,000 terms.
- **`voiceCloningStrength`** (Pro only, 0 to 10, default 7). Higher keeps more of each speaker's
  voice and accent. Lower sounds more natural in the target language.
- **Source rules.** Both schemas ask for 8 seconds to 10 minutes with speech in the audio track. At
  authoring time, Pro also needed a face that is visible, frontal and lit. The schema does not state
  that, `dry_run` does not check it, and a failed job still showed its full charge.
  - A 6.7 s clip failed with the `hint` "minimum required is 8 seconds".
  - An 8.1 s speech over a black picture failed with the `hint` "Ensure the source video clearly
    shows a face".
  - An 8.13 s clip of a speaker facing camera passed with `es-MX`, `sourceLanguage: "en"` and one
    `keyterms` entry. The 8.16 s result kept the speaker's timbre (`voiceCloningStrength` 7), the
    key term unchanged, lips synced to the dubbed words.
  - To dub a voice-only file, put it on a face clip first.
- **Longer films.** Split past 600 seconds with `model_scenario-video-split` and dub each part.

Whether background music and effects survive the dub is not stated by the schema. Listen to the
first result before a batch.

## Reframe: landscape to 9:16

Reframe finds the active speaker by the voice, so a video without an audio track does not qualify.
`captions` burns in word-timed text: `none` (default), `clean`, `boxed`, `highlight` or `pill`.
`accentColor` (`#rrggbb`) colors the spoken word in `highlight` and `pill` only. The output shape is
always 9:16.

## When to pick this family, when to look elsewhere

Two lanes cover talking faces. This family is the purpose-built lane: fixed contracts, supplied
speech, no direction. The other lane is the general-purpose video generators that take a prompt and
voice or audio references, and direct gesture, camera and scene.

Hard limits that send the job elsewhere:

- Gesture, camera, framing or scene must be directed in words.
- The speech must be generated from text inside the same call.
- The clip is longer than 600 seconds and cannot be split.
- Several target languages are wanted from a single call.
- A subtitle file or a transcript is the deliverable: Reframe only burns captions in.

For each of these, call `recommend` with the capability (`audio2video`, `img2video` or
`video2video`) and the user's own words, then `dry_run` the candidates on the real files. Ask with
the capability of the input you really hold (an edit that starts from one frame can be asked as
`img2video`), and read the whole list: purpose-built members can sit below the first three. When
this family and a general-purpose member are close and the output matters, run both on the same
input and compare. Unattended, only inside the task's budget or count; otherwise report both prices.

## Worked example: a portrait speaks a typed line

1. `recommend` with `capability="txt2audio"` and the line's intent ("a calm product voiceover in
   English") to pick a speech member; on `no_match`, stop and report. Run it through its own schema
   (`model_schema_get`, `dry_run`, then the run inside the task's budget or count, else report the
   price and stop; `jobs_wait` until no `pending_job_ids` remain) and keep the audio asset id.
2. `search` with `target="models"`, `query="veed fabric"`, `public=true`. Take the newest member,
   e.g. `model_veed-fabric-2-0` (a live hit at authoring time: re-discover each session). No hit:
   stop and report.
3. `model_schema_get` with that id. Confirm the name of the audio field and its length cap. Read the
   speech length with `asset_get`: over the cap, shorten the line or split it.
4. `upload_asset` the portrait (see the `scenario` skill) for its asset id.
5. `model_run` with `dry_run=true` and
   `parameters={"image": "asset_portrait", "audio": "asset_speech"}`. Read the price: it follows the
   audio length. Unattended, run only inside a budget or count the task states; otherwise report the
   price and stop.
6. Run the same payload with `wait=false`, then `jobs_wait` on the job id. On timeout, call
   `jobs_wait` again with `pending_job_ids`, never a second `model_run`.
7. `asset_download` the clip. Crop the mouth in every frame: the lips close on b, m and p, and the
   teeth stay whole. Read the frame rate with `ffprobe` (25 fps on Fabric 2.0 at authoring time).

For several lines, run the shortest one first and watch it before the rest.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- On a failed job, read `hint` (minimum length, no face), not the error text.
- `ffprobe`: duration within one second of the source, audio stream present.
- Dub: extract the audio, transcribe it with the target language set (with a local tool if one is
  installed, else a `recommend` `audio2txt` member as a billed call), and compare with the expected
  translation; every `keyterms` entry must appear as written. Only when the brief depends on the
  translation.

## What you can control and keep consistent

- **The speech file** (`audio` on Fabric 2.0 and Lipsync v2, `audioUrl` on Fabric 1.0): sets what is
  said, and on Fabric how long the clip runs. One voice across the files keeps a series consistent.
- **The face** (Fabric `image`, Lipsync `video`): one portrait or one approved clip sets who speaks.
- **Target language and accent** (`targetLanguage`, regional codes on Dubbing Pro only): one dub per
  run, one code per market.
- **Names kept as written** (`keyterms`, dubbing members): brands, products and people unchanged in
  every language.
- **Speaker likeness** (`voiceCloningStrength`, Dubbing Pro): more of each speaker's own voice, or a
  more natural target-language sound.
- **Caption look** (`captions`, `accentColor`, Reframe): one style and color across a series of
  vertical clips.

## Common mistakes

- Looking for a prompt, script or voice field: none exists. Voice the text first, then pass the
  audio.
- Writing `audio` on Fabric 1.0 or `audioUrl` on any other member: the names differ.
- Leaving `targetLanguage` unset and receiving a Spanish dub from the default.
- Assuming Pro covers every standard language: check `allowed_values` on both members.
- Passing `keyterms` as a bare string: it is ignored. Pass an array.
- Sending a regional code such as `es-MX` to the standard member, or as `sourceLanguage`: only Pro
  lists it, and only as `targetLanguage`.
- Sending a video past 600 seconds or 512 MB to a dubbing member: split it first.
- Sending a dubbing member a clip under 8 seconds, or Dubbing Pro one without a visible face: the
  job fails with the reason in `hint`, not in the error text, and can still show a charge.
- Batching before one short result has been watched.
- Assuming a fixed frame rate on the returned clip: read it from `asset_get`.
