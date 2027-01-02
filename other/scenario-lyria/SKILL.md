---
name: scenario-lyria
description: "Use when generating music with Google Lyria models on Scenario via MCP: full songs with vocals from a style brief and lyrics, instrumental beds and themes, section layouts with [Verse] and [Chorus] tags or timestamp ranges, new music in the style of an instrumental reference track, or music written from reference images. Keywords: Lyria 4, Lyria 3.5, text-to-music, image-to-music, song generation, lyrics, vocals, instrumental, BPM, key, structure tags, soundtrack, WAV."
license: MIT
---

# Scenario Lyria

## Overview

Lyria is Google's music family on Scenario. Two members are in use, and the reference you have
decides between them:

- **Lyria 4**, the newer one and the default: a `prompt`, an optional instrumental reference track
  in `audio`, and an `outputFormat`.
- **Lyria 3.5**: a `prompt` and optional reference `images`. It is the only member that takes
  pictures.

Everything else a music tool usually exposes as a field (lyrics, length, tempo, key, vocals or none,
section order) is written into the prompt. The reference track guides the style of new music. The
family does not cover, extend, or repair an existing track.

Connection and the core loop: see the `scenario` skill. Model-agnostic audio work, cutting, and
mixing: the `scenario-audio` skill. If a sibling skill named here is missing from your available
skills, load it with `skill_get` (Scenario MCP) or ask the user to install it
(https://github.com/scenario-labs/skills#install); unattended, proceed from tool schemas and flag
the gap.

Unattended, every billed call counts (drafts, comparisons, retries, `prompt_spark`): stay inside the
task's budget or count, else report the price and stop.

## Quick reference

| Job                          | Member    | Inputs             | What to write                                         |
| ---------------------------- | --------- | ------------------ | ----------------------------------------------------- |
| Song with your lyrics        | Lyria 4   | `prompt`           | style brief, then section tags with the lyric lines   |
| Song, lyrics left to it      | Lyria 4   | `prompt`           | style brief and the subject, no lyric lines           |
| Instrumental                 | Lyria 4   | `prompt`           | style brief plus "Instrumental only, no vocals"       |
| New music in a track's style | Lyria 4   | `prompt`, `audio`  | what to keep from the reference, what to change       |
| Music from images            | Lyria 3.5 | `images`, `prompt` | what the pictures are for: mood, subject, lyric theme |
| Wordless vocals              | either    | `prompt`           | syllables (ooh, ah, la) as the only lyrics            |
| Same lyrics, new genre       | either    | `prompt`           | lyric block unchanged, style brief rewritten          |

Fields, read off the live schemas at authoring time:

| Field          | Lyria 4                               | Lyria 3.5                             |
| -------------- | ------------------------------------- | ------------------------------------- |
| `prompt`       | required, up to 5,000 characters      | up to 5,000, optional beside `images` |
| `audio`        | one MP3 or WAV, 3 to 300 s, 100 MB    | none                                  |
| `images`       | none                                  | array of up to 10 asset ids           |
| `outputFormat` | `mp3` (default) or `wav`, both 48 kHz | none (one run: MP3, 44.1 kHz)         |
| Capability     | `txt2audio`, `audio2audio`            | `txt2audio`                           |

- The reference track must be instrumental: one with singing or speech is refused. Take the
  instrumental stem of a song first, with a stem separation member (`recommend` with `audio2audio`).
- `images` is an array even for one image, and a bare value is ignored. The schema gives the images
  no role, so the prompt has to.
- Lyria 4 writes up to 5 minutes, and the length is asked for in the prompt.
- No member has a `duration`, `seed`, `lyrics`, or negative prompt field. Read `model_schema_get`
  each session: a field added later replaces the wording workaround.
- Launch with `wait=false`.

## Writing the prompt

Write the prompt as a production brief in blocks, in this order:

1. Track type and style: genre stack, era, mood, tempo in BPM, key, target length.
2. Instrumentation: the named instruments and textures, and how the energy moves (sparse opening,
   build, strip back, final chorus).
3. Vocals: voice type, range, delivery, harmonies, language. Or "Instrumental only, no vocals".
4. Structure and words: section tags in square brackets, each followed by its lyric lines.

Both schemas name two layout syntaxes: section tags such as [Verse], [Chorus], [Bridge], and
timestamp ranges such as [0:00 - 0:10]. Use tags to order a song. Use ranges when a section has to
sit at a point in time, and treat the times as a request (see the limits below).

Observed on Lyria 3.5 at authoring time, judged on file metadata and automatic transcription, not by
listening. On Lyria 4, one run sang each of three given lines once, in order, with nothing added,
after the prompt said "Sing only the lyric lines written below, no ad-libs". The other points were
not tested there:

- **Casting.** A duet brief with each section tagged by who sings returned a 157 s song. A diarized
  transcription showed three speakers, with the second verse on a different voice from the first.
  Gender and delivery were not confirmed by ear.
- **Added words.** The same run added lyrics beyond those given. Say in the prompt to sing only the
  lines written, then check.
- **Style from descriptors.** A 1970s soft-rock brief (walking bass, Rhodes, brushed drums, strings,
  no artist names) returned a track described as piano and slow chords. The band sound was not
  confirmed, so judge a style match by ear.
- **Cues.** Lyric lines under section tags are sung. An arrangement cue in parentheses under a tag
  ("(fiddle enters, drums drop out)") is not sung. Whether the arrangement followed it was not
  verified.
- **Syllables** as the only lyrics return vocal sounds and no words.

Practitioners report, on the provider's own app (untested on Scenario at authoring time: check the
first output):

- Describe a target sound through its ingredients (bass line, vocal range, vocal manner, production
  era). Artist names are refused or ignored.
- Lyrics the model writes itself lean on stock phrases. When the words matter, write them or have a
  language model write them, and pass the full sheet.
- For a regional or fusion style, name the language and the traditional instruments.
- With images, the generated lyrics pick up visible details (objects, colors, setting). Say which
  details matter.

## What the prompt cannot guarantee

Length, tempo, and repeatability have no field, and the prompt does not replace one. The figures are
single runs at authoring time, on Lyria 3.5 unless a line names Lyria 4.

- **Length.** Asked for 30 seconds, two runs returned about 62 s. Asked for 45 s, another returned
  61.6 s. Other runs came back between about one and three minutes. Lyria 4, asked for 60 s,
  returned 57.9 s. Ask for a length to steer, then cut with `model_scenario-audio-cut` (a fixed id:
  the one platform tool for that operation). End the prompt on a clean final chord so the cut has
  somewhere to land.
- **Timestamp ranges.** Ranges written for 20 s returned a 59 s file with sound from 0.5 s to 56 s.
  Treat them as a hint, not a timeline.
- **Tempo.** A 128 BPM request measured about 89 BPM, an 80 BPM request about 83, and a 70 BPM
  request about 72. Lyria 4 measured 96 BPM for 96 asked. Measure the result before cutting picture
  to it.
- **Repeatability.** Without a seed, every run is a new song, melody included. Keep the asset id of
  a take you like: it cannot be regenerated or patched.

## When to pick this family, when to look elsewhere

Check the request against the hard limits first:

- no cover, extension, section replacement, or stems;
- no duration, tempo, or seed field: nothing is certain to land on an exact length or repeat a take;
- pictures and a reference track never go in one run: no member takes both.

Inside those limits two lanes compete: a prompt-driven song model like this one, and members built
around explicit controls (a duration field, a lyric sheet field, a section plan, a seed). Neither
wins by default. Call `recommend` with the user's own words: `txt2audio` for a new track,
`audio2audio` when a recording is the input. When two picks are close and the track matters, run the
same brief on both and compare by ear. Unattended, only inside the task's budget or count; otherwise
report both prices. A model the team already approved stays.

## Worked example: a sung theme

1. `recommend` with capability `txt2audio` and the user's words ("a folk theme song for our game").
   On `no_match`, stop and report. When this family is the pick, confirm the member with `search`
   (`target="models"`, `query="lyria"`, `public=true`). Take Lyria 4, e.g. `model_lyria-4` (a live
   hit at authoring time: re-discover each session): step 3 sends `outputFormat`, which 3.5 lacks.
   With concept images, take the 3.5 hit instead and follow the variant below.
2. `model_schema_get` with that id: confirm the fields and their caps.
3. `model_run` with that `model_id`, `dry_run=true`, and the exact
   `parameters={"prompt": "Warm indie folk theme song, 96 BPM, G major, about 90 seconds. Fingerpicked acoustic guitar, upright bass, brushed drums, fiddle. Soft female lead vocal, close harmonies in the chorus. End on a held final chord.\n\n[Intro]\n(solo guitar)\n\n[Verse]\nLantern on the harbor wall\nBoats come home before the squall\n\n[Chorus]\nCarry me, carry me, tide and stone\n\n[Outro]\n(fiddle alone, final chord)", "outputFormat": "wav"}`.
   Unattended, run only inside the budget or count the task states; otherwise report the price and
   stop.
4. Repeat `model_run` without `dry_run` and with `wait=false`, then `jobs_wait` with the returned
   job id, re-called with `pending_job_ids` on timeout, never a second `model_run`.
5. `asset_display` the output and listen; unattended, run the checks below and say what nobody
   heard. Check the length and the tempo before the track goes under a cut, and trim when it runs
   long.

Variants of step 3, after `upload_asset` (see the `scenario` skill):

- **From concept images**: confirm the Lyria 3.5 hit, e.g. `model_lyria-3-5`, in the same `search`,
  read its `model_schema_get`, then run it with the same prompt plus "Take the setting and two
  visible details from the reference images for the lyrics", `"images": ["asset_a", "asset_b"]`, and
  no `outputFormat`.
- **In the style of a track the user may use**: `model_lyria-4` with `"audio": "asset_t"`, one id
  and not an array, and a prompt naming what to keep (groove, instruments) and what to change.

## Replaced members

Google Lyria 2, Lyria 3 Clip, and Lyria 3 Pro are deprecated: the catalog names Lyria 4 as their
successor. For a Lyria 3 job that used images, use Lyria 3.5.

## Check the result

Keep checks light: use what the job already returns, then one local look at the file. Run a heavier
check only when the brief depends on that property.

- `ffprobe` the duration against the length asked. A track already inside the limit needs no cut.
- Lyrics: one speech-to-text pass, only when the brief depends on sung words. Use a local tool, or
  `recommend` with capability `audio2txt`. Use speaker labels to check a duet. A single
  near-homophone ("storm" for "stone") may be the transcriber's error: report it for a listen before
  paying for a new song.
- Instrumental: run the same pass. An empty transcript means no words, not no voice: wordless
  singing needs a listen. Transcribers invent short stock words on music, so report a lone "Yeah"
  with its time as a doubt, not as a vocal. A local Whisper invents fewer with conditioning on
  previous text off and the no-speech threshold near 0.5; Scenario's transcription models expose
  neither setting.
- With an image reference and sung words, the transcribed lyrics should name what the image shows.
- Tempo: onset autocorrelation gives a rough figure, only when the brief depends on it. Style,
  singer delivery and mix need a person.

## What you can control and keep consistent

- **Section tags with lyric lines** (`prompt`, [Verse], [Chorus], [Bridge]): order the song and fix
  its words. Tagging who sings each section held a duet's casting in one run on Lyria 3.5.
- **Timestamp ranges** (`prompt`, [0:00 - 0:10]): ask where a section sits. One run on Lyria 3.5 did
  not follow them, so measure and cut (see What the prompt cannot guarantee).
- **Tempo, key, voice, instruments** (`prompt` style brief): steer the sound. Hold the brief word
  for word across a set of cues. Tempo drifted on Lyria 3.5, so measure it.
- **Reference track** (`audio`, Lyria 4): the same instrumental on every run guides a set of tracks
  toward one style.
- **Reference images** (`images`, 1 to 10, Lyria 3.5): score music and lyrics to pictures, each
  image's role stated in the prompt.
- **Same lyrics, new genre** (`prompt`): keep the lyric block unchanged and rewrite only the style
  brief.
- **Kept take** (asset id): no seed exists, so keep the asset of a take you like.

## Related skills

- `scenario-elevenlabs`: when a song must be extended or one of its sections replaced.
- `scenario-ace-step`: when an existing song must be covered or restyled, or part of it repainted.

## Common mistakes

- Looking for a duration, seed, lyrics, or instrumental field: none exists, the prompt carries it.
- Sending `images` to Lyria 4, or `audio` or `outputFormat` to Lyria 3.5: the field does not exist
  there.
- A reference track with a voice in it: refused.
- Expecting the reference track back in a new arrangement: it guides style only. A cover is another
  family's job.
- Trusting a length or a BPM written in the prompt: measure, then cut.
- Rerunning to "fix the chorus": every run is a new song. Keep the take, or move the job to an
  `audio2audio` member that edits.
- Naming an artist to get a sound: describe the ingredients instead.
