---
name: commerce-ugc-15s-ad
description: Build a conversion-focused 15-second vertical 9:16 commerce/UGC ad pipeline on OpenTV (3s pain hook -> product macro -> lip-sync presenter -> CTA card + FFmpeg SRT cut) with budget confirmation before generation.
---

# 15s Commerce & UGC Performance Ad (15秒买量带货与口播成片)

Produce punchy `9:16` 15-second product/UGC performance ads combining real product imagery, presenter lip-sync, upbeat voiceover, and subtitle-safe conversion framing.

## 1. Execution & Cost Boundary

- **Boundary**: `full-pipeline-confirm`.
- Phase A imports user product photos (`opentv_import_asset`) if provided, lays out the 4-beat 15s DAG via `opentv_batch_build_workflow`, preserves exact brand/SKU claims without inventing unverified specs, and prints an itemized budget (`~$0.15–$0.30 / 15s ad`).
- **Confirmation Gate**: Pause after wiring nodes and wait for explicit approval before calling `opentv_run_workflow`, `opentv_run_node`, or `opentv_stitch_video` unless auto-run was requested.

## 2. 4-Beat 15-Second Conversion Structure

| Beat | Duration | Visual & OpenTV Model | Audio & Copy Role |
| --- | --- | --- | --- |
| Beat 1 · Pain Hook | `3s` | Relatable frustration close-up (`google/nano-banana-3/text-to-image` -> `minimax/h3-developer/image-to-video`, `$0.015/s`) | Punchy question hook (`rhythm-hook-3s`) |
| Beat 2 · Hero Product Reveal | `4s` | Imported product photo -> `google/nano-banana-3/edit` -> `minimax/h3-fast/reference-to-video` (`$0.044/s`) | Key differentiator + crisp SFX hit (`elevenlabs/sfx-v3/text-to-sound-effects`) |
| Beat 3 · Presenter Lip-Sync | `5s` | Talking-head clip + TTS audio (`alibaba/qwen-audio-3.1-tts-flash/text-to-speech`, `$0.003/req`) -> `veed/lipsync` (`mode: 'lipsync'`, `$0.013`) | Authentic UGC testimonial line |
| Beat 4 · CTA End Card | `3s` | Clean studio composition (`openai/gpt-image-2.6-flare/text-to-image` -> `minimax/h3-max-turbo/image-to-video`) | Offer reminder + clean bottom safe zone for SRT & CTA |

## 3. Compliance & Stitch Checklist

- Never fabricate discounts, medical claims, or unprovided product specifications.
- Wire `voiceover` (`audioTrackKind: 'voiceover'`), upbeat `bgm` (`minimax/music-3.0`, auto-ducked at `0.25`), and `sfx` into the `editor` node, then verify final `1080x1920` MP4 via `opentv_inspect_media` and `opentv_stitch_video` with `subtitlesSrt`.
