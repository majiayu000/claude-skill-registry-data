---
name: ppt-typography-and-font-pairing
description: PowerPoint bespoke A4 editorial typography, pure typographic spreads, monumental stats, LTR/RTL/CJK/Indic pairings, modular scales.
---

# Typography & Font Pairing (`v9.0`)

Bespoke **A4 editorial typography** — pure typographic spreads, **monumental stats (`96–160 pt`)**, **LTR/RTL/CJK/Indic pairings**, modular `pt` scales, and `<a:latin>/<a:ea>/<a:cs>` embedding. *(Animated kinetic titles: `ppt-creative-typography-and-kinetic-text`.)*

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`1` mapped idea):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-typography-and-font-pairing`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## A4 Bespoke Typographic Treatments (Replace Boxed Text Cards)
Use typography itself as the visual centerpiece on non-chart slides instead of stuffing bullets into rounded rectangles:
- **Pure Typographic Spread:** Full-canvas editorial statement + hairline rule + `>= 50%` negative space.
- **Monumental Stat (`96–160 pt`):** Oversized hero number anchored against a crisp 1-line narrative caption.
- **Split-Crop Action Headline** · **Vertical Spine Label** · **Outlined Z-Depth Type** · **Editorial Pull-Quote + Hairline** · **Bilingual Run-Split Caption**.

## Core Rules & Guards
- **2-family ceiling:** Max `1` Display + `1` Body (+ optional Mono); separate hierarchy by scale (`>= 2.0×`) and weight first.
- **QA Toolkit Alignment (`ppt-ooxml-qa-and-template-toolkit`):** Pair expressive Brand DNA display fonts (leaving `~10%` horizontal container slack for headless LibreOffice QA renders, or embedding licensed fonts) with metric-stable body fonts; never flatten creative headlines into bland Arial/Calibri boxes.
- **Tri-slot XML:** Populate `<a:latin>`, `<a:ea>`, and `<a:cs>` — Arabic (`Dubai`/`Cairo`/`IBM Plex Sans Arabic`), CJK (`Noto Sans JP/SC`/`Yu Gothic`), Indic (`Noto Sans Devanagari`).
- **Rhythm:** Leading `1.15–1.35×` Latin (`1.25–1.55×` Arabic/CJK/Indic), `45–75` chars/line, `-0.02em` headlines, `+0.08em` uppercase kickers.
- **Verify:** Clean PDF/PNG reflow check, zero clipped diacritics, `14-word` Action Titles, `office/validate.py --strict`.

## Full Reference
- [font-pairings-and-scales.md](./references/font-pairings-and-scales.md) — 12 pairings, modular scales, spacing, embedding & OOXML helper.
