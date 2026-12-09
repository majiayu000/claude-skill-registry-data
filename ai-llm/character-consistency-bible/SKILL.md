---
name: character-consistency-bible
description: Create a locked Character Consistency Bible with facial anchors, wardrobe specs, lighting notes, and turnaround reference prompts to prevent face drift across multi-shot AI videos.
---

# Character Consistency Bible Skill

Use this skill before generating any multi-shot short drama or brand film so characters stay visually identical across scenes.

## Deliverables to Generate per Character

1. **Identity Anchor Block (Reusable Prompt Token)**
   - Fixed age range, facial structure, hairstyle, skin tone, and distinguishing marks (kept word-for-word identical in every shot prompt).
2. **Wardrobe & Material Spec**
   - Exact garment silhouette, fabric texture (*matte wool*, *brushed nylon*, *weathered leather*), and accent colors that resist AI hallucination.
3. **Turnaround Reference Sheet Prompt (T2I)**
   - Generate a 3-view character turnaround prompt (`front view, three-quarter view, side profile, neutral studio lighting, solid dark grey backdrop`) suitable for face-box cropping and I2V reference conditioning.
4. **Expression & Lighting Matrix**
   - 3 canonical lighting variants (*daylight neutral*, *high-contrast night noir*, *warm interior*) so the character's face remains recognizable under extreme color grading.

## Anti-Drift Guidelines
- Keep character accessories simple and high-contrast; avoid intricate text or logos on clothing.
- When pairing with a browser-side face detector (e.g., MediaPipe), crop the canonical face reference with 25% headroom padding.
