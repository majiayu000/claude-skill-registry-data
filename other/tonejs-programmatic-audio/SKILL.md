---
name: tonejs-programmatic-audio
description: Compose synchronized browser-based music, synthesizer parts, and sound effects with Tone.js. Use when an existing JavaScript or TypeScript video project needs generated audio tied to a timeline or interaction.
---

# Tone.js Programmatic Audio

Tone.js is a Web Audio framework for synthesis and scheduling, not a finished audio workstation. Use the project's existing JavaScript stack and export or record audio through a tested browser pipeline.

## Workflow

1. Inspect the project, Tone.js version, audio context, and render/capture pipeline. Check the current API docs before adding or upgrading dependencies.
2. Define tempo, meter, key, duration, sound palette, and synchronization points with the video timeline.
3. Schedule musical events on the transport or an explicit offline-render timeline. Avoid scheduling against arbitrary wall-clock time if the audio must sync reproducibly to video frames.
4. Use a small motif first. Preview on speakers/headphones and check note timing, clipping, unwanted tails, and browser autoplay restrictions.
5. Export or capture the audio using the supported pipeline, then align it to the video. If the project cannot render reproducibly, create a WAV in a dedicated audio tool and use `audio-mixing`.
6. Verify sample rate, channel count, loudness, and duration; check synchronization in the final video.

## Audio design

- Keep levels conservative while layering oscillators, effects, and samples; reserve headroom for narration and the final mix.
- Use licensed audio samples only, and document their source.
- Do not treat browser playback as proof that the final export is correctly synchronized.

Official documentation: [Tone.js](https://tonejs.github.io/).
