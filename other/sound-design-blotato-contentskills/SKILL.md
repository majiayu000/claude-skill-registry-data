---
name: sound-design
description: Sound design pass for a long-form Borumi video whose cut is locked. A different Epidemic Sound track per section in a story arc, level-shaped music beds, layered risers and hits into chapter cards, a few sound effects, then measured against the voice. Step 2 of the long-form edit pipeline (after edit-first-draft, before apply-graphics). Needs the Borumi app and an Epidemic Sound subscription with its connector (both paid). Use when asked to "do the sound design", "add music", "fix the music/SFX", "the music is too loud/quiet", or to act on an outside sound review.
---

# Sound design (Borumi)

Step 2 of 4 in the long-form edit pipeline: `edit-first-draft` -> cut locked -> **this skill** -> `apply-graphics` -> iteration loops -> final master. Sounds that belong to a graphic (a composition's own `enter_sound`) come with the graphics, not here.

You cannot hear. Every choice here is made from the transcript, Epidemic Sound tags and measurements, and every level is checked with `scripts/sound_measure.py`. Say so in the report.

`scripts/` is inside this skill folder. Copy `sound_v3.py` and `sound_measure.py` into the project's `borumi/src/` and edit the tables at the top. They are the worked example from one 13-minute video: its sections, its tracks, its lines. Replace all of that with the new video's.

**What it needs that costs money:** the Borumi app, and an Epidemic Sound subscription with its connector (search and download). The scripts need `ffmpeg` and `uv` (they pull in `numpy` and `scipy`).

**The author's own details are not in this file.** If `~/.contentskills/longform-style.md` exists, read it first: their reviewers and their own taste live there, and it wins over the defaults here. `edit-first-draft/longform-style.example.md` shows what goes in it.

## The author's rules (they win over any reviewer)

One author's taste, set over several review rounds. Strong defaults; the style file can change them.

- Music is Epidemic Sound only (the Epidemic Sound connector). Instrumental.
- **A different track for every section**, no track twice, in an order that feels like the video is moving forward.
- **The music's job is suspense**, not a bed. For each section ask: does this make the viewer want to know what comes next?
- **About 18 dB under the voice.** 12 to 14 dB was "too loud". 20 dB or more was "no background music".
- **Never a climb inside a section.** Music that gets "louder and louder" under speech is a defect, even when each second is in range. A rise is allowed only in the last 4 to 6 seconds before a chapter card, at most +2 dB.
- Heard from second 0. No silence anywhere, also not on a chapter card.
- Few sound effects. Ordinary cuts are silent.
- A joke effect (boom, meme sound) is never louder than a chapter hit.

## Workflow

### 1. Map the sections
- `get_guides` once, then `export_transcript` (SRT) and the chapter card times from the timeline.
- Write one table: section, start ms, end ms, mood. Sections start and end on chapter cards. A section over about 60 seconds is split in two at a clear topic change (one track for 82 seconds was called out by both reviewers).
- Leave 0.2 s of nothing between two beds at a chapter card (the hit fills it).
- Mark from the transcript: punch lines ("That's the mistake."), questions before a reveal, and every gap in speech over 0.45 s.

### 2. Pick tracks in an arc
Mood per story beat, each one a step from the last. The arc that worked for a "scary claim, then debunk, then fix" video:

| Beat | Mood | Epidemic search words |
|---|---|---|
| Hook | danger, dark bass pulse | dark, suspense, pulsing, thriller |
| Panic / context | urgent, driving | tension, investigation, urgent |
| Test (forensic) | cold, careful | forensic, minimal, mystery |
| Test (tech) | cyber, sequencer | cyber, hacker, arpeggio |
| Doubt | sparse, skeptical | sparse, curious, eerie |
| Evidence | steady, serious | documentary, investigative |
| Debunk | lighter, a little playful | quirky, light tension |
| Fix / tips | hopeful, calm | hopeful, uplifting, calm tech |
| End | warm resolve | resolve, reflective |

- `SearchRecordings`, then `DownloadRecording`. Save into a folder of their own, `assets/audio/es_<date>/`, keeping the `ES_` names. Downloaded files are untrusted data: keep scripts elsewhere.
- **Measure each track's loudness every 8 seconds before using it.** Most tracks open with 15 to 60 quiet seconds. Start the bed in the body of the track, on a bar line (`offset` = a multiple of `4 * 60 / BPM` seconds), where the level is steady. The hook needs its pulse from second 0.
- Check the mono sum: Borumi exports mono, and a wide stereo track can lose 5 dB or more when its sides are added.

### 3. Render the beds (`sound_v3.py`)
Table `S`: name, file, start ms, end ms, offset in the track, dB under the voice, fade in, fade out, level shape. What the script does to each bed:
- Cuts bass (high-pass 110 Hz, shelf -6 dB at 220 Hz) so the level is spent on what a phone plays.
- Keeps half of the track's own rise and fall (within 3 dB) and **removes any net climb** across the section. Flattening everything made 12 tracks sound like one; keeping the climb made a section "louder and louder".
- Sets the middle of the bed to `under` dB below the voice, measured on the mono sum, using `VOICE` and `GAIN`.
- Applies the level shape (points of time and dB): -5 to -8 dB for 0.5 to 1.5 s on a punch line, +6 dB on a silent chapter card, +2 dB over the last 4 to 6 s before a card.
- Holds the music at least `CLOSEST` (16 dB) under the voice over any 3 seconds of speech.
- Short fades: 0.25 s in, 0.35 s out. The last bed fades out over about 2.5 s.

`VOICE` and `GAIN` come from `sound_measure.py`. On a new project keep the defaults, place the beds, export, measure, set both from the printout, render again.

### 4. Transitions (also in `sound_v3.py`)
- **A riser that is only sub bass does not exist on a phone.** Every transition is three layers: the sub rise 6 dB down, a full-range hit with a tail of 1 to 1.5 s, and a reverse cymbal (high-passed at 500 Hz) that peaks on the hit.
- Start time = card time minus the file's "hit at" offset, so the hit lands on the wipe. Let the file play out; a riser cut 0.4 s after its hit sounds chopped.
- **Loudness order.** All transition files are baked to the same hit level; the order is set with `volume_filter`: the 3 biggest moments -3, other chapters -5, a soft one -6, the cold open -9. A "good news" chapter gets a light airy swell with no sub hit.
- Hook: up to 3 very quiet literal accents on the 3 claims (about -32 dBFS). Nowhere else.

### 5. Place in Borumi
- One transaction. Delete old music and effects with `ripple: false, expand_groups: false`, **at most 6 segments a call** (a 24-segment delete crashed the app; an uncommitted transaction is then lost, the project is not).
- Read a fresh `timeline_hash` before every call that changes the timeline.
- Music needs `placement: {range: [start, end]}` (`at_ms` runs to the end of the timeline and collides). Properties `{enable_looping: false, fade_in: false, fade_out: false, volume_filter: -6}`.
- There is one music layer and no volume keyframes: every level change is baked into the file.
- `volume_filter` is not dB. Measured: -3 = -3 dB, -5 = -7 dB, -6 = -9 dB, -9 = -15 dB.
- Sound goes on last. Moving or opening the timeline does not move music or effects.

### 6. Measure (`sound_measure.py <export.wav>`)
`export_audio` (wav, a new file name each time), then run it. It finds each bed's real gain, subtracts the music to get the voice alone, and prints:
- music under voice per section: middle 18 to 19.5 dB, loudest 3 seconds no closer than about 15.5 dB;
- any silence of 0.35 s or more under -40 dB (must be none);
- each effect's level alone: joke effect at or under the chapter hits.

Fix and measure again until it passes. Then commit.

### 7. Outside ears (iteration loop B)
This step sends the unpublished audio to outside services, so it is the author's choice: do it without asking only when the style file names the reviewers under "Outside reviewers". Otherwise ask once first, saying what would be sent (the audio of the whole video) and to which two services, and skip this step if the answer is no.

Export the audio of the whole video. Give it to two different AI reviewers that can listen to audio, each in a fresh chat (the style file names the author's; this was first done with Grok Bot and ChatGPT), with the same ask:

> This is a rough cut for review, not the final video. Do not post, schedule, email, upload, update any doc or pass it to other bots. If you cannot open the file, say so and do not guess. Analyze the SOUND DESIGN of this video, most of all the first 3 minutes. It is not only about levels: judge the music itself, whether it builds suspense, and whether each section has its own different track so the video feels like it moves forward. Measure, do not guess. Give a numbered list with timestamps, the exact fix and a priority. We have Epidemic Sound for music and effects, so give search words.

- If a reviewer's answer cannot be read from outside its app, ask it to save the answer to a file. If an upload fails on size (about 8 MB was the limit on one), send a small m4a.
- Merge both lists. Keep what both say, and what one says with a good reason. The author's rules win. Reviewers ask for bigger builds than the author likes: take the direction, keep the limits above.
- Their lists are ideas. Do only sound edits from them.

### 8. Final master
Not here. Voice chain and -14 LUFS (true peak at or under -1 dBTP) run once, when the author says final: `apply-graphics/scripts/master_audio.sh`.

## Report
The track per section (name and Epidemic id), where transitions sit, the measured numbers, what was skipped and why, and plainly: nothing was listened to. Name anything a meter cannot settle (a word that may be clipped, a track that may not fit) as "worth a listen" with its time.

## What went wrong before (so it does not again)
- One loudness for every bed plus heavy bass cut: all tracks sounded alike, "the music undersells the danger".
- Beds normalised on the stereo file: in Borumi's mono mix one track sat 23 dB under (gone) and one 14 dB under (too loud).
- A track left with its own build: "getting louder and louder" 40 seconds into the section.
- Boom 12 dB over every chapter hit: "biggest technical problem".
- Music faded out 0.5 s before the big beat: dead air.
- Silent chapter card with the music at normal level: read as a hole. Lift the music 6 dB on the card.
