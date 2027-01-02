---
name: scenario-qwen-tts
description: "Use when generating speech with Qwen Audio TTS models on Scenario via MCP: narration or character lines read by a preset voice, delivery directed by bracket tags or a plain-words instruction, laughs and sighs inside a line, native narration in many languages or Chinese dialects, speed, pitch and volume control, SSML pauses and pronunciation. Keywords: Qwen Audio 3.1 TTS Plus, Flash, Qwen Audio 3.0 TTS, text-to-speech, voiceover, emotion tags, Cantonese."
license: MIT
---

# Scenario Qwen TTS

## Overview

Qwen Audio TTS turns a script into speech read by a preset voice. Every member takes text only, so
the family does not clone a voice, re-voice a take, or dub a video. Beyond plain reading it takes
direction: the current members perform bracket tags written in the script and follow a separate
`instruction` in plain words. Treat `model_schema_get` as the contract; voice and language lists
differ per member.

| Job                                         | Member              | Trigger                                   |
| ------------------------------------------- | ------------------- | ----------------------------------------- |
| Acted line or narration, multilingual voice | Plus                | `text`, `voice`, optional `instruction`   |
| Drafts, bulk lines, wide language coverage  | Flash               | same fields, larger `voice` list          |
| Narration in a Chinese dialect              | Flash               | multilingual `voice` plus a dialect code  |
| Shift delivery inside one take              | Plus, Flash         | bracket tags in `text`                    |
| Laugh, sigh, or cough inside a line         | Plus, Flash         | sound tags in `text`                      |
| Exact pauses and pronunciation              | Plus, Flash         | `enableSsml` with an SSML document        |
| Another read of a line                      | Plus, Flash         | reword `instruction` (see Draft to final) |
| Plain read by a named preset voice          | previous generation | `text`, `voice`, `language`               |

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic audio work: the
`scenario-audio` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

At authoring time, read off the live schemas:

| Member              | Script cap | Voices                                                | Languages                              | Direction and settings |
| ------------------- | ---------- | ----------------------------------------------------- | -------------------------------------- | ---------------------- |
| Plus                | 20,000     | 4, all multilingual                                   | 16 codes and `auto`, no dialect        | all of the below       |
| Flash               | 20,000     | 84: the same 4, plus English-only and single-language | the same, `other`, 20 Chinese dialects | all of the below       |
| Previous generation | 2,000      | 45 named presets                                      | 10 names and `Auto`, no dialect        | none                   |

Fields shared by Plus and Flash:

- `text`: the script, with bracket tags. It carries the cost: `dry_run` long scripts.
- `voice`: one preset per run. The four multilingual voices carry the same ids on both members. The
  schema does not describe them. Median pitch measured in English on Plus: `xunanchuan_v3.1` about
  93 Hz (low), `longanfengyue_v3.1` 223, `longanhuan_v3.1` 225, `longanlingxin_v3.1` 237 (high).
- `language`: how numbers and symbols are read and which language a multilingual voice speaks. Not
  needed for Mandarin or English.
- `instruction`: delivery in plain words, up to 1,000 characters. Set the language with `language`,
  never here.
- `speed` (0.5 to 2), `pitch` (semitones, -12 to 12), `volume` (0 to 100, 50 normal).
- `format`: mp3, wav, or opus (in an OGG file). `sampleRate` (8000 to 48000, a closed list) defaults
  to 24 kHz, 48 kHz for Opus. Opus rejects 22.05 and 44.1 kHz.
- `seed` (0 to 65535): the schema says the same seed, text, voice, and settings give the same audio.
  Tests at authoring time did not bear this out (see Draft to final).

The previous-generation member has `text`, `voice`, and `language` only: use it when a production
already cast one of its named voices, never as the default.

## Direction lives in two places

**Bracket tags in `text`.** An emotion or manner tag such as `[excited]`, `[sad]`, `[whispers]`, or
`[very slowly]` sets the delivery until the next tag. A sound tag such as `[laughing]`, `[sighing]`,
or `[cough]` is inserted where it stands. Tags are not read aloud. At authoring time, against a
control take without the tags (same seed and instruction), the tagged take came back with the first
sentence whispered, a 0.5 s sigh where `[sighing]` stands, and the second sentence louder, excited
and fast. Place one tag where the delivery turns. A text of only `[laughing] [sighing] [cough]`
returned a 1.58 s clip described as laughter: tags alone do not make a sequence of sounds. Put each
sound tag inside a spoken line, or make one clip per sound (outside this family: `recommend` with
`txt2audio`) and join them locally.

**`instruction`.** One or two plain sentences for the whole take: pace, mood, register, character
("Cheerful, like a radio host"). Use it for the constant and tags for the turns. Never write a
direction as prose inside `text`: anything outside brackets is spoken.

For an exact pause or a forced pronunciation, turn on `enableSsml` and send the script as an SSML
document (`<speak>...</speak>`). The schema does not list the supported elements: start with one
break, then listen. `enableMarkdownFilter` strips headings, list markers, and emphasis from a script
taken from a document.

## Voices and languages

- A multilingual voice speaks every listed language; `language` picks which.
- A Chinese dialect is a `language` code on Flash and needs a multilingual voice.
- A single-language voice on Flash speaks its own language only; its id ends with the language code,
  such as `_fr` or `_pt_br`. Leave `language` on `auto`, or `other` when the language has no code of
  its own.
- Keep one language per run: practitioners report mixed-language scripts failing on the Plus member
  (untested on Scenario at authoring time: check the first output).
- One voice per run. A dialogue is one run per speaker, then an assembly step.

The named presets of the previous generation are not valid on Plus or Flash. So a voice cast there
cannot read a dialect by code, and takes no tags or `instruction`. When the script needs one of
those, recast the part on a multilingual voice and tell the user. When the voice matters more, keep
it and archive the approved files.

## Draft to final

Audition a short excerpt on Flash, then fix `voice`, `instruction`, and tags. Move to Plus only when
the chosen voice is one of the four multilingual ones; the schema does not say a voice sounds
identical on both tiers, so re-check the first line. To redo one line, rerun it alone.

**The seed neither repeats nor rerolls a take. Keep the file of every take you approve.** Measured
at authoring time, sample by sample:

- A plain line on Plus came back identical with seed 7, 21, 40000, and none. A new seed buys the
  same audio again. On Flash, one seed gave two takes of the same plain line.
- A line with tags and an `instruction` varied from run to run on both members, whatever the seed.
  Seed 7 gave two takes 0.6 s apart, one without its sigh. Once, seeds 7 and 21 gave the same take.

For another read, reword the `instruction`, or change the tags or `speed`. Then compare the decoded
audio with the first take (`ffmpeg -i take.wav -f md5 -`) before you offer it as a choice: the files
themselves can differ while the audio is the same.

Verify the words before assembly (see Check the result).

## When to pick this family, when to look elsewhere

Pick it for directed reads from preset voices, and for wide language and dialect coverage. Look
elsewhere, by hard limit:

- A cloned or custom voice, or a voice designed from a description: `recommend` with `txt2audio` and
  that need in the prompt.
- Re-voicing or cleaning a recording: `recommend` with `audio2audio`.
- Dubbing a video or syncing lips: `recommend` with `video2video` or `audio2video`.
- Several speakers in one run, music, or sound effects: `recommend` with `txt2audio`.

Speech has two lanes: a purpose-built speech member like these, and general-purpose video models
that generate picture and voice together. When the line ends up on a generated talking shot, check
both with `recommend`, and run one same-script test when they are close. Unattended, run it only
inside the budget or count the task states; otherwise report the price and stop. `recommend`
compares the live members each session.

## Worked example: a directed character line

Plus, for an acted line on a multilingual voice.

1. `search` with `target="models"`, `query="qwen audio tts"`, `public=true`, and take the newest
   non-deprecated Plus hit, e.g. `model_alibaba-qwen-audio-3-1-tts-plus` (a live hit at authoring
   time: re-discover each session). No hit: stop and report.
2. `model_schema_get` with that id: read the `voice` and `language` values.
3. `model_run` with that `model_id`, `dry_run=true`, and
   `parameters={"text": "[whispers] They are still in the vault. [sighing] [very slowly] Count to ten. [excited] Now run!", "voice": "xunanchuan_v3.1", "language": "en", "instruction": "A tired veteran thief, low voice, dry humor, close to the microphone.", "format": "wav"}`:
   the script length sets the price. Unattended, run only inside the budget the task states;
   otherwise report the price and stop.
4. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
5. `asset_display` the take with `format=json`: its transcript shows whether a tag word was spoken.
   Download the file and keep it: the take may not come back. For another read, reword the
   `instruction`, within the same budget.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the downloaded file against `format` and `sampleRate`: `asset_display` can describe an
  MP3 preview.
- Words: `asset_display` with `format=json` carries an automatic transcript of a speech asset, at no
  cost: no tag or instruction word in it. Pay for a transcription (`recommend` with `audio2txt`)
  only when it is missing or doubtful.
- Sound tags: a level or spectrogram look where the tag stands. A `[sighing]` was missing from one
  take of three.
- Two takes offered as a choice: their decoded audio differs (see Draft to final).

## What you can control and keep consistent

- **Preset voice** (`voice`, one per run; the four multilingual voices share ids on Plus and Flash):
  the same cast voice on every line of a production.
- **Instruction** (`instruction` on Plus and Flash): one constant mood, pace and character for the
  whole take.
- **Bracket tags** (in `text` on Plus and Flash): delivery turns and inserted sounds at chosen words
  (see Direction lives in two places).
- **Speed, pitch, volume, language** (`speed`, `pitch`, `volume`, `language`): one read held across
  lines, numbers and symbols read the same way.
- **A kept line** (its downloaded file): no field brings a take back for certain, `seed` included.

## Related skills

- `scenario-seed-audio`: when a voice is designed from a description or cloned from a clip, or
  several speakers share one file.
- `scenario-heygen-voice`: when a recorded take must be re-voiced, keeping its words and timing.

## Common mistakes

- Writing a stage direction as a sentence in `text`: it is spoken. Use a bracket tag or
  `instruction`.
- Sending tags or an `instruction` to the previous-generation member: it has no such field, so
  expect bracketed words to be read aloud.
- A dialect code with an English-only or single-language voice: dialects need a multilingual voice.
- Opus with a 22.05 or 44.1 kHz `sampleRate`.
- A script past the cap, far lower on the previous generation: split at paragraph ends, one run
  each, same voice, same settings.
- Two languages in one script, or two speakers in one run.
- Asking for a cloned voice or a re-voiced recording: no member takes audio.
