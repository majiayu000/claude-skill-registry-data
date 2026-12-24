---
name: character-casting-turnaround
description: Extract recurring cast from a script, lock distinctive appearances and TTS voices, build Character Turnaround Sheet nodes with Nano Banana 3 / Seedream 5.0, and wire canvas consistencyLock before generating any shots.
---

# Character Casting & Turnaround Consistency (角色选角与三视图一致性)

Prevent character face, wardrobe, and voice drift across multi-shot AI dramas and motion comics by establishing canonical casting sheets and `consistencyLock` first.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm`.
- Phase A extracts entities (`opentv_extract_entities`), imports any user-supplied actor photos (`opentv_import_asset`), creates turnaround `image` nodes (`role: 'character'`), and wires them to downstream shot slots or a dedicated `角色定妆` canvas tab (`opentv_create_canvas`).
- **Pause before running image generation**: Report the cast roster, assigned voices, image model (`google/nano-banana-3/text-to-image` `$0.017/img` or `bytedance/seedream-v5.0-flash/text-to-image` `$0.025/img`), and total cost. Wait for explicit confirmation before calling `opentv_run_node`.

## 2. Casting & Visual Anchor Rules

1. **Distinct Silhouette & Wardrobe Hooks**: Give every lead 3 unmistakable visual invariants (hair silhouette, signature garment color/material, one memorable prop/scar/accessory) so image-to-image and Ref2V models never confuse characters.
2. **Turnaround Sheet Specification**:
   - Use neutral studio backdrop (`clean light gray cyclorama studio background, even softbox lighting, no dramatic color cast`).
   - Request three aligned full-body views (`front view, 3/4 side view, back view, plus neutral expression portrait inset`) in `16:9` or `4:3` ratio.
   - If the user provides an existing photo/drawing, import it via `opentv_import_asset` and wire it into `google/nano-banana-3/edit` (`mode: 'image-to-image'`).
3. **Voice Casting Map**:
   - Assign distinct OpenTV TTS voices (`Zephyr`, `Puck`, `Kore`, `Fenrir`) with `google/gemini-2.5-flash-tts` or `alibaba/qwen-audio-3.1-tts-flash/text-to-speech` so every character sounds consistent across episodes.
4. **Canvas Consistency Lock**:
   - Register extracted character IDs and shared `stylePrompt` in `canvas.consistencyLock` (`locked: true`), and prepare `minimax/h3-fast/reference-to-video` or `alibaba/happywan/reference-to-video` nodes for hero dialogue shots.

## 3. Deliverable Checklist

- Structured Casting Sheet (Name, Age/Archetype, Visual Invariants, Wardrobe, Voice ID, Turnaround Prompt).
- Wired turnaround `image` node IDs + optional `atlascloud/image-upscaler` nodes in `idle` state ready for user approval.
