---
name: game-pv-trailer-builder
description: Combine real gameplay captures with AI cinematic cutaways, character title cards, hype narration, SFX, and epic BGM into a 16:9 or 9:16 game PV trailer DAG on OpenTV with confirmation before spending credits.
---

# Game Gameplay & Concept PV Trailer Builder (游戏实机联动 PV 预告片)

Blend real gameplay footage or character art supplied by the studio with AI-generated world-building cutaways, dynamic combat transitions, voiceover, and sound design to assemble a release-ready game PV.

## 1. Execution & Cost Boundary

- **Boundary**: `full-pipeline-confirm`.
- Phase A imports real gameplay clips, splash art, or logos via `opentv_import_asset`, inspects gameplay clip duration/resolution with `opentv_inspect_media`, and constructs the interleaved PV timeline DAG via `opentv_batch_build_workflow`.
- **Confirmation Gate**: Report which clips are real imported footage (zero AI spend) vs which cutaway/VO/BGM nodes invoke paid models, with total estimated USD cost. Wait for approval before calling `opentv_run_workflow` or `opentv_run_node`.

## 2. 30-Second Game PV Beat Architecture

1. **World Hook (0–5s)**: Atmospheric establishing cutaway (`cam-crane-reveal`, `openai/gpt-image-2.6-sunburst/text-to-image` -> `sand-ai/magi-2/image-to-video` or `alibaba/happywan/image-to-video`) + ominous voiceover (`google/gemini-3.1-flash-tts`).
2. **Hero Character Reveal (5–10s)**: Imported splash art wired to `google/nano-banana-3/edit` or `minimax/h3-fast/reference-to-video` (`cam-orbit-hero`).
3. **Gameplay Montage Intercut (10–22s)**: Interleave real imported gameplay clips (`opentv_import_asset`, zero morphing!) with 1–2 short AI transition/impact cutaways (`rhythm-action-impact`) + punchy `elevenlabs/sfx-v3/text-to-sound-effects`.
4. **Boss Climax & Title Slate (22–30s)**: High-contrast boss silhouette + clean title lockup card (`openai/gpt-image-2.6-flare/text-to-image`) + epic `minimax/music-3.0` (`audioTrackKind: 'bgm'`) climax.

## 3. Delivery & Verification

- Match `aspectRatio` across all nodes (`16:9` for Steam/YouTube/Bilibili PV, `9:16` for mobile UA ads).
- Run `opentv_inspect_media` on every clip and assemble via `opentv_stitch_video` with timed `subtitlesSrt` for trailer narration.
