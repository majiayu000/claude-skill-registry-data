---
name: ppt-multimedia-video-and-mp4-export
description: PowerPoint Video-in-Text, intros, trims, transparent PNGs, MP4, PPSX, and A4 export.
---

# Multimedia, Video-in-Text & MP4 Export

Bespoke Video-in-Text cutout openers, letterbox intros, device loops, transparent PNG logos, **1080p/4K MP4**, `.ppsx`, and A4 exports.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`22` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use & Primitive Mapping (`A2` / `A3`)
- **A2 Visual Focal Device:** `Text/Video-in-Mask` (cinematic Video-in-Text cutouts), `Cutout Z-Overlap`, and `Interactive Zoom Portal` openers built from scratch on a blank canvas.
- **A3 Motion & OOXML Mechanic:** `Audio-Bookmark Loop`, `Split-Crop Curtain`, `Slide-Zoom Hub` auto-advance transitions, Trim Video, `.vtt` captions, or Lordicon GIF menus synthesized via `ooxml_primitives.py`.
- Converting JPG/grouped graphics to transparent PNGs inside PowerPoint, or compressing decks `< 25 MB` for email.

## Core Parameters & Guards
- **Sizes:** `16:9` (`33.87×19.05 cm`) · Full HD (`67.73×38.10 cm`) · `9:16` reels · `Ensure Fit` A4 · encrypted `.pptx` / `.ppsx` / `1080p–4K MP4`.
- **Morph note:** Looping videos **pause briefly during Morph** — reveal them on static cuts or after Morph settles (`morph_group_id` continuity).
- **Script cutouts & accessibility:** Spellcheck and verify RTL cursive ligature continuity *before* `Merge Shapes > Subtract`; add `.vtt` captions (`Playback > Insert Captions`) and Alt Text.
- **Verify:** Full `F5` autoplay/trim test, `.png` logos with zero white box, synced MP4 audio/video, `File > Info > Compress Media` (back up masters first), plus `anti_template_gate.py` + `office/validate.py --strict`.

## Full Reference
- [multimedia-video-and-export-recipes.md](./references/multimedia-video-and-export-recipes.md) — Cutout steps, export matrix, compression & archived skill guide.
