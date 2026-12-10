---
name: elevenlabs-sound-director
description: >-
  Generate ElevenLabs narration with word-level timestamps, trim robotic dead air,
  synthesize tactile sound effects (whooshes, pops, clicks, thuds, pencil, paper),
  protect speech clarity from SFX masking, and master audio to -14 LUFS. Use when
  voicing, pacing, syncing captions/cuts, or sound-designing an animated video.
---

# ElevenLabs Sound Director

Turn written narration and beat cues into tight, tactile broadcast-ready audio (`voice.wav`, `words.json`, `master_audio.wav`) via the shared scripts in `../kinetic-story-director/scripts/`.

## Voice & Pacing Standards

1. **ElevenLabs `with-timestamps` First:**
   - Uses `ELEVENLABS_API_KEY` from environment or `.env` (never print or commit keys).
   - Requests `mp3_44100_128` so free and paid ElevenLabs tiers both work, converts to `48kHz` WAV, and caches raw JSON in `.cache/` so re-tuning pauses costs **0 extra credits**.
   - Recommended voice settings for explainers: `stability: 0.38-0.46`, `similarity_boost: 0.78`, `style: 0.28-0.40` (expressive without drifting).
2. **Kill Dead Air Automatically (or Import ElevenLabs Web Exports):**
   - Default `--max-pause-ms 240` (`180` for high-energy shorts) trims long pauses with 10ms crossfades and shifts `words.json` sample-accurately (`--no-trim` keeps raw pacing).
   - If the user already downloaded an `.mp3`/`.wav` from the ElevenLabs web UI, pass `--input-audio "<file>"` to extract `faster-whisper` word timestamps reconciled against `beats.json`.
   - Zero-key prototype testing is supported via `--fallback-tts`, clearly flagged in `out/costs.json`.

## Tactile Sound Design Rules

Run `sfx_studio.py` after `plan_and_audit.py`:
```bash
python "<PATH_TO_DIRECTOR>/scripts/sfx_studio.py" "<project_dir>"
```

- **Transition Foley:** Pair `whip_pan` / `zoom_through` with `whoosh`, `paper_tear` with `paper`, `sketch-notebook` reveals with `pencil`, `spatial-3d` snaps with `click`, `flash_cut` impacts with `thud`, and payoffs with `chime`.
- **Anti-Masking Guard:** Never let crisp UI `pop` or `click` transients bury a stressed spoken word; `sfx_studio.py` checks `words.json` overlap and automatically ducks conflicting transients.
- **Loudness Standard:** Final `master_audio.wav` is normalized via FFmpeg `loudnorm=I=-14:TP=-1.0:LRA=7`, with the ambient bed sidechain-ducked under voice.
