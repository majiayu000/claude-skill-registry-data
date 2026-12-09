---
name: 3d-previs-camera-director
description: Plan 3D pre-visualization camera blocking, focal lengths, aspect ratio masks, and camera trajectory keyframes to output deterministic framing guides for AI video generation.
---

# 3D Previs Camera Director Skill

Use this skill to translate a scene description into concrete 3D spatial blocking and camera telemetry.

## Spatial Blocking Output Format

For each shot, output a structured JSON or Markdown block specifying:

- **Stage Coordinates**: Subject position `(x, y, z)` and facing yaw in degrees.
- **Camera Start & End Keyframes**:
  - `start`: `{ pos: [x, y, z], lookAt: [x, y, z], fovMm: 35 }`
  - `end`: `{ pos: [x, y, z], lookAt: [x, y, z], fovMm: 35 }`
  - `interpolation`: `catmull-rom` | `linear` | `ease-in-out`
- **Framing Mask**: `16:9` (cinema/web), `9:16` (vertical drama), or `2.39:1` (anamorphic scope).
- **Translated Cinematography Prompt**: Convert the 3D trajectory into natural language camera direction ready for first-frame / last-frame I2V synthesis.

## Lens Selection Cheat Sheet
- **24mm**: Architectural scale, claustrophobic proximity, dynamic handheld energy.
- **35mm**: Classic narrative storytelling, balanced foreground/background context.
- **50mm**: Natural human perspective, dialogue medium shots.
- **85mm**: Emotional close-ups, strong background compression and bokeh separation.
