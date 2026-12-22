---
name: hear-music
description: "Use the locally installed hear-music CLI to inspect audio metadata, render spectrogram or waveform/mel/chroma images, and create a rough JSON tempo, key, onset, chroma, note, and MIDI analysis. Use on Windows for quick first-pass evidence; its monophonic pitch tracker is unreliable on dense mixes and its output is not a trusted score."
metadata:
  author: "USEAI"
  version: "0.2.0"
  license: "Nekyia Labs Source-Available License (non-commercial); see LICENSE"
  source: "https://github.com/nekyialabs/hear-music"
  source_commit: "413f77c5fb462287df6861988b8e1219b06605c0"
---

# hear-music

New USEAI wrapper guidance for Nekyia Labs' local audio-analysis CLI. The upstream English skill exists; this folder records the tested Windows installation and safety boundaries. The upstream LICENSE is copied beside this file: personal, educational, and non-commercial use is allowed; commercial use without a separate license is prohibited.

## Run on this machine

Installed package version `0.2.0`; executable `D:\MusicSkill\.listening-runtime\Scripts\hear-music.exe`. The directory may not be on PATH, so call it explicitly or use the module:

```powershell
$hm = "D:\MusicSkill\.listening-runtime\Scripts\hear-music.exe"
& $hm info "song.mp3"
& $hm analyze "song.mp3" --out-dir "D:\MusicAnalysis\song-hear"
& $hm visualize "song.mp3" --out "D:\MusicAnalysis\song-hear\visual.png"
```

`doctor` may report `ok:false` only because its launcher is not on PATH even when direct invocation works; use the explicit executable. FFmpeg and ffprobe are available under `D:\FFmpeg\bin` in the tested environment.

Commands: `info` reads metadata/streams; `analyze` writes normalized WAV, spectrogram PNG, rough MIDI, and `analysis.json`; `visualize` writes waveform/mel/chroma PNGs; `spectrogram` uses FFmpeg; `midi-json` turns a MIDI file into events. Use a new output directory and never point it at source code or an input folder.

## How to interpret the result

- `tempo_bpm` is an estimate. If `tempo_estimated` is false, do not report the fallback value as detected tempo.
- `key` is Krumhansl-Schmuckler chroma matching, not ground truth; the score is not a calibrated probability. Treat values near the threshold as uncertain. For a pure sine, the tool still returned a confident-looking key estimate; ignore such outputs when the signal is tonally insufficient.
- `notes` and MIDI come from an autocorrelation-based monophonic tracker. They are a rough first-pass for a single voice, whistle, or simple melody. Dense chords, drums, vocals over a band, distortion, and reverberation cause misses and octave errors. Do not call this a faithful transcription.
- Spectrograms and feature images require a vision-capable model or explicit image-description step. A text-only agent cannot see them. A bright chart is not evidence of quality.
- The CLI's `analyze` JSON exposes tempo/key/onset/note estimates only. It does not identify instruments, mood, genre, lyrics, or recording quality. Its fallback tempo must not be copied as a detection.

Never write “I listened” or “the song feels…” from this output. Report exact tool outputs as estimates and ask the user to audition.

## Related skills

Use `music-listening` for stricter measured-versus-estimated reporting, `songsee` for more visualization modes when a vision channel exists, `audio-to-midi` for a separate polyphonic/piano transcription attempt, and `composition-studio` for actual composing and rendering. `galdr` offers a different timed-proxy perspective.
