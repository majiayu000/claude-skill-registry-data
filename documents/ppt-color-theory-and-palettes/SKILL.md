---
name: ppt-color-theory-and-palettes
description: PowerPoint Brand DNA 60-30-10 color balance, intentional canvas polarity shifts, WCAG contrast, colorblind-safe palettes, 12-slot themes.
---

# Color Theory & Accessible Palettes (`v9.0`)

Blank-canvas **Brand DNA** color architecture, **60-30-10 balance**, **intentional canvas polarity shifts**, **WCAG 2.2 AA/AAA contrast**, colorblind-safe charts, and 12-slot theme XML.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`4` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-color-theory-and-palettes`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## When to Use
- Extracting Hex Brand DNA from logos via [`scripts/pptx_toolkit/brand_dna.py`](../../scripts/pptx_toolkit/brand_dna.py) (`--out-theme theme.json --out-dna brand_dna.json`) and injecting 12-slot tokens onto a blank canvas via `ooxml_primitives.py` / `apply_theme.js`.
- Choreographing **A6 Surface & Lighting Layers** across a deck so slides never stagnate on one monotonous tint.
- Making charts, status indicators, and heatmaps safe for colorblind and grayscale viewers.

## Core Rules & Guards
- **Ban monochromatic canvas stagnation:** Never paint every slide with the same flat `#F8FAF8` / `#FFFFFF` tint + identical colored header pills. Deliberately vary **A6 canvas polarity & surface worlds** across chapters (Editorial Matte Light + `>= 40%` air, Deep Brand Dark Climax, High-Contrast Monochrome + 1 Focal Accent, Full-Bleed Photo Scrim) while staying 100% inside Brand DNA tokens.
- **60-30-10 balance:** `60%` breathing canvas, `30%` structural tone, `10%` focal accent — no dark-navy neon slop.
- **WCAG 2.2:** Body `>= 4.5:1` AA (`>= 7:1` AAA), large/UI `>= 3.0:1`; test buttons vs. canvas *and* `#FFFFFF` ink.
- **Colorblind safety:** Never red/green alone — pair Okabe-Ito or Blue/Orange ramps with icons, dashes, or direct labels.
- **Theme locks:** Derive hue-tinted surfaces (`4%`/`8%`/`14%`) and lock `dk1/lt1/dk2/lt2/accent1..6/hlink/folHlink` — zero rogue stock Office blue/orange (`4472C4`/`ED7D31`/`5B9BD5`).
- **Verify:** `brand_dna.py --audit-pptx deck.pptx --brand-dna brand_dna.json --strict`, `anti_template_gate.py`, luminance audit & `View > Grayscale`.

## Full Reference
- [color-palettes-and-wcag.md](./references/color-palettes-and-wcag.md) — 10 verified palettes, harmonies, WCAG math, Okabe-Ito, extraction & XML.
