---
name: ffmpeg-graph
description: Use when building or changing FFmpeg commands in packages/encode.
---

# ffmpeg-graph

FFmpeg graphs live in `packages/encode/src/domain`. They are pure: they build argv and
`-filter_complex` text, and never run anything. Adapters run ffmpeg through `@reelsmith/platform`
(argv only, no shell).

## Add a step

1. Build every filter with `filter(name, args)` and every chain with `FilterGraphBuilder` from
   `filter-graph.ts`. All escaping lives there. Never concatenate filter text by hand.
2. Write a small domain function that takes the builder and a spec, adds its chain, and returns
   the output pad label. Get labels from `graph.label(prefix)` so they stay unique. Follow
   `buildMusicChain` (`music-chain.ts`) or `buildVideoChain` (`video-chain.ts`).

   ```ts
   import { filter, type FilterGraphBuilder } from './filter-graph.js';

   export function buildGain(graph: FilterGraphBuilder, input: string, gainDb: number): string {
     const out = graph.label('gain');
     graph.chain({
       inputs: [input],
       filters: [filter('volume', { volume: `${String(gainDb)}dB` })],
       outputs: [out],
     });
     return out;
   }
   ```

3. Steps that only add filters to an existing chain return `Filter[]` instead (like
   `frameGridFilters`, `coverFitFilters`, `loudnormPass2`) and the caller spreads them in.
4. Add any new filter or encoder name to `REQUIRED_FILTERS` / `REQUIRED_ENCODERS` in
   `toolchain.ts`, so `checkToolchain` fails early on an ffmpeg build that lacks it.
5. Sizes come from `canvasSize(canvas)` in `@reelsmith/schema`, never from new 1080×1920
   constants (decision 0007).

## Audio presets

- Loudness: −14 LUFS integrated, −1 dBTP. `LOUDNESS_TARGET` in `loudnorm.ts` aims at −1.5 dBTP so
  AAC overshoot still lands at or under −1 dBTP. Two passes: `loudnormPass1` measures the final
  mix, `loudnormPass2` applies one linear gain. Anything new in the mix (SFX, for example) goes in
  before loudness, through `reelAudioGraph` / `buildMix`.
- Ducking: music 10–14 dB under speech, default 12 (`audio.music.duckDb` in
  `packages/schema/src/domain/audio.ts`). `duckParams` in `music-chain.ts` turns it into
  `sidechaincompress` options; `buildMix` wires speech as the sidechain.

## Encoder per OS

- macOS: `h264_videotoolbox` with `-allow_sw 0`, and `aac_at` for audio (`encoder-args.ts`).
- Windows: `h264_mf` (Media Foundation), `h264_nvenc` or `h264_qsv` when the hardware has them,
  `libopenh264` as the fallback.
- Allowed ids are `ENCODER_IDS` in `encoder-args.ts`. Never libx264 or libx265 in the bundle (GPL).

## Tests

- Test graphs as data where you can: assert on the `Filter[]` a function returns (names and args
  with `toEqual`), as `cover-fit.test.ts` does, rather than comparing whole graph strings.
- Compare the built string only for escaping and for how chains join (`filter-graph.test.ts`), or
  where pad wiring is the point; keep those strings short.
- Anything that changes pixels or sound also follows `golden-render` before it merges.
