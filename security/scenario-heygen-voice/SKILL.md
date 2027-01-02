---
name: scenario-heygen-voice
description: "Use when making or changing a spoken track with HeyGen voice models on Scenario via MCP: reading a script in a library voice, reading it in a voice cloned from a recording, re-voicing a recorded take while keeping its words and timing, or preparing the speech file a HeyGen avatar or lip sync run will perform. Keywords: HeyGen Voice, Voice Turbo, Speech to Speech, text to speech, TTS, voice clone, voice changer, re-voice, narration."
license: MIT
---

# Scenario HeyGen Voice

## Overview

HeyGen's voice members on Scenario do two jobs: read a text aloud, in a library voice or in a voice
cloned from a recording, and re-voice an existing recording. Their main use is the speech file that
a presenter run performs: the avatar members list library voices only, so a cloned or re-voiced read
is made here and passed to them as `audio`. Discover the members with `search` (`target="models"`,
`query="heygen voice"`, `public=true`) and treat `model_schema_get` as the contract.

They are the wrong instrument for dialogue between several speakers in one run, for delivery steered
by tags or instructions, and for music or sound effects.

Connection and the core loop: see the `scenario` skill in this repo; model-agnostic audio work: the
`scenario-audio` skill. The talking presenter, lip sync, and video translation: the
`scenario-heygen-video` skill. If a sibling skill named here is missing from your available skills,
load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

| Job                          | Member             | Deciding inputs                      |
| ---------------------------- | ------------------ | ------------------------------------ |
| Script in a library voice    | Voice, Voice Turbo | `text`, `voice`                      |
| Script in a cloned voice     | Voice, Voice Turbo | `text`, `audio` (recording to clone) |
| Re-voice a take, timing kept | Speech to Speech   | `audio` (the take), `referenceAudio` |

Facts read off the schema at authoring time:

- Voice and Voice Turbo share one schema: `text` (5,000 characters), `voice`, `audio`, `language`,
  `expressivenessBoost`. A payload moves between them unchanged.
- `voice` takes library names (24). The schema gives no gender, age or accent. Compare voices for
  free first: the model's `search` hit lists `exampleAssetIds`, and `asset_get` on one shows its
  `metadata.voice`. Then audition on one short sentence, inside the budget or count. Median pitch
  measured at authoring time: Meredith 150 Hz, Nadine 155 Hz, Sabrina about 200 Hz. The schema says
  `voice` is ignored when `audio` is set. Runs at authoring time agreed: with both fields set,
  output pitch followed the recording (a 187 Hz recording gave 187 Hz and 184 Hz), not the library
  voice.
- `audio` on these two is the recording to clone: one speaker, up to 3 minutes. The clone lives for
  that run. No voice id comes back, so every later run passes the recording again.
- `expressivenessBoost` (0 to 1, default 1) acts on a cloned voice only per the schema. At authoring
  time, 1 and 0.1 on the same recording changed the take (8.15 s against 8.57 s), but which value
  sounds more expressive was not established. Listen, and keep one value per character. Clone
  fidelity by ear was not confirmed.
- `language` pins the language of the text on the readers (39 codes), and the language of the
  reference voice on Speech to Speech. Empty means detected.
- Speech to Speech has no text, does not translate, and needs both recordings: `audio` is the take
  to say again (up to 5 minutes, words and timing kept) and `referenceAudio` is the target voice
  (one speaker, up to 3 minutes). It adds `removeBackgroundNoise`, which cleans both recordings and
  is slower, and a best-effort `seed`.
- No speed, pitch, output format, or tag field exists on any member, and no seed on the two readers.

The same field name means two things: `audio` is the voice to clone on the readers and the
performance to keep on Speech to Speech. Check which member the payload is for.

Text length drives the cost on the readers; the take's length drives it on Speech to Speech. Run
`dry_run` on the exact payload before a long read.

## Writing the text and choosing the route

Write for the ear: short sentences, everyday words, punctuation where a breath falls. No field takes
a direction, so delivery comes from the wording and the voice. Do not add bracketed emotion tags:
the schema states no tag support, and a tag may be read aloud. Respell a mispronounced name the way
it sounds. Split a script past the character cap into several runs at paragraph breaks, and keep the
same voice or the same clone recording across them.

A dialogue is one run per speaker, then an edit: each run holds one voice.

Choose the route by what must survive:

- The wording only: type the script and use a library voice. Suited to volume and plain information.
- A specific person's voice: type the script and clone from a recording, with their permission.
  Unattended with no permission stated in the task, stop and report.
- A specific performance: record the take, then Speech to Speech. Pauses, emphasis, and pacing stay,
  and only the voice changes. Practitioners report that typed speech sounds read and that a clone
  misses the speaker's own pacing, which is the case for this route.

Recording to clone, as practitioners report it (untested on Scenario at authoring time: check the
first output): a quiet, dead room, the microphone 15 to 20 cm away, no music, echo, or clothing
noise, since the clone inherits what is in the file. Ten seconds can work; a minute or two of normal
talking with varied pace and energy comes closer. Use a dedicated recording, not the soundtrack of a
video. Clean it lightly: heavy noise reduction is reported to make the clone robotic.

For a presenter video, finish the voice first. Listen to the read for names, pronunciation, and
pacing, then pass its asset id as `audio` to the avatar or lip sync member. At authoring time the
avatar members accept up to 300 seconds of speech and the lip sync members up to 600. The
performance on screen follows the speech, so a fix made here is cheaper than a video rerun.

## When to pick this family, when to look elsewhere

Speech has two lanes: plain readers with few controls (this family), and speech models steered by
inline tags, instructions, or delivery dials. This family fits when the track feeds a HeyGen
presenter run, or when a clone made from one recording in the same call is enough. Look elsewhere
when the request needs a saved, reusable voice id, several speakers in one run, tagged emotion,
speed control, timestamps, or a set output format. Call `recommend` with the job in `prompt` and
capability `txt2audio` (reading) or `audio2audio` (re-voicing). When two candidates are close and
the read matters, run the same two sentences on both. Unattended, only inside the task's budget or
count; otherwise report both prices.

## Worked example: a cloned read for a presenter video

1. `upload_asset` the speaker's recording (see the `scenario` skill) to get `asset_sample`.
2. `search` with `target="models"`, `public=true` and `query="heygen voice"`, and take the Turbo
   member for the draft, e.g. `model_heygen-voice-turbo` (a live hit at authoring time: re-discover
   each session). No hit: stop and report. Do not settle this with `recommend`: at authoring time it
   called HeyGen Voice unavailable while `search` listed it and it ran.
3. `model_schema_get` with that id: confirm `text`, `audio`, `language`, `expressivenessBoost`.
4. `model_run` with `dry_run=true` and the exact
   `parameters={"text": "Three things make a good demo. One, a clear problem. Two, a short path to the answer. Three, a reason to act today.", "audio": "asset_sample", "language": "en", "expressivenessBoost": 0.7}`.
   Unattended, run only inside the budget or count the task states; otherwise report the price and
   stop.
5. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
6. `asset_display` the result and listen. If the read is flat or overplayed, change
   `expressivenessBoost` or the wording, and rerun within the same budget. Then send the full script
   with the same recording, on the standard member if the draft falls short: `model_schema_get` on
   it and `dry_run` first, same budget rule.
7. Pass the final asset id as `audio` to the presenter member: `search` with `target="models"`,
   `public=true` and `query="heygen avatar"` for a photo that speaks, or `query="heygen lipsync"`
   for an existing video. Then run `model_schema_get` and `dry_run` on it as above.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the duration: a clone of a different recording or a changed `expressivenessBoost` moves
  it.
- Words: `asset_display` with `format=json` carries an automatic transcript of a speech asset, at no
  cost: compare it with the script. Pay for a transcription (`recommend` with `audio2txt`) only when
  it is missing or doubtful.
- Speech to Speech: the same duration as the take, and the same pauses (`ffmpeg` `silencedetect` at
  -30 dB on both: a stricter level can miss a pause in the new voice). At authoring time two takes
  of 8 to 9 s kept their length exactly and their phrase edges within 0.1 s.
- Clone or library voice: median pitch of the output against the recording (`librosa.pyin`, 70 to
  500 Hz, or any autocorrelation tracker), only when the brief depends on voice identity. A close
  pitch does not prove likeness: that needs a listen.

## What you can control and keep consistent

- **Library voice** (`voice` on Voice and Voice Turbo): one of 24 named voices, the same name on
  every part of a long script.
- **Voice recording to clone** (`audio` on the readers): one speaker cloned for the run; no id comes
  back, so pass the same recording on every run of a series.
- **Target voice for a take** (`referenceAudio` on Speech to Speech): the take keeps its words,
  pauses and timing, only the voice changes.
- **Language** (`language` on the readers): pins the spoken language instead of detecting it from
  the text.
- **Expressiveness** (`expressivenessBoost`, cloned voices only): keep one value per character
  across runs.

## Related skills

- `scenario-heygen-video`: when the finished speech file drives a talking photo, an avatar, or a lip
  sync run.
- `scenario-qwen-tts`: when delivery is directed by bracket tags or a plain-words instruction.
- `scenario-gemini-tts`: when two speakers share one file, or laughs, sighs and pauses are tagged.

## Common mistakes

- Setting `voice` next to `audio` and expecting the library voice: the schema says the recording
  wins.
- Expecting a voice id to reuse: none is returned. Pass the recording on every run.
- Tuning `expressivenessBoost` on a library voice: it acts on cloned voices only.
- Putting the take in `referenceAudio` and the target voice in `audio` on Speech to Speech: the two
  are the other way round.
- Writing emotion tags or stage directions in `text`: they can be read aloud.
- Sending two speakers in one recording to clone: the field asks for a single speaker.
- Cloning from a noisy clip or a video soundtrack and blaming the model for the hiss.
- Making the presenter video first and fixing the voice afterward: the video has to be rerun.
