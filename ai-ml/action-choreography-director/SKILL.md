---
name: action-choreography-director
description: Choreograph spatially coherent fight, martial arts, and chase sequences on OpenTV using start/end keyframe pairs, FLUX 3 First-Last Frame or HappyWan I2V, Video Extend, and punchy SFX cues.
---

# Action Choreography & First-Last Frame Director (动作调度与首尾帧编排)

Build readable, physically grounded combat, pursuit, and stunt sequences without morphing limbs or broken screen geography.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm`.
- Build and wire the choreography DAG (start/end keyframe `image` nodes -> `first-last-frame` or `image-to-video` `video` nodes -> optional `video-extend` -> `sfx` `audio` nodes -> `editor`), report the exact per-shot model & USD estimate, and **wait for user confirmation** before executing `opentv_run_node` or `opentv_run_workflow`.

## 2. Choreography & Continuity Rules

1. **Preserve Screen Geography (180-Degree Axis)**: Keep Fighter A moving left-to-right and Fighter B right-to-left across consecutive cuts unless a clear camera orbit transition bridges the axis.
2. **Three-Beat Action Grammar**:
   - **Anticipation (0–1s)**: Weight shift, weapon draw, foot plant.
   - **Impact (1–3.5s)**: Clean vector strike, spark/debris reaction, crisp motion blur (`rhythm-action-impact`).
   - **Follow-Through (3.5–5s)**: Recoil, dust settling, eye-line lock for the next cut.
3. **First-Last Frame Bridging**:
   - For high-precision combat transitions, wire two `image` nodes (Start Pose + End Pose) into one `video` node with `mode: 'first-last-frame'` (`targetHandle: 'end_frame'` on the 2nd edge), using `alibaba/happywan/image-to-video` ($0.045/s) or `black-forest-labs/flux-3/first-last-frame-to-video` ($0.17/req).
   - For continuous 8–10s combo sequences, chain `alibaba/happywan/video-extend` (`mode: 'extend'`).
4. **Impact Foley Layer**:
   - Pair every strike shot with an `audio` node (`audioTrackKind: 'sfx'`, `elevenlabs/sfx-v3/text-to-sound-effects`) describing crisp metallic clangs, fabric whooshes, or footsteps.

## 3. Recommended OpenTV Graph Layout

- `col 0`: Beat breakdown `script` node + character turnaround reference `image`.
- `col 1`: Paired Start/End keyframe `image` nodes (`google/nano-banana-3/edit` wired from character ref).
- `col 2`: Action `video` nodes (`alibaba/happywan/image-to-video`, `sand-ai/magi-2/image-to-video`, or `black-forest-labs/flux-3/first-last-frame-to-video`).
- `col 3`: Foley `audio` nodes (`elevenlabs/sfx-v3/text-to-sound-effects`) + `editor` stitch node.
