---
name: ppt-creative-typography-and-kinetic-text
description: "PowerPoint bespoke A4/A3 kinetic typography: Split-Crop, neon, glitch, typewriter, Cyber Swivel, masked title reveals."
---

# Creative Typography & Kinetic Text (`v9.0`)

Bespoke **A4 (Typography Treatment) + A3 (Motion & OOXML Mechanic)** broadcast-grade titles: Split-Crop Curtain reveals, Neon Glow, Arcade Flicker, Fill+Outline Glitch, Typewriter, Cyber `Swivel`, and kinetic masked openers — synthesized per slide from scratch.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`18` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-creative-typography-and-kinetic-text`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use (A4 + A3 Kinetic Synthesis)
- Hero covers, chapter dividers, and video intros where **bespoke typographic sculpture** replaces generic boxed titles.
- Masked entrances, Split-Crop line reveals, overlapped Z-depth letters, pencil-scribble draws, circular 3D globe text, and kerning choreography built via `<p:timing>` / `!!` Morph in `ooxml_primitives.py`.

## Core Parameters & CRITICAL Script Guard
- **LTR non-cursive only:** Typewriter **`0.03 s`** · Cyber `Swivel` (`10%` delay) · `byChar` Morph are safe on Latin/Cyrillic/Greek.
- **CRITICAL — Arabic/Persian/Urdu & Indic/Thai:** **NEVER** apply `Animate text: By letter` or `Morph: Characters` (`byChar`) — splits connected ligatures! Use `By word`, `All at once`, Masked `Fly In`, or `Wipe` (`From Right` RTL / `From Left` LTR).
- **CJK:** Populate `<a:ea>`, `1.35–1.55×` line spacing, skip extreme `20 pt` tracking.
- **Verify:** Spellcheck *before* `Merge Shapes`/`Paste as Picture` (keep hidden editable backup), zero mask `Shape Outline`, `Start: With Previous` on dual layers, `office/validate.py --strict` + `Shift+F5`.

## Full Reference
- [kinetic-text-and-typography-recipes.md](./references/kinetic-text-and-typography-recipes.md) — All effects, font pairings & archived skill guide.
