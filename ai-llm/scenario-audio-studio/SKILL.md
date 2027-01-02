---
name: scenario-audio-studio
description: "Use when making or revising music and sound effects with Scenario Audio Studio via MCP: instrumental music or a synthesized sound effect from a prompt, music from an image, a score for a video with hits on its cuts, an accompaniment that follows a recording's tempo and key, rebuilding a recording on new instruments, playing your own samples, or editing a previous result through its returned Strudel code. Keywords: Audio Studio, Strudel, live coding, chiptune, game music, re-render, revise."
license: MIT
---

# Scenario Audio Studio

## Overview

Scenario Audio Studio does not sample audio from a model. A language-model engine writes a Strudel
program (music as code), a synthesizer renders it, and the engine listens and revises for a set
number of rounds. The program comes back with the audio. That changes what the tool is for:

- The result is editable. Send the program back in `code` to re-render it or to revise it with a new
  request. A previous result is edited through its code, never through its audio file.
- The sound is synthesized, plus any samples you supply. There are no vocals, no lyrics field, and
  no speech.
- It follows the material given: an image's mood, a recording's tempo and key, a video's cuts.

This skill is built around one first-party tool, so it names its id outright:
`model_scenario-audio-studio`. Treat `model_schema_get` as the contract.

| Job                                    | Trigger                                                      |
| -------------------------------------- | ------------------------------------------------------------ |
| Music from a prompt                    | `prompt`, `audioType: "music"`                               |
| Sound effect from a prompt             | `prompt`, `audioType: "sfx"`                                 |
| Music that fits a picture              | `image`, optional `prompt`                                   |
| A piece played with your own sounds    | `samples` (array), optional `prompt`                         |
| New piece matched to a recording       | `audio`: follows its tempo and key, starts on its first beat |
| Accompaniment mixed over the recording | `audio`, `mixWithInput: true`                                |
| Recording rebuilt on new instruments   | `audio`, `transcribeAudio: true`, `rightsConfirmed: true`    |
| Score for a video                      | `video`: hits land on its cuts                               |
| Score over the video's own sound       | `video`, `mixWithInput: true`                                |
| Re-render a returned program as is     | `code` alone                                                 |
| Revise a returned program              | `code` plus a `prompt` or media                              |

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic audio work: the
`scenario-audio` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Every input is optional and at least one is needed. At authoring time:

- **Result length.** `duration` runs 0.5 to 180 seconds and is a target, not an exact length. A
  coin-pickup sound effect asked at `duration: 3` came back at 1.46 s at authoring time; the same
  brief with "about 3 seconds long including a decaying tail" written in the prompt came back at
  2.41 s. Put the length in the prompt too and read the delivered length off `asset_get`. For an
  exact length, trim with `model_scenario-audio-cut` (the fixed platform cutter) or pad the
  downloaded file locally. Left empty, it matches the video or the reference audio (up to 180
  seconds), else 30 seconds of music or 3 seconds of sound effect.
- **Inputs.** One `image`. One `audio` or one `video`, never both, each up to 600 seconds: a longer
  source is covered for the first 180 seconds at most. Up to 8 `samples`, each up to 600 seconds and
  kept for its first 60, passed as an array even for one file.
- **Samples.** The program plays them as sample1, sample2, in the order given. A single note is
  tuned and becomes melodies and chords, a loop plays at its own tempo, and loops and phrases can be
  chopped. Say in the prompt what each one is.
- **Video.** `returnVideo` is on by default: the run also returns the video with the new soundtrack.
  Turn it off when only the track is needed. `mixWithInput` (off by default) keeps the video's own
  sound, or the reference recording, under the result.
- **Loops.** No loop flag, and at authoring time each render faded out over about its last 0.8 s, so
  the file as returned dips when it repeats. Work out the loop in whole bars (bars x beats per bar x
  60 / BPM), ask for the phrase twice, set `duration` to two passes plus two seconds, and cut the
  second pass. Its start already follows a last bar, so note tails and echoes carry over the
  restart. Ship the cut as wav: mp3 encoding pads the file and can reopen a gap.
- **Output.** `outputFormat` mp3 (default), wav, or flac. No seed. With `wav`, the asset's default
  link was an mp3 and the wav sat behind `originalFileUrl` (read it with `asset_get`) at authoring
  time.
- **`prompt`.** Up to 4,000 characters. `code` up to 20,000.

The settings ladder, all of it priced:

| Setting         | Draft   | Final                 | What it buys                                  |
| --------------- | ------- | --------------------- | --------------------------------------------- |
| `thinkingLevel` | low     | high (default), xhigh | richer arrangements                           |
| `maxIterations` | 1 or 2  | 5 (default), up to 10 | render, listen, revise rounds, final included |
| `duration`      | short   | full length           | longer results cost more                      |
| `model`         | default | default               | four Claude engines, values on the schema     |

`audioType`, `audio`, `video`, and `transcribeAudio` also change the price. `dry_run` every new
combination: at authoring time the default settings quoted between four and five times the draft
settings of the worked example.

## Prompting

Write the prompt as a brief for an arranger: style, mood, instruments, tempo in BPM, key, and
structure ("warm lo-fi hip-hop at 80 BPM with a dusty piano"). Tempo and key have no field of their
own, so a number in the prompt is the only way to set them. For a sound effect, name the event and
its character ("a retro coin pickup"). The renderer is a synthesizer: for a recorded timbre, supply
it in `samples`.

With a recording or a video, the prompt gives the style and the media gives the timing. With `code`,
the prompt is a change request: say what to change and what to keep.

## Rebuilding a recording needs the user's word

`transcribeAudio` splits the reference into stems, transcribes their notes, and plays them on new
instruments in the style of the prompt. It requires `rightsConfirmed: true`, which states that the
music is the user's to use or in the public domain. Set it only when the user has said so. An agent
never infers it. Unattended, without that statement in the task, stop and report.

It is the only way the tool reworks a recording: it does not extend a track or replace a section.

## When to pick this, when to look elsewhere

Pick it when the result must stay editable, when it must lock to a recording's tempo and key or to a
video's cuts, when the user's own samples must be heard, or when a synthesized sound is the goal.

Look elsewhere, by hard limit:

- Vocals, lyrics, or speech: `recommend` with capability `txt2audio` and the need in the prompt.
- A realistic recorded sound effect or an acoustic performance: `recommend` with `txt2audio`.
- Sound effects synced to actions on screen (the schema states cuts only): `recommend` with
  `video2audio`.
- A track longer than the cap, or extending or patching an audio file: `recommend` with `txt2audio`
  or `audio2audio`.

Music and sound effects have two lanes: generative audio models (one pass, nothing to edit
afterward) and this code-based tool (synthesized, revisable). When both fit and the output matters,
run `recommend` with the user's own words: it compares the live members each session. Then run one
same-brief test of each lane, only inside the task's budget or count; otherwise report both prices
and stop.

## Worked example: draft a game loop, then revise it through its code

1. `model_schema_get` with `model_scenario-audio-studio`: fields, caps, and the allowed `model`
   values. If the id is not found, stop and report.
2. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"prompt": "8-bit dungeon theme, 110 BPM, A minor, square-wave lead, simple bass, steady drums. One 8-bar phrase played twice identically and continuing to the end: no intro, no ending, no build-up, constant volume", "audioType": "music", "duration": 37, "thinkingLevel": "low", "maxIterations": 2}`.
   The loop is 8 bars, 17.4545 s at 110 BPM: two passes, plus two seconds that keep the fade
   outside. Unattended, run only inside the budget the task states; otherwise report the price and
   stop.
3. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
4. `asset_display` the draft. Read the Strudel program from the job record (`job_get` with
   `verbose=true`, field `metadata.output.code`; the asset record does not always carry it) and save
   it with the audio.
5. Revise: `dry_run`, then (within the same budget, else report and stop) `model_run` with
   `parameters={"code": "<the returned program>", "prompt": "Keep the melody and tempo. Add a counter-melody in the second half and a short fill at the end of bar 4. Keep both passes identical.", "duration": 37, "thinkingLevel": "high", "maxIterations": 4}`.
   Wait on it with `jobs_wait` as in step 3.
6. For a lossless file of an approved piece, send its `code` alone with `outputFormat: "wav"`, the
   same `duration`, `thinkingLevel: "low"`, and `maxIterations: 1`. Code alone is rendered as is,
   yet the price still follows those settings: at authoring time the defaults quoted almost six
   times as much. `dry_run`, then run within the same budget (else report and stop) and wait as in
   step 3. At authoring time the program came back character for character as sent, with no rewrite.
   Take the wav from `originalFileUrl` (`asset_get`).
7. Cut the second pass by samples, here 17.4545 s x 44100 = 769745:
   `ffmpeg -i in.wav -af "atrim=start_sample=769745:end_sample=1539490,asetpts=PTS-STARTPTS" -c:a pcm_s16le loop.wav`.
   Play it twice in a row and listen to the seam. Unattended, check that the step from the last
   sample to the first is no larger than the steps inside the loop, and say what nobody heard.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the duration and read it against the target: it is a target only.
- The Strudel program is in the job record: confirm it came back and save it. To show a revision
  kept the tempo and melody, compare the two programs: the `setcpm` and lead lines should be
  identical.
- Notes and rises: dominant frequency per 10 ms window of the decoded file (`librosa.stft`, argmax),
  only when the brief names notes or a rise.
- Do not judge the sound from the asset's auto description: at authoring time one coin sound was
  described as wind once and as a high-pitched tone once.

## What you can control and keep consistent

- **Strudel program** (`code`): re-render an approved piece as is or revise one part, keeping its
  melody, tempo and arrangement from version to version; any series of game cues.
- **Reference recording** (`audio`): the new piece follows its tempo and key and starts on its first
  beat.
- **Video** (`video`): hits land on its cuts, and the length follows the video; for scores.
- **Your own samples** (`samples`, array of up to 8): the same recorded sounds recur in every cue,
  named in the prompt by order.
- **Tempo and key** (numbers in the prompt, no field): the same BPM and key across briefs keep a set
  of cues compatible.

## Related skills

- `scenario-ace-step`: when the music needs sung vocals from a lyric sheet, or an existing song must
  be covered or one section repainted.
- `scenario-elevenlabs`: when a recorded-style sound effect, speech, or an extended song is wanted
  instead of synthesized sound.

## Common mistakes

- Sending the previous audio file back to "edit" it: that makes a new piece matched to it. Send the
  `code`.
- Losing the program: without it the piece cannot be revised or re-rendered.
- `audio` and `video` in one run: not allowed.
- A single sample passed as a bare value: it is ignored. Pass an array.
- Asking for a singer, lyrics, or a voiceover.
- Setting `rightsConfirmed` without the user's statement.
- Expecting a long video or recording to be covered past the result cap.
- Drafting, or re-rendering unchanged code, at default settings: lower `thinkingLevel` and
  `maxIterations`.
