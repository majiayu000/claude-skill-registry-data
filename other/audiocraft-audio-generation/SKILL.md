---
name: audiocraft-audio-generation
description: Generate music or sound-effect ideas with Meta AudioCraft models such as MusicGen and AudioGen. Use when a video needs a locally generated score, musical bed, or sound design draft.
---

# AudioCraft Audio Generation

AudioCraft models can help create original music and sound-effect drafts, but model availability, hardware needs, and usage rights vary. Check current repository and model-card terms before use.

## Workflow

1. Ask for the intended mood, duration, instrumentation, energy, loop/end behavior, and whether vocals are allowed. Confirm the user wants generated audio rather than licensed stock.
2. Inspect the installed Python/PyTorch environment, hardware, and official model availability. Follow the current AudioCraft setup instructions; do not install an unpinned stack into an unrelated project.
3. Generate short candidates first. Use clear prompts describing style, tempo, instruments, arrangement, and sound texture; do not prompt for imitation of a living artist or an existing copyrighted track.
4. Listen to candidates and check for artifacts, clipped starts/ends, unintended vocals, and musical structure. Regenerate or edit rather than presenting an unchecked sample as final.
5. Trim, loop, fade, and mix the selected audio to the picture with `audio-mixing`. Keep the original generated file and document the model and license.
6. Check peak level, loudness, duration, and sync before delivery.

Do not assume that open model weights mean unrestricted commercial use. Verify the specific model, checkpoint, and output-use terms.

Official project: [facebookresearch/audiocraft](https://github.com/facebookresearch/audiocraft).
