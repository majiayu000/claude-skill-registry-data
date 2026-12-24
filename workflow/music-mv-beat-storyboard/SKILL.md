---
name: music-mv-beat-storyboard
description: Structure a music video around BPM and verse/chorus/drop sections, generate or import the master track, wire beat-aligned visual shots and optional lip-sync vocal cuts, and assemble via FFmpeg after confirmation.
---

# Music MV Beat Storyboard & Audio-Visual Cut (音乐 MV 节拍分镜)

Design and build a rhythmic music video workflow where every visual cut locks to musical phrasing (Intro -> Verse -> Pre-Chorus -> Drop/Chorus -> Outro).

## 1. Execution & Cost Boundary

- **Boundary**: `full-pipeline-confirm`.
- Phase A imports an existing song file (`opentv_import_asset` + `opentv_inspect_media` to read exact track duration) OR plans a music generation node (`minimax/music-3.0` `$0.018/track` or `elevenlabs/music-v2.5/text-to-music` `$0.025/track`), builds the beat-aligned visual DAG via `opentv_batch_build_workflow`, and verifies `sum(shot.durationSec)` against the target segment length.
- **Confirmation Gate**: Present the BPM/section beat map, model stack, and total USD estimate; wait for explicit approval before invoking `opentv_run_node` or `opentv_run_workflow`.

## 2. Musical Structure to Visual Pacing Rules

1. **Lock Color & Mood Arc**:
   - Verse: Contained framing (`50mm` medium/close-up, `rhythm-slow-tension`, restrained palette).
   - Pre-Chorus: Rising tension (`cam-dolly-in-closeup`, faster environmental motion, lighting pulse).
   - Chorus / Drop: Kinetic release (`cam-orbit-hero`, `cam-crane-reveal`, vibrant rim lights, `minimax/h3-max-turbo/image-to-video` or `alibaba/happywan/image-to-video`).
2. **Vocal Performance Lip-Sync (Optional)**:
   - For chorus singing shots, wire the singer keyframe video + vocal audio stem into `veed/lipsync` (`mode: 'lipsync'`, `$0.013`) or `sync/lipsync-v3` (`$0.22` flagship close-up).
3. **Beat-Synced Stitch Assembly**:
   - Keep music track as `audioTrackKind: 'bgm'` (or primary music stem) and align lyrics as optional `.srt` captions via `opentv_stitch_video`.
   - Always check final duration and audio/video sync with `opentv_inspect_media`.
