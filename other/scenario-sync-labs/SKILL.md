---
name: scenario-sync-labs
description: "Use when lip-syncing with Sync Labs models on Scenario via MCP: new speech or a song on an existing video, re-voicing or fixing a spoken line, the lip sync step after dubbing, a talking clip from one still and an audio file, changing the emotion, facial expression, or head motion of a filmed or generated performance, or handling audio and video of different lengths. Keywords: Sync-3 Lipsync, Sync-3 Avatar, React-1, sync.so, lipsync, video to video, syncMode, lipsyncMode."
license: MIT
---

# Scenario Sync Labs Lip Sync

## Overview

Sync Labs members take a finished audio file and make a face perform it. Nothing else goes in: no
prompt, no script, no voice, no translation. Three jobs, one member each: new speech or a song on
existing footage with the rest of the frame kept, a talking clip from one still, and a re-acted
performance on footage (a chosen emotion, with or without new head movement).

Use the family as the last step of a pipeline: after a dub, after a line was rewritten, after a
generated shot spoke the wrong words. It changes nothing outside the face, or the head in React's
`head` mode.

Connection and the core loop: see the `scenario` skill; model-agnostic video work, the dubbing chain
and cropping onto a face: `scenario-video`; making the audio: `scenario-audio`; translation,
re-voice and lip sync in one run: `scenario-veed`. If a sibling skill named here is missing from
your available skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Pick the member by the input in hand (field names from the live schema):

| Job                           | Member  | Inputs                                                                   |
| ----------------------------- | ------- | ------------------------------------------------------------------------ |
| New speech or song on footage | Lipsync | `video` + `audio`, optional `syncMode`                                   |
| Talking clip from a still     | Avatar  | `image` + `audio`, no setting                                            |
| Re-act the face or the head   | React   | `video` + `audio` + `modelMode`, `emotion`, `lipsyncMode`, `temperature` |

Find them with `search` (`target="models"`, `query="sync lipsync"`, `public=true`: skip hits tagged
`Deprecated`) and read every cap off `model_schema_get`. At authoring time:

- Lipsync and Avatar state no length limit. React's audio field says 15 seconds at most, in its
  description only, so no typed constraint rejects a longer file for you: read the duration off
  `asset_get`.
- React's audio field says speech. Lipsync's says speech or song.
- The `video` field moves the cost on Lipsync and React. On Avatar the `audio` does, and the clip
  lasts as long as the audio.
- No member has a seed, a resolution, an output count, or a speaker selector. One output per run.

| Replaced member      | Use instead    |
| -------------------- | -------------- |
| Sync Lipsync 2       | Sync-3 Lipsync |
| Sync Lipsync 2 (Pro) | Sync-3 Lipsync |

## When the lengths differ

The two footage members share five length modes under two field names and two defaults: `syncMode`
on Lipsync (default `cut_off`), `lipsyncMode` on React (default `bounce`).

| Value     | Effect                                 | Use when                                   |
| --------- | -------------------------------------- | ------------------------------------------ |
| `cut_off` | Cuts to the shorter input              | Clip and line already match; a correction  |
| `loop`    | Loops the video                        | A short idle clip under a longer line      |
| `bounce`  | Bounces the video (forward, then back) | Same, when a loop point would jump         |
| `silence` | Adds silence                           | The line is shorter and the shot must stay |
| `remap`   | Remaps timing                          | Lengths are close and nothing may be cut   |

The schema gives one line for all five and does not say which stream bends under `remap` or where
`silence` lands: read the output duration off `asset_get` after the first run. At authoring time,
`cut_off` served as a correction pass on a generated clip whose length matched the line, and `remap`
kept a human face and closed the lips cleanly. Choose the mode on purpose: React's default `bounce`
under a line longer than the clip can play the footage in reverse partway through.

## The three scopes of React

`modelMode` sets how much of the performance is redrawn:

- `lips`: lip sync only, minimal facial change.
- `face` (default): lip sync plus facial expression, head movement kept.
- `head`: lip sync, expression, and new talking head movement.

`emotion` takes one of six values (`happy`, `angry`, `sad`, `neutral`, `disgusted`, `surprised`,
default `neutral`). It is a closed list, never a text instruction, and the schema does not say
whether it applies in `lips` mode: use `face` or `head` when the emotion matters. `temperature` (0
to 1, default 0.5) makes mouth movement more expressive as it rises.

**Do not promise a visible expression change.** At authoring time, runs on a neutral-faced 4 s clip
with `emotion: happy` and `cut_off` kept the head and moved the lips, but showed no smile or raised
cheeks on sampled frames. That held for `face` at `temperature` 0.5 and `head` at 0.9 on a
full-length framing, and for `face` at 0.7 on a head-and-shoulders crop. What the settings reliably
give is lip sync with the head held. For a clear change of expression, run `recommend` with
`video2video` and say so, or generate the clip again with the expression in the prompt of a general
video member.

Use `face` to repair acting on a shot whose framing is approved, and `head` when the delivery itself
changed.

Practitioners report on the provider's own app (untested on Scenario at authoring time):

- `lips` wants a medium close-up or tighter, the whole mouth and jawline visible, calm delivery.
- `face` wants eyebrows, eyes, cheeks, and mouth in clear view and no fast turns.
- `head` wants a medium shot or medium close-up, with room for the new head motion.
- The same source raises `temperature` toward 0.9.

For a line longer than the audio limit, first make the footage as long as the line (repeat the clip
with `model_scenario-video-concat`). Then split the audio and the footage at the same points with
`model_scenario-audio-split` and `model_scenario-video-split`. Run each pair, then join the results
with `model_scenario-video-concat`. These ids are fixed: each is Scenario's single deterministic
tool for the operation.

## Prepare the face and the audio

The members redraw pixels around the mouth they detect. A run on a face they cannot read completes,
bills, and returns a still mouth.

- Check the source before pricing: `asset_get` the clip and `asset_display` its `firstFrame`. The
  lips should read at display size, lit evenly, unobstructed, without heavy motion blur. Crop onto
  the speaker first when they do not (see `scenario-video`).
- A profile shot is the weak case: at authoring time, a previous-generation run kept the sync on the
  frontal windows of a shot and dropped it on the profile angle.
- Several faces: no current member picks a speaker. Crop to one speaker first with
  `model_scenario-compose-video` (the one deterministic compositor, so the id is fixed): one video
  layer, `canvasMode: "custom"`, `canvasWidth` and `canvasHeight` at the crop size, `x` and `y` as
  the negative offset of its top-left corner (`"-700"`), `fps` at the source's rate. Lay the synced
  crop back over the source at the positive offset.
- A stylized mouth can fail where a human one holds. At authoring time, the Lipsync member barely
  opened a cartoon mouth on a track that synced cleanly on a human face, and React opened it on the
  right words. The Avatar member held a bird's beak shut at pauses and open at most speech peaks.
  Run a short segment first on non-human characters.
- A source clip generated for sync wants a visible face, stable light, and small natural movement.
  Silent footage works: the mouth movement comes from the audio.
- Clean the audio first: no background noise, clear pronunciation, and no silence at the head of the
  file, which makes the mouth start late. Script wording changes nothing; the members follow sound.
- A non-speech sound in the track (a whistle) was not acted by the Avatar member at authoring time.

## When to pick this family, when to look elsewhere

Hard limits: an audio file only, one face, nothing outside the face or head changes, no gesture or
camera direction on the still-driven member, no resolution choice.

Two lanes answer "make this character say this". Purpose-built sync (this family) keeps an approved
shot the same shot, with a fixed scope that suits volume and pipeline steps. A general-purpose video
generator that takes an audio reference or a quoted line renders a new performance of a new shot,
with body, camera, and scene directed by prompt.

Order them live: footage plus a track is `recommend` with `capability="video2video"`, a still plus a
track is `capability="img2video"`, each with the request in the user's own words. When the lanes are
close and the output matters, run both on the same input and compare with sound on. Unattended, only
inside the task's budget or count; otherwise report both prices. Ask with the capability of the
input you really hold (an edit that starts from one frame can be asked as `img2video`), and read the
whole list: purpose-built members can sit below the first three. For the audio itself, run
`recommend` with `capability="txt2audio"`.

## Worked example: a new line on a generated talking shot

A 9 second generated shot is approved, and the line was rewritten.

1. `search` with `target="models"`, `query="sync lipsync"`, `public=true`. Take the newest
   non-deprecated footage member, e.g. `model_sync-lipsync-v3` (a live hit at authoring time:
   re-discover each session). No hit: stop and report.
2. `model_schema_get` with that id: fields, the length modes, the default.
3. Make the new line as an audio asset (see `scenario-audio`), head silence trimmed. Cut the shot to
   the line plus half a second before uploading or pricing it: the cost follows the video length.
   Use `model_scenario-video-cut` (the platform's one cutting tool) or `ffmpeg`.
4. `asset_get` both assets. Compare durations and `asset_display` the clip's `firstFrame` to confirm
   the mouth reads. Here the line runs 8.4 seconds against 9.
5. `model_run` with `dry_run=true` and the exact
   `parameters={"video": "asset_shot", "audio": "asset_line", "syncMode": "cut_off"}`. Unattended,
   run only inside a budget or count the task states; otherwise report the price and stop.
6. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`. Runs can take
   several minutes.
7. `asset_display` the output and watch it with sound. No schema says what happens to the clip's
   original track (one `cut_off` run replaced it whole): confirm the new line is the one you hear.
8. If the new line now contradicts the face, try the React member on the original shot
   (`model_schema_get` first; a visible change of expression is not assured, see above) with
   `{"modelMode": "face", "emotion": "sad", "lipsyncMode": "cut_off"}` and the same audio, after
   checking the audio fits its limit and a new `dry_run` inside the same budget.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe`: with `cut_off`, duration equals the shorter of video and audio; size and frame rate as
  the source.
- Same frames, source against output (one stacked contact sheet): head position and framing
  identical, mouth moving; expression is read by eye.
- Words: transcribe the output audio and compare with the audio file, only when the brief depends on
  the words, by `upload_asset` of the extracted track: `asset_get` returned a `transcription` of
  clear speech at no charge at authoring time. With none, use a `recommend` (`audio2txt`) member as
  a billed call.
- Lip timing: crop the mouth in every frame and check that the lips close on b, m and p. Look at the
  opening first: with a line starting at 0 s, two authoring-time clips under 2 s played its first
  0.3 s over a shut mouth, and a 7 s clip did not. Later lines ran up to 0.1 s ahead of the voice.
  Without a listener, report it as checked by eye only.

## What you can control and keep consistent

- **The audio file** (`audio`, every member): sets what is said and, on Avatar, how long the clip
  runs; the face follows sound, not a script.
- **Length handling** (Lipsync `syncMode`, React `lipsyncMode`): cut, loop, bounce, silence or remap
  when clip and line differ.
- **Edit scope** (React `modelMode`): lips only, face, or new head movement; `lips` and `face` keep
  the head movement of an approved shot.
- **Emotion and expressiveness** (React `emotion`, six values, and `temperature`): the tone of a
  take; no visible expression change was seen at authoring time.
- **Who speaks** (Avatar `image`): one still sets the face of every talking clip of a series.

## Common mistakes

- Looking for a prompt or a script field: there is none. Make the audio first.
- Sending a dubbed video as the track: `audio` wants an audio asset. Extract it first with
  `model_scenario-audio-extract`.
- Leaving the length mode on its default: the two footage members default differently.
- Passing React a long take: no typed constraint catches its audio limit before the run.
- Using the Avatar member to rescue a failed sync on footage: it animates a still, so the result is
  a different shot.
- Judging by the completed status: a still mouth under the new track is the family's failure mode.
- Rerunning unchanged inputs for a better take: no seed exists. Change the crop, the audio, the
  scope, or the mode.
