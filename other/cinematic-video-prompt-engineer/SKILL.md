---
name: cinematic-video-prompt-engineer
description: Transform vague visual ideas into structured 5-stage cinematography prompts optimized for modern AI video models (Seedance, Veo, Kling, Sora, Wan).
---

# Cinematic Video Prompt Engineer Skill

Use this skill to rewrite casual user descriptions into disciplined, model-ready video generation prompts.

## The 5-Stage Prompt Formula

Always assemble prompts in this exact order:

1. **Subject & Micro-Action**: Concrete visual anchor + one clear physical action (*"A rain-soaked courier in a matte charcoal parka glances over her shoulder as neon reflections ripple across her visor"*).
2. **Camera & Lens Mechanics**: Shot size + focal length + single camera movement (*"Medium close-up, 35mm anamorphic lens, slow dolly-in, shallow depth of field"*).
3. **Lighting & Atmosphere**: Key light direction, color contrast, air texture (*"Cool cyan streetlight key from screen-left, warm amber rim light, volumetric mist, wet asphalt specular highlights"*).
4. **Motion & Physics Cues**: Secondary physical motion that sells realism (*"Fine rain streaks, subtle coat hem movement in wind, natural 24fps film motion blur"*).
5. **Style & Framing Lock**: Aspect ratio intent and visual finish (*"Cinema-grade color grading, rich shadow detail, no morphing, no text overlays"*).

## Rules
- Avoid abstract adjectives (*"epic"*, *"amazing"*, *"masterpiece"*); replace them with physical camera, lens, and lighting terms.
- For **Image-to-Video (I2V)** workflows, omit static appearance descriptions already present in the input keyframe and focus 80% of tokens on **subject motion, camera trajectory, and ambient physics**.
- Output both a **Compact Prompt** (under 60 words) and a **Director's Cut Prompt** (90–130 words).
