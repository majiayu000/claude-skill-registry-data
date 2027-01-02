---
name: suno-music
description: "Use when generating a song on suno.com or locally for free."
version: 1.0.0
author: OpenAmer
license: MIT
tags: [music, suno, audio, lyrics, ffmpeg, mastering]
platforms: [linux, macos, windows]
triggers:
  - generate a song
  - suno
  - make music
  - background music
  - song for a video
  - render a track
---

# Suno music: browser path + zero-cost local renderer

## 0. Decision gate

- Vocals, or "must sound like a real record", and a Suno account exists ->
  Suno (sec. 3). The free plan grants no commercial rights.
- Instrumental bed for video, promo or monetisation, fully ownable ->
  oa_studio (sec. 4a). Verified here, zero cost, no licence question.
- Music out of our own session history, experimental -> sinfonia (sec. 4b).

## 1. Suno facts, measured 2026-12-25 on suno.com/pricing

Read from the live pricing table, not from memory:

- Plans: Free, Pro, Premier, Platinum.
- Free plan: model `v6-mini` only; commercial rights NOT included;
  4 concurrent generations in a shared queue; NO editing at all
  (not even crop/fade); no stem extraction; upload <= 8 min; no Voices,
  no Add vocals, no Add instrumental, no Inspire, no Custom Models.
- Paid plans: models v6 / v6.1 / v6-wild / v6.1-wild, commercial rights
  included, editing + stems + voices + up to 30 min upload.
- Subscription credits never carry over day to day or month to month.
- The daily free-credit number did not render in the table at capture
  time. Read it inside the app (Settings -> Credits). Never quote a
  remembered credit number as fact.

## 2. Login is a human step, not an agent step

Measured: `https://suno.com/create` redirects to `/sign-in`. Offerings:
Google, Apple, Discord, Facebook, Microsoft, or a phone OTP form.

Rules:
- Never create an account, never complete a login, never solve a captcha,
  never buy a plan on the user's behalf. Ask the user to log in once in the
  profile browser, then continue.
- Verify the login yourself before claiming it: navigate to `/create` and
  require the composer (prompt box + Create button) in the snapshot. A
  signed-out visit silently shows the marketing page instead.
- Suno is a JS app: only browser tools see the composer. curl and
  web_extract return an empty shell.

## 3. Browser flow (the only interface - there is no free API)

1. `browser_navigate https://suno.com/create`, snapshot.
2. Enable Custom mode (separate Style and Lyrics boxes).
3. Style box: Genre + Mood + Era + Instruments + Vocal persona +
   Production + dynamic arc. No artist names, no trademarks.
4. Lyrics box: bracketed structure tags
   `[Intro] [Verse] [Pre-Chorus] [Chorus] [Bridge] [Outro]` plus
   performance tags `[Whispered] [Belted] [Female Vocals]`.
5. Exclude Styles: what you must not hear (e.g. "lo-fi, spoken word").
6. Generate; expect several takes per keeper. Extend promising ones and
   restate the genre when extending, or the style drifts.
7. Download from Library as MP3/WAV (stems only on paid plans).

Lyric and prompt craft lives in the builtin skill
`songwriting-and-ai-music` - load it, do not duplicate it here.

## 4. Local renderers (zero cost)

Both ship with the repo: `scripts/oa_studio.py`,
`tests/scripts/test_oa_studio.py`.

### 4a. oa_studio - the production engine (primary path)

`$OPENAMER_HOME/openamer-agent/scripts/oa_studio.py`
numpy + scipy only, no GPU, no key, no network. Arranges, mixes and masters a
full instrumental track from a seed: drums, bass, keys, pad, lead, chorus,
sidechain, reverb sends, EQ, LUFS mastering.

```bash
PY="$HOME/AppData/Local/openamer-laptop/venv/Scripts/python.exe"
cd "$OPENAMER_HOME/openamer-agent/scripts"
env -u PYTHONPATH "$PY" oa_studio.py   --out "$OPENAMER_HOME/media/track.wav"   --genre lofi --bars 32 --root A --mode minor --seed 11 --mp3
```

- Genres: lofi, cinematic, house, pop, ballad. Modes: major, minor, dorian,
  mixolydian, lydian. `--lufs` = master target (default -14, streaming norm).
  `--bpm` overrides genre tempo. `--bars` sets length (32 bars lofi = 100 s).
- Same seed + same args = same WAV. Change `--seed` for a new take.

Signal chain inside the engine, in order: per-instrument wavetable/FM voices
-> 5 buses (drums, bass, keys, pad, lead) -> measured gain staging per bus
(LUFS) -> bass sidechained to every kick, pad low-cut, pad chorus -> reverb
only on the music send (never on kick/bass) -> ping-pong delay -> master EQ
(mud dip 380 Hz, low shelf, air shelves 9 k/12 k) -> M/S widen -> exciter ->
compressor -> BS.1770 LUFS loop to target -> -1 dBFS ceiling.

Measured renders on this laptop (2026-12-25, 44100 Hz stereo, 16-bit):
- lofi, 32 bars, A minor, seed 11: 99.7 s, 96 melody notes, -14.0 LUFS,
  peak -3.1 dBFS, bus levels drums -12 / bass -17 / music -14 LUFS.
- cinematic, 24 bars, D minor, seed 23: 81.2 s, 64 notes, -14.0 LUFS.
- house, 24 bars, D minor, seed 23: 47.7 s, 62 notes, -14.0 LUFS.
- Artifact check: 0 samples above 12x RMS first-difference (no clicks),
  L/R correlation 0.44-0.68 (wide but mono-safe).
- ffmpeg cross-check of the engine's LUFS number: -13.7 vs -14.0 engine = 0.3 LU
  agreement (44100 vs 48000 coefficient table).

### 4b. sinfonia - session-history symphony (secondary)

`$OPENAMER_HOME/openamer-agent/scripts/sinfonia.py`
Pure Python, no GPU, no key. Composes deterministic instrumental music from
the real session DB: each session becomes a movement, message tokens drive
melody and rhythm, tool errors become dissonances that resolve to the tonic.

Use native `C:/...` paths. MSYS-style `/c/Users/...` passed into Python gets
mangled into `C:\c\Users\...` and dies with FileNotFoundError.

```bash
PY="$HOME/AppData/Local/openamer-laptop/venv/Scripts/python.exe"
env -u PYTHONPATH "$PY" \
  "$OPENAMER_HOME/openamer-agent/scripts/sinfonia.py" \
  --db  "$OPENAMER_HOME/state.db" \
  --out "$OPENAMER_HOME/media/track" \
  --sessions 8 --tempo 84 --tonic 55
ffmpeg -y -i track.wav \
  -af "aformat=channel_layouts=stereo,extrastereo=m=1.35" \
  -codec:a libmp3lame -b:a 160k track.mp3
```

Measured runs: `--sessions 8 --tempo 84 --tonic 55` -> 83.0 s, 119 events,
WAV 3.66 MB. `--sessions 4 --tempo 96` -> 46.4 s, 77 events.
Output is 22050 Hz source; libmp3lame caps at 160 kbps at that rate, so a
higher `-b:a` is silently clamped.

## 5. Verification - always, before claiming a track exists

```bash
ffprobe -v error -show_entries format=duration,size \
  -show_entries stream=sample_rate,channels,bit_rate \
  -of default=nw=1 track.mp3
ffmpeg -hide_banner -i track.wav -af volumedetect -f null - 2>&1 \
  | grep -E "mean_volume|max_volume"
```

- `mean_volume` / `max_volume` must not be `-inf` (that is digital silence).
- Optional structure proof: `ffmpeg -i track.wav -lavfi
  "showspectrumpic=s=1200x600:legend=1" -frames:v 1 spec.png` - harmonic
  bands with rhythmic gaps mean music; a flat smeared field means noise.

## 6. Blocked: the community skill clawhub/ai-music-video

`openamer skills install clawhub/ai-music-video` on this install returns
BLOCKED: "community source + dangerous verdict, 37 findings"
(`os.system`, `subprocess`, `os.environ` in its own tests). `--force` does
not override a dangerous verdict. Do not retry and do not weaken the guard;
build the pipeline from this skill instead.

## 7. Pitfalls

- `web_search` fails with "ddgs is not installed" even after installing
  ddgs into `$OPENAMER_HOME/venv` - the tool runs in the agent process, not
  that venv. Research via browser instead.
- `web_extract` is DuckDuckGo-backed here and cannot extract any URL.
- Never report a Suno song as created from a plan you cannot see in the
  library; the free plan hides editing and stems, so "remixed it" is a
  paid-only claim.

## 8. Deliverable shape

Track + one line of evidence:

```
<abs path to mp3> - <duration>s, <channels>ch, <bit_rate> kbps, mean <x> dB
```

## 9. Honest comparison: oa_studio vs Suno

"Better than Suno" is not a measured claim and must never be made. What is
measured or directly observable:

- Vocals and realism: Suno wins clearly. It is a large generative model.
  oa_studio has no vocals at all and its instruments are synthesized
  approximations (piano-ish, strings-ish), no sampled articulations.
- Licensing: oa_studio wins outright - every sample comes from our own code,
  commercial use unencumbered. Suno's free plan explicitly excludes
  commercial rights.
- Control and repeatability: oa_studio wins. Same seed and args reproduce the
  same WAV byte for byte; every chord, gain, EQ and sidechain value is
  inspectable and patchable. Suno gives a prompt box and variance.
- Finish: oa_studio masters itself to a measured LUFS target with per-bus gain
  staging. Suno output still needs mastering for video use.
- Cost and speed: oa_studio 0 EUR and ~5-15 s of CPU for 60-100 s of audio
  here; Suno costs money for usable tiers and queues.

Rule: use oa_studio when a track must be owned, repeatable and instrumental.
Use Suno when a human voice or a "real record" texture is the point. State the
limitation out loud instead of implying parity.
