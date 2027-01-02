---
name: scenario-gemini-tts
description: "Use when generating speech with Gemini TTS models on Scenario via MCP: narration and voiceover from a script with a preset voice, two-speaker dialogue or podcast in one file, inline tags for laughs, sighs and pauses, speech in another language, voice auditions, or character lines for a game or a talking video. Keywords: Gemini 3.8 Flash TTS, Flash-Lite TTS, text-to-speech, TTS, voiceover, narration, audiobook, multi-speaker, dialogue."
license: MIT
---

# Scenario Gemini TTS

## Overview

Gemini TTS is Google's speech family on Scenario: two members, a standard tier and a lite tier, with
the same four fields. A run reads a script of up to 5,000 characters with one preset voice, or as a
dialogue between two preset voices, in one of 24 locales. Delivery is directed inside the script
with tags in angle brackets. There is no audio input, so the family speaks text and nothing else: it
does not clone, convert, or dub a voice.

Connection and the core loop: see the `scenario` skill. Model-agnostic audio work, cutting, and
mixing: the `scenario-audio` skill. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

Jobs by input (names from the live schema, caps at authoring time):

| Job                  | Inputs                                              | Behavior                                          |
| -------------------- | --------------------------------------------------- | ------------------------------------------------- |
| One-voice read       | `text` + `voice` + `language`                       | reads the script as written with one preset       |
| Directed read        | the same, with tags inside `text`                   | laughs, sighs, pauses where the tags sit          |
| Two-speaker dialogue | `text` in "Name: line" turns + `multiSpeakerConfig` | one file, one preset per speaker, `voice` ignored |
| Another language     | `text` in that language + matching `language`       | read in that locale                               |
| Voice audition       | one short `text`, one run per candidate `voice`     | same line across presets, pick by ear             |

| Field                | Both tiers                                              |
| -------------------- | ------------------------------------------------------- |
| `text`               | required, 1 to 5,000 characters, drives the cost        |
| `voice`              | 30 presets, default Puck                                |
| `multiSpeakerConfig` | up to 2 rows: `speaker` (64 characters), `speakerVoice` |
| `language`           | 24 locales, default en-US                               |

- The two tiers share one schema, so a payload moves between them unchanged. The lite tier is the
  volume and draft tier. `dry_run` both on the real script.
- No speed, pitch, style, seed, or output format field exists. No field takes audio.
- The capability is `txt2audio`.
- Set `language` to the script's locale every time: the field text says auto-detected, and the
  default is en-US.

## Directing the read

The script is read word for word. Direction goes in tags in angle brackets, placed where the effect
should happen.

- **Listed tags.** The schema names `<laugh>`, `<sigh>`, and `<short pause>`. `<long pause>` is not
  listed: it is not read aloud, but its length is not dependable (below). A `<laugh>` can come back
  as a faint chuckle: check it.
- **Free-form tags and plain-words direction are not dependable.** At authoring time, on the
  standard tier, `<whispering>` was read aloud as the word "Whispering" (word timestamps). On
  Flash-Lite, a plain sentence asking for a whisper and a two second silence was read in full (17.7
  s for three short sentences). No tag or wording produced a whisper. Use only the tags above. For a
  whispered line, outside this family: the `scenario-qwen-tts` skill has a whisper tag, or call
  `recommend` with `txt2audio` and "whispered" in the prompt. The speaker's voice changes with the
  family.
- **`<long pause>`** may add little. On the standard tier at authoring time, one read left a 1.18 s
  gap against 0.42 s between ordinary sentences, and four takes of a dialogue left 0.44 to 1.03 s
  against about 0.4 s. Doubling the tag or giving it its own line did not help. When the pause has
  to be long or exact, do not buy retakes: measure the gap and widen it locally by repeating a quiet
  stretch of it. At 24 kHz, `ffmpeg -i in.wav -af "aloop=loop=4:size=7200:start=40800" out.wav`
  repeats the 0.3 s at 1.7 s four more times: the pause grows by 1.2 s and the rest stays identical.
  Pick a stretch without a click or a breath.
- **Punctuation.** Commas, periods, ellipses, and line breaks set the rhythm. Write numbers,
  acronyms, and unusual names the way they should be said.
- **Delivery changes length.** A tag that slows the read changes the clip duration. Check timing
  after every change when the audio has to fit picture.

Observed on Scenario at authoring time, on the standard tier, judged on file metadata and automatic
description, not by listening:

- A leading tag asking for soft piano in the background, `<short pause>` tags, and a closing tag for
  the fade returned one file described as piano under the voice, then a fade. One run only: for a
  music bed you can control, mix a separate track.
- A sound-effect tag inside a line (`<doorbell>`) was dropped once: the clip held the speech alone.
  Add effects as a separate layer.
- Tags with no words around them (`<heavy breathing> <laugh> <sigh>`) returned breathing and a sigh,
  with no laugh reported. Non-verbal sounds are more dependable inside a spoken line. Several in one
  take is outside this family: one clip per sound from `recommend` with `txt2audio`, joined with
  ffmpeg.

## Voices, dialogue, and long scripts

- **Casting.** The schema ties no preset to a locale or a character. Audition three or four presets
  on one real line of the script, in the target language, before voicing the rest, inside the budget
  or count.
- **Dialogue.** Fill `multiSpeakerConfig` with one row per speaker and start `text` with a "Name: "
  line that uses one of those names. A line with no prefix continues the previous turn. The listed
  tags work inside each turn. Filler words and short reactions in the script make the exchange less
  stiff (practitioners report this; untested on Scenario at authoring time: check the first output).
- **More than two speakers, or a long script.** Split into several runs (per pair of speakers, per
  paragraph or chapter under the character cap), same voices and settings, then assemble the files.
  Takes vary between runs because no seed exists, and a preset's pitch moves with them: at authoring
  time Puck measured 91 and 113 Hz in two dialogues, and about 135 Hz on a lone French line. Compare
  the median pitch of the parts before joining them, and tell the user when one stands apart.
- **Fixes.** To repair a sentence, voice that passage again alone. Cut the old one out with
  `model_scenario-audio-cut` (fixed id: the one platform tool for that operation), then join the
  pieces locally: it does not join files. In another language, transcribe the take and compare it
  with the script before it ships: a mispronounced line is cheaper to catch there than after the
  mix.
- **Downstream.** A finished line can drive a lip-sync step or serve a video model as audio
  reference. Approve the read first.

## When to pick this family, when to look elsewhere

Check the request against the hard limits first:

- preset voices only: no cloning, voice design, voice conversion, or dubbing;
- two speakers per file and 5,000 characters per run at most;
- no speaking-rate, pitch, or seed field.

Inside those limits two lanes compete: a preset-voice speech member like these (light, predictable,
good for volume or a pipeline step) and speech members built around a voice identity (cloned or
designed voices, numeric expressiveness settings). Neither wins by default. Call `recommend` with
the capability and the user's own words: `txt2audio` for speech from text, `audio2audio` for
re-voicing a recording. When two picks are close and the read matters, voice the same two lines on
both and compare by ear. Unattended, only inside the task's budget or count; otherwise report both
prices. A voice the team already approved stays.

Inside the family, draft and bulk-generate on the lite tier, and move a line to the standard tier
when the delivery has to carry emotion. Practitioners report flatter delivery and longer clips on
the lite tier (untested on Scenario at authoring time: check by ear).

## Worked example: a two-host intro in one file

1. `recommend` with capability `txt2audio` and the user's words ("a 20 second podcast intro, two
   hosts, friendly"). On `no_match`, stop and report. When this family is the pick, confirm the
   members with `search` (`target="models"`, `query="gemini tts"`, `public=true`) and take a hit
   that carries no deprecated tag, e.g. `model_google-gemini-3-8-flash-tts` (a live hit at authoring
   time: re-discover each session).
2. `model_schema_get` with that id: read the preset list, the locales, and the caps.
3. `model_run` with that `model_id`, `dry_run=true`, and the exact
   `parameters={"text": "Maya: Welcome back to the workshop. <short pause> Today we open the box nobody dared to open.\nSam: <laugh> Speak for yourself, I opened it yesterday.\nMaya: <sigh> Of course you did.", "multiSpeakerConfig": [{"speaker": "Maya", "speakerVoice": "Kore"}, {"speaker": "Sam", "speakerVoice": "Puck"}], "language": "en-US"}`.
   Re-estimate after script edits: character count moves the price. Unattended, run only inside the
   budget or count the task states; otherwise report the price and stop.
4. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
5. `asset_display` the output and listen: both voices present, the names not spoken, the tags
   performed and not read. Regenerate a turn that misses, since takes vary, within the same budget.
   Unattended, run the checks below and say what nobody heard.

## Replaced members

| Old member           | Use instead       |
| -------------------- | ----------------- |
| Gemini 2.5 Pro TTS   | the standard tier |
| Gemini 2.5 Flash TTS | the lite tier     |

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the duration: a spoken direction shows up as extra seconds.
- Words: `asset_display` with `format=json` carries an automatic transcript of a speech asset, at no
  cost. Every name, tag word or direction word in it is a defect. Pay for a transcription
  (`recommend` with `audio2txt`) only when it is missing or doubtful, or for speaker labels.
- Pauses: `ffmpeg` `silencedetect` (about -35 dB), the gap at the tag against the gap between
  ordinary sentences. Do not count on a transcription for gaps: with word timestamps on, it can
  return one time per turn.
- Laugh or sigh: a level or spectrogram look at the spot shows a breathy, unvoiced burst. Whether it
  sounds like a laugh needs a listen: unattended, report it as unheard.
- Dialogue: median pitch per turn (`librosa.pyin`, or any autocorrelation tracker) differs between
  the two voices (138 Hz against 211 Hz in one run at authoring time), only when the brief has two
  voices.

## What you can control and keep consistent

- **Voice preset** (`voice`, 30 presets): one voice held for a whole character or narration; keep
  the tier and `language` fixed with it.
- **Two named speakers** (`multiSpeakerConfig`, up to 2 rows): each speaker keeps its own preset
  through a dialogue; for a larger cast, give each split run the rows of its own two speakers and
  keep each speaker on the same preset.
- **Delivery tags** (`<laugh>`, `<sigh>`, `<short pause>` inside `text`): a delivery change lands on
  the exact word; free-form tags are read aloud.
- **Locale** (`language`, 24 locales): the read stays in one language and accent; set it on every
  run.

## Related skills

- `scenario-qwen-tts`: when a line must be whispered, delivery is directed in plain words, or speed
  or pitch has to be set.
- `scenario-seed-audio`: when a voice is cloned or described, or more than two voices share one
  script.

## Common mistakes

- Looking for a style, speed, or emotion field: none exists, direction lives in the script.
- Expecting a sound effect from a tag inside a line: dropped at authoring time. Layer it instead.
- A free-form tag (`<whispering>`) or a stage direction in plain words: read aloud. Keep to the
  listed tags.
- Filling `voice` in dialogue mode: it is ignored once `multiSpeakerConfig` has rows.
- Starting dialogue text without a "Name: " prefix, or with a name missing from the config.
- Passing `multiSpeakerConfig` as a bare object: it is an array.
- Buying retakes for a longer pause: widen the gap locally.
- Leaving `language` at its default for a script in another language.
- Asking for a cloned voice or a third speaker: outside the family, route through `recommend`.
- Several brand names in one line: rejected by moderation once at authoring time. Reword or split
  the line.
