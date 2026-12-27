---
name: ppt-mobile-tablet-and-web-decks
description: Touch-friendly PowerPoint decks for iOS, Android, iPad, and PowerPoint.new web.
---

# Mobile, Tablet & Web-Browser Decks

Smooth, bespoke blank-canvas touch-first decks across **iOS**, **Android**, **iPad**, and **`PowerPoint.new`** web browsers — zero cloud templates.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` or cloud templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`5` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use
- Authoring or presenting bespoke blank-canvas touch-first decks on phones/tablets, browser fallback when older desktop Office blocks add-ins, or Canva mobile spin wheels.
- Cross-platform pill toggles (`Line + Wipe + 0.5 s delay`) and touch-safe **A1/A3** primitives (`Interlocking Drawer/Spine`, `On-Click Trigger Drawer/Quiz`, `Slide-Zoom Hub`) working reliably on Android, iPad, and Desktop.

## Touch, RTL & Font Guards
- **Blank-canvas default:** Start on a `Blank` 16:9 canvas with Brand DNA tokens only — never start from mobile/cloud templates.
- **Tap targets:** Invisible hit-boxes **`>= 44–48 pt` (`1.5+ cm`)** with zero coordinate drift across slides.
- **NO `Mouse Over` anywhere** in touch-targeted decks — **`Mouse Click` only!**
- **RTL tablet rail:** Place persistent icon bar on the **RIGHT edge** for thumb reach.
- **Safe fonts only:** `Segoe UI`, `Aptos`, `Arial`, `Calibri`, `Noto Sans`, `Dubai` (or embed via desktop — avoid `Hanson`, `Avenir Next`, `Futura Condensed`).
- **Verify:** Uniform subtle top-row transitions, safe fonts, mobile Presenter View Speaker Notes legibility, plus `anti_template_gate.py` + `office/validate.py --strict`.

## Full Reference
- [mobile-tablet-and-web-recipes.md](./references/mobile-tablet-and-web-recipes.md) — Device matrix, pill toggles, browser fallback & archived skill guide.
