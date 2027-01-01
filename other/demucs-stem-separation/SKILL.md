---
name: demucs-stem-separation
description: Separate vocals and accompaniment or music stems with Demucs for remixing, cleanup, and video post-production. Use when a user needs an isolated vocal, instrumental, drums, bass, or other stem from an authorized audio source.
---

# Demucs Stem Separation

Separation is an estimate, not a clean multitrack recovery. Artifacts and bleed are normal; always audition the stems before editing with them.

## Workflow

1. Confirm the user owns or is authorized to process the source recording. Keep the original unchanged.
2. Check the Python environment, installed Demucs version, model availability, and GPU/device support. Follow the official install notes for that environment.
3. Start with the default four-stem model on a short representative excerpt:

   ```bash
   python -m demucs --two-stems=vocals input.wav
   ```

   Check `python -m demucs --help` for current options and output paths. Omit `--two-stems` when separate drums, bass, vocals, and accompaniment stems are needed.
4. Listen to the isolated and residual tracks, especially transients, sibilants, reverb, and stereo ambience. If the result is unsuitable, try a supported model or use a different source rather than hiding artifacts with extreme processing.
5. Align and mix approved stems with `audio-mixing`; keep gain staging consistent and avoid clipping.
6. Export a separate result and check loudness, peaks, duration, and sync with the video.

Demucs and its model checkpoints may have distinct license terms. Check the applicable license before redistribution or commercial use.

Official project: [facebookresearch/demucs](https://github.com/facebookresearch/demucs).
