---
name: songsee
description: "Use the local songsee CLI to render audio as spectrograms and multi-panel feature images: mel, chroma, HPSS, self-similarity, loudness, tempogram, MFCC, and spectral flux. Use for visual audio inspection, comparing renders over time, or preparing charts for a vision-capable model; images are not human hearing or a quality verdict."
metadata:
  author: "USEAI"
  version: "1.0.0"
  license: "Apache-2.0"
  source: "https://github.com/steipete/songsee"
  source_commit: "e2a30f7deb7a7974053c210b9d2323e465af8c25"
  upstream_version: "v0.1.5-0.20261219015141-e2a30f7deb7a"
---

# songsee: Audio Feature Visualization

`songsee` is a local MIT-licensed Go CLI by steipete. It renders spectrograms and feature panels as images. This USEAI wrapper adds usage guidance and provenance; it does not modify or bundle the CLI. Native Windows execution was verified during the USEAI import.

## Install or locate it

The prepared local copy is `D:\MusicSkill\.listening-runtime\bin\songsee.exe`. On another machine install Go and the pinned revision, or use the upstream package manager instructions:

```powershell
$env:GOBIN = "D:\MusicSkill\.listening-runtime\bin"
go install github.com/steipete/songsee/cmd/songsee@e2a30f7deb7a7974053c210b9d2323e465af8c25
```

The CLI also needs `ffmpeg` on PATH for formats its built-in decoder does not handle. On this machine FFmpeg is under `D:\FFmpeg\bin`; verify it is available in the agent's PATH before relying on it.

## Run it

```powershell
$songsee = "D:\MusicSkill\.listening-runtime\bin\songsee.exe"
& $songsee "track.mp3" -o "out\spectrogram.png" --viz spectrogram --format png
& $songsee "track.mp3" -o "out\overview.png" --viz spectrogram,mel,chroma,hpss,selfsim,loudness,tempogram,mfcc,flux --format png
& $songsee "track.mp3" -o "out\prime.png" --viz chroma,loudness --style inferno --format png --start 12.5 --duration 8
```

Useful options: `--output`/`-o`, `--format png|jpg`, `--width`, `--height`, `--window`, `--hop`, `--min-freq`, `--max-freq`, `--start`, `--duration`, `--style`, and `--viz`.

Modes: `spectrogram` (time/frequency energy), `mel` (perceptual frequency spacing), `chroma` (12 pitch classes), `hpss` (harmonic/percussive separation), `selfsim` (self-similarity), `loudness` (level over time), `tempogram` (periodicity over time), `mfcc` (low-level timbre coefficients), and `flux` (spectral change). Palettes: `classic`, `magma`, `inferno`, `viridis`, `gray`, `claw`.

Use a new output path for every render. Keep the input, output, and parameters together; include the input's SHA-256 if the chart becomes evidence for a later revision.

## How a text model should use the output

Text-only agents cannot inspect PNG pixels. Only call these charts useful once the image is passed to a vision-capable model or a documented image-description tool; quote that tool's output as an interpretation, not a measurement. If no vision channel exists, use `music-listening` for numeric evidence instead.

Charts can support questions such as “where does high-frequency energy change?”, “is this passage more repetitive?”, or “does the low end remain present during the quiet section?” They do not prove the instrument, key, mood, musician, or production quality. Bright heatmaps are not “better”; normalization and palettes change appearance. A spectrogram does not replace listening, and a self-similarity plot does not prove formal sections.

For reference and output comparison, render both with the same options and aligned time ranges, ideally at equal duration. Report what visually differs with timestamps and ask the user to audition. Never use these images to declare success, similarity, or copyright safety.

## Limits

- No semantic labels, lyric transcription, instrument recognition, or quality score.
- No automatic choice of the “right” visualization; read the mode definitions.
- A result can be affected by decoding, stereo downmix, FFT window/hop, start/duration, palette, and display normalization.
- Headless environments need a working display-independent CLI build; this import verified the native Windows binary.

## Related skills

Use `music-listening` for numeric time-aligned evidence, `audio-to-midi` for note/MusicXML estimates, and `composition-studio` for actual writing, rendering, mixing, mastering, and revision.
