---
name: anime-keyframe-motion-director
description: Design stylized anime and guofeng comic keyframes with Nano Banana 3 / GPT Image 2.6, lock cel-shaded linework, upscale hero panels, and choreograph crisp 2.5D motion without photorealistic drift.
---

# Anime & Guofeng Keyframe Motion Director (二次元/国风动态漫镜头)

Specialize in turning illustrated comic panels or novel chapters into stylized anime motion shots while keeping ink linework, eyes, and color palettes strictly faithful to 2D art direction.

## 1. Execution & Cost Boundary

- **Boundary**: `canvas-confirm`.
- Phase A extracts entities (`opentv_extract_entities`), locks art style/palette presets (`style-guofeng-cyber-comic` or `style-korean-webtoon` + `palette-ink-crimson-gold` or `palette-violet-magenta`), imports any existing comic art via `opentv_import_asset`, and wires the panel -> upscale -> motion DAG via `opentv_batch_build_workflow`.
- **Confirmation Gate**: Summarize panel count, chosen models, and estimated USD cost before invoking `opentv_run_node` or `opentv_run_workflow`.

## 2. Anti-Photorealism & Linework Preservation

1. **Draft Cheap, Final Crisp**: Prototype layout options with `openai/gpt-image-2.5-flare/text-to-image` ($0.003/img) or `qwen-image-3.0/text-to-image` ($0.015/img); produce hero panels with `google/nano-banana-3/text-to-image` ($0.017/img), `google/nano-banana-3/edit`, or `openai/gpt-image-2.6-flare/text-to-image` ($0.020/img).
2. **Pre-Motion Upscale**: For detailed hero close-ups, insert an `atlascloud/image-upscaler` (`mode: 'upscale'`, $0.01/img) node before video generation so ink edges stay sharp.
3. **2.5D Motion Prompting**:
   - Explicitly anchor every video prompt with: `preserve crisp 2D cel-shaded anime ink linework and painterly shading, zero photorealistic morphing`.
   - Focus motion on layered atmospheric dynamics: hair/cloak wind, glowing particles, sakura/rain parallax, subtle `cam-dolly-in-closeup` or `cam-orbit-hero`.
   - Prefer `minimax/h3/image-to-video` ($0.038/s), `minimax/h3-fast/reference-to-video` ($0.044/s), or `alibaba/happywan/image-to-video` ($0.045/s).
4. **A/B Style Take Comparison**: Wire two sibling `video` nodes from the hero panel so the creator can pick the cleaner motion pass via `takeHistory` without losing work.
