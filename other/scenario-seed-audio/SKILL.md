---
name: scenario-seed-audio
description: "Use when generating speech or scene audio with Seed Audio or Seed TTS models on Scenario via MCP: multi-speaker dialogue with ambience, effects and music from one script, a voice designed from a description, cloned from a short clip or derived from a portrait, adding sound to a silent video, re-voicing or dubbing a video from a script, narration with word timings for subtitles, or preset-voice TTS with SSML. Keywords: Seed Audio 1.5, Multilingual, Seed TTS 3.0, video to audio, dub, voice clone."
license: MIT
---

# Scenario Seed Audio

## Overview

Three members, three contracts. Seed Audio is a scene audio generator: one script returns dialogue,
ambience, effects and music in a single mixed file, and it is the member that takes a video. Seed
Audio Multilingual speaks a script in an auto-detected language and returns timing data. Seed TTS
reads long text in a preset voice. None has a `seed` field: every run is a new take.

Wrong instrument: lip sync, transforming a recording (audio inputs are voice samples), stems, a
saved voice id.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic audio work: the
`scenario-audio` skill. If a sibling skill named here is missing from your available skills, load it
with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

| Job                                  | Member                   | Inputs that trigger it                        |
| ------------------------------------ | ------------------------ | --------------------------------------------- |
| Dialogue scene with its sound world  | Seed Audio               | `textPrompt` alone                            |
| Voice designed from a description    | Seed Audio, Multilingual | description written in `textPrompt`           |
| Voice taken from clips               | Seed Audio, Multilingual | `audioReferences`, cited `@Audio1`, `@Audio2` |
| Voice derived from a portrait        | Seed Audio, Multilingual | `imageReference`                              |
| Sound for a silent video             | Seed Audio               | `video`, cited `@Video1`, plus the soundtrack |
| Re-voice or dub a video              | Seed Audio               | `video` plus only the translated script       |
| Narration with word and line timings | Multilingual             | `enableSubtitle` (on by default)              |
| Long narration, preset voice, SSML   | Seed TTS                 | `text` or `ssml`, `voice`, `instructions`     |

Read caps off `model_schema_get`. At authoring time:

|                  | Seed Audio                   | Multilingual                 | Seed TTS              |
| ---------------- | ---------------------------- | ---------------------------- | --------------------- |
| Script cap       | 3,000 characters             | 3,000 characters             | 10,000 characters     |
| Voice source     | text, clips, image           | text, clips, image           | preset `voice` list   |
| Video input      | one, 120 s, 100 MB           | none                         | none                  |
| Timing data      | none                         | word and line                | word, off by default  |
| Language         | written in the prompt        | detected from script         | `language` or `auto`  |
| Speed, volume    | -50 to 100, 0 is normal      | -50 to 100, 0 is normal      | 0.5 to 2, 1 is normal |
| Their fields     | `speechRate`, `loudnessRate` | `speechRate`, `loudnessRate` | `speed`, `volume`     |
| Pitch, -12 to 12 | `pitchRate`                  | `pitchRate`                  | `pitch`               |

Cost rides the script length, and the `video` on Seed Audio: `dry_run` the exact payload. With a
video, a shorter script quoted the same price at authoring time, several times a text-only scene:
trimming words does not make a retake fit the budget.

Seed TTS: `voice` takes one id from a closed list, and any voice speaks any listed language. A
dialect code in `language` also sets the accent. Delivery goes in `instructions`, an array of up to
five short directions that not every voice follows: audition one sentence first. `text` and `ssml`
exclude each other. `enableSubtitle` adds a JSON file of word times, not in every language.
`textNormalization` is on by default: turn it off to read numbers and symbols as written. `format`
is mp3, wav, or ogg_opus, and Opus runs at 48 kHz only.

## Write a scene, not a line

Seed Audio voices only the lines you type. Everything outside the quotation marks is direction.

- Sound effects ride in the same script, described in plain words between the quoted lines (a
  doorbell ringing twice, a door slamming). One run at authoring time with quoted dialogue and two
  such effects returned one 6.9 s file: the transcription held only the spoken lines, with no tag
  read aloud, and the waveform showed five separate sound bursts. Effect timing is general, not per
  cue: check each effect by ear.
- Non-verbal human sounds (laugh, sigh, gasp), seen in one run on Seed Audio at `sampleRate` 24000
  at authoring time: describe the scene in words and forbid speech: "Environment: a quiet room, no
  music. Characters: a young woman, warm natural voice. A woman reacts without speaking a single
  word, in this order: laughs out loud about two seconds, then a long tired sigh, then a sharp
  startled gasp. Vocal sounds only, no words, no dialogue." The 6.05 s file held three events in the
  asked order (laugh pulses early, a breathy voiced event near 3 s, a sharp burst near 5 s). The
  transcription held only laughter syllables and "Ah!". Listen to confirm the middle event is a sigh
  and the last a gasp.
- Use three blocks: `Environment:` (place and sounds), `Characters:` (one voice note each),
  `Dialogue:` (the lines in speaking order).
- Write each line as `Name (emotion, delivery): "line"`. The label is not read aloud.
- Order a voice note: age and gender, register, texture, one distinctive trait, pace. A note per
  character before the lines gives distinct voices in one run.
- Keep to one ambience and two or three sound events. Say when the music enters, and keep it low.
- Close with a mix priority ("Dialogue stays clear above everything"). The output is one mixed file:
  the balance cannot be fixed afterward.
- There is no duration field. State the total length, size the script to it, and measure the result.
  At authoring time a 10 s scene came back at 10.1 s with the first line at 2.0 to 3.9 s, 4.9 s of
  ambience alone, and the second line at 9.2 to 10.0 s, right at the end: pace is general, so leave
  tail room after the last line.
- The level varies by run: that scene came back quiet (ambience near -64 dB, speech peaking near -29
  dB RMS), and a scored video came back at -23 LUFS with its peak at -1 dBTP. Measure with
  `loudnorm` or `ebur128` before you add gain.
- Time windows on lines are direction, not a guarantee. In one run on a 12 s video, lines asked at
  about 2 and 6 seconds started at 1.98 and 6.24 s. Measure, then do final sync in assembly.

On Multilingual, wrap the script in a read instruction:
`In the calm voice of a museum guide in her fifties, read the following: "..."`. The language comes
from the script, which can switch language mid-sentence. Scene layers are not stated for this
member: keep ambience and music on Seed Audio.

## Voices: describe, sample, or portrait

- A real person's voice clip or portrait needs that person's consent, before the upload. Unattended,
  when the task does not state it, stop and report. A generated voice or face needs none.
- A described voice changes from run to run. Lock it with a clip: approve one take, keep it as an
  asset, and pass it in `audioReferences` on every later run. The family stores no voice.
- Cite clips by position and bind each to a character: `Captain (@Audio1, weary): "..."`.
- `audioReferences` is an array even for one clip. A bare value is ignored without an error.
- Three clips at most, 30 seconds and 10 MB each at authoring time. Further voices come from
  descriptions. Trim a recording with `model_scenario-audio-cut` (a fixed id: Scenario's single
  deterministic tool for the operation).
- `imageReference` (one image, 10 MB) gives the voice only and excludes `audioReferences` and
  `video`. A portrait can miss an accent: when it matters, use a clip.
- A locked take carries across languages: pass it as `@Audio1` with the translated script on
  Multilingual, compare each take with the lock, and redo the ones that drift.

## Video in: sound, re-voice, dub

- Check the clip against the schema: at least 409,600 pixels in all (640 x 640), 300 pixels high and
  23 fps, at most 120 seconds and 100 MB at authoring time. Cut a longer edit with
  `model_scenario-video-cut` (fixed id, same reason); the music restarts at each join.
- Open with `For @Video1:` and describe the soundtrack. Sounds are read from the picture, spoken
  words are not: type every line. When no speech is wanted, say so.
- The result is the audio plus the same video with the new track. Lips, length and size do not
  change, but the picture is re-encoded. For a master, put the returned audio on the original file:
  `ffmpeg -i source.mp4 -i audio.mp3 -map 0:v -map 1:a -c:v copy -c:a aac out.mp4`.
- To dub, write only the script, already translated. There is no language field and no translation
  step. To keep the speaker's voice, pass a clip of it, pulled with `model_scenario-audio-extract`
  (fixed id), then trimmed with `model_scenario-audio-cut` to one stretch of that speaker within the
  clip limit.
- Leave `speechRate` at 0 with a video, or the track drifts from the picture.

## When to pick this family, when to look elsewhere

Pick it for voices with their sound world in one pass, sound that follows an existing picture, or a
voice from a description, a short clip or a portrait.

Look elsewhere by capability, with a live `recommend` call in the user's own words:

- Re-voicing or cleaning a recording: `audio2audio`.
- A music track, a song, isolated effects or loops: `txt2audio`, with the need in the prompt.
- Moving lips: `audio2video` or `video2video`.

Speech has two lanes: a purpose-built reader with fixed voices, and a general scene member that acts
the line. `recommend` orders them at request time; when two are close, run one line on both.
Unattended, run both only inside a budget or count the task states; otherwise report the price and
stop.

## Worked example: score a silent cut with two voices

1. `search` with `target="models"`, `query="seed audio"`, `public=true`. Take the newest
   non-deprecated hit with `video2audio`, e.g. `model_byteplus-seed-audio-1-5` (a live hit at
   authoring time: re-discover each session). No hit: stop and report.
2. `model_schema_get` with that id. Check the video floor against the clip.
3. `upload_asset` the silent cut and the approved voice clip of the captain, whose speaker agreed to
   this use.
4. `model_run` with `dry_run=true` and the exact parameters:
   `{"video": "asset_v", "audioReferences": ["asset_a"], "textPrompt": "For @Video1: a harbor at night. Rain on a tin roof, one distant foghorn near the end. Captain (@Audio1, weary, unhurried): 'We leave at first light.' Deckhand (young man, light quick voice, nervous): 'And if the tide turns?' Low strings enter after the last line. Dialogue stays clear above everything."}`.
   Unattended, run only inside a budget or count the task states; otherwise report the price and
   stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the job id,
   re-called with `pending_job_ids` on timeout, never a second `model_run`.
6. `asset_display` the returned video. Check each line is spoken once, in the right voice, with no
   added speech. A miss is a new run, within the same budget.

## Replaced members

| Old member                  | Use instead             |
| --------------------------- | ----------------------- |
| Seed Audio 1.0              | Seed Audio              |
| Seed Audio 1.0 Multilingual | Seed Audio Multilingual |

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the duration against the stated length.
- Ambience: per-0.1 s level in the gaps between lines. A steady level well above digital silence
  (about -64 dB at authoring time) means a bed is present.
- Lines: one speech-to-text pass for the quoted lines and no label or emotion word, only when the
  brief depends on the words. Use a local tool; without one, or for one speaker label per character,
  `recommend` with `audio2txt` (a paid run).
- Line times, for subtitles: read them off the waveform. A transcription's times may be per line and
  rounded.

## What you can control and keep consistent

- **Voice clips** (`audioReferences`, up to 3, cited `@Audio1` to `@Audio3`, on Seed Audio and
  Multilingual): one approved take locks a character's voice across runs and languages (see Voices).
- **Voice image** (`imageReference`): a voice derived from a portrait, without clips or video.
- **Video** (`video` on Seed Audio, cited `@Video1`): sound or a dub timed to the picture, which is
  re-encoded but not altered.
- **Preset voice, language, delivery** (`voice`, `language`, `instructions` or `ssml` on Seed TTS):
  one fixed voice and accent, with directed pauses and pronunciation.
- **Speech rate** (`speechRate` on Seed Audio and Multilingual): the pace; left at 0 with a video.

## Related skills

- `scenario-heygen-voice`: when a recorded take must be re-voiced, keeping its words and timing.
- `scenario-sonilo`: when music or effects are written per time range of a clip.

## Common mistakes

- A bare value in `audioReferences`: ignored silently.
- Expecting stems, a format choice or timing data from Seed Audio: timing data is on Multilingual
  and Seed TTS, `format` on Seed TTS.
- A scene script or bracketed emotion tags sent to Seed TTS: its delivery field is `instructions`.
- One member's scales on another: 0 is normal on Seed Audio, 1 on Seed TTS.
- Rewriting a harmless prompt after one content-check failure: retry it unchanged first.
- Asking for music or a song alone from text: this family voices scenes. Use `recommend` with
  `txt2audio`.
