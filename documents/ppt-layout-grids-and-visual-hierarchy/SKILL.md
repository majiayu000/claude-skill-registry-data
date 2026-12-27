---
name: ppt-layout-grids-and-visual-hierarchy
description: PowerPoint bespoke A1 spatial topologies, 12-column grid math, anti-card-grid guards, whitespace ratios, RTL eye-tracking, optical alignment.
---

# Layout Grids & Visual Hierarchy (`v9.0`)

Bespoke **A1 spatial composition**, precision **12-column / `1.5 cm` grid math**, **`>= 35–40%` whitespace**, RTL-mirrored eye-tracking, and optical alignment — **zero repetitive card templates**.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`2` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --skill ppt-layout-grids-and-visual-hierarchy`

## Zero-Template Mandate (`v9.0`)
Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## A1 Bespoke Spatial Topologies (Use Instead of Default Card Grids)
Select a distinct content-born **A1 topology** per slide (minimum `>= 5` distinct A1 topologies per 8 slides; never share `(A1, A2)` on unrelated slides):
- **Asymmetric Editorial Split** (`30/70`, `62/38`, Golden Ratio `1:1.618`) · **Full-Bleed Cutout** · **Diagonal Tension** · **Broken-Grid Collage** · **Architectural Band** · **Monumental Centerpiece** · **Radial / Orbital Field** · **Exploded Isometric Z-Stack** · **Off-Canvas Panoramic Strip** · **Macro-Zoom Editorial Spread** · **Interlocking Drawer / Spine** · **Multi-Plane Parallax Stage**.

## Core Rules & Anti-Template Guards
- **Ban uniform card-grid slop & stamped chrome:** Cap uniform N-card/N-column rows at **`<= 1` per entire deck** (enforced by `anti_template_gate.py` Gate 2). NEVER stamp identical `add_chrome()` header/footer/badge wrappers onto every slide — vary canvas edge treatment, header placement, and breathing room by slide role.
- **Asymmetric Bento only:** If a Bento layout is used, enforce true visual hierarchy with **`max_area / min_area >= 1.8`** (never equal-sized rounded boxes).
- **Grid math as invisible scaffolding:** `16:9` (`33.867 × 19.05 cm`), `1.5 cm` (`0.59"`) margin, `0.5 cm` gutter → `2.114 cm` × 12 cols; align typography, hairlines, and imagery directly on the grid **without** wrapping plain content in rounded-rectangle boxes.
- **Whitespace & 5-lever hierarchy:** Protect **`>= 35–40%`** empty canvas, **`<= 1`** message, **`<= 60`** prose words; drive hierarchy via Size (`>= 2.0×`), Weight, Contrast, Proximity (Gestalt), and Isolation.
- **Logo geometry & RTL mirror:** Read `brand_dna.json -> geometry_hints` (`sharp_architectural` `0–2 pt`, `balanced_corporate` `6 pt`, `organic_rounded` `12–16 pt`). Flip F/Z reading paths right→left for Arabic/Hebrew; keep clocks/logos unmirrored.
- **Verify:** `blueprint_gate.py` → `anti_template_gate.py` (pairwise spatial Jaccard `< 0.55`) → optical check & 10-pt Clutter Audit.

## Full Reference
- [grids-whitespace-and-alignment.md](./references/grids-whitespace-and-alignment.md) — Grid math, proportion systems, hierarchy levers, RTL F/Z & 10-pt audit.
