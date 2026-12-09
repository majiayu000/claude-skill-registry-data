---
name: ffmpeg-local-video-assembly
description: Assemble, trim, normalize, and mux AI-generated video clips locally using FFmpeg following a strict Probe -> Normalize -> Concat -> Verify loop.
---

# FFmpeg Local Video Assembly Skill

Use this skill when combining multiple AI-generated shots, PNG previs sequences, and audio tracks into a single verified MP4 (locally via CLI or in-browser `@ffmpeg/ffmpeg`).

## The 4-Step Safe Pipeline

1. **Probe First**: Inspect resolution, FPS, pixel format, and audio stream presence (`ffprobe`) before running any concat command.
2. **Even-Dimension Normalization**: `libx264` + `yuv420p` fails on odd pixel dimensions. Always normalize with:
   ```bash
   -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2,fps=24,format=yuv420p"
   ```
3. **Concat & Audio Muxing**:
   - Use `-f concat -safe 0 -i list.txt` when all clips share identical codec/fps/size; otherwise normalize via `filter_complex` concat.
   - Normalize audio loudness (`loudnorm=I=-16:TP=-1.5:LRA=11`) and apply short 0.15s fades to avoid click artifacts at cut points.
4. **Verify Output**: Confirm non-zero file size, expected duration, `yuv420p` playback compatibility (QuickTime/iOS/Web), and `faststart` moov atom (`-movflags +faststart`).

## PNG Previs Sequence to MP4
```bash
ffmpeg -framerate 24 -i frame-%06d.png \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2,format=yuv420p" \
  -c:v libx264 -preset medium -crf 20 -movflags +faststart previs.mp4
```
