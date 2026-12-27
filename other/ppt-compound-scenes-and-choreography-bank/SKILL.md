---
name: ppt-compound-scenes-and-choreography-bank
description: Orchestrates 20 bespoke compound motion mechanics, A1-A6 blueprint synthesis from 830 ideas, ooxml_primitives.py builds, On-Click Radial Bloom, 3D depth, and anti-template gates.
---

# ppt-compound-scenes-and-choreography-bank *(v9.0 — Skill #29)*

Master choreography skill pairing **20 multi-mechanic compound transitions**, **A1–A6 Idea-DNA synthesis** from the 830-idea bank, **native `<p:timing>` On-Click Radial Bloom & Waterfalls**, **3-Layer Parallax**, **Infinite Zoom**, **3D depth**, and **stage delivery hooks** — built from scratch via `ooxml_primitives.py` (`scene_composer.py` is **deprecated / reference-only**).

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets as a project builder, never stamp repeated `add_chrome()` header/pill/footer frames, and never repeat a card/column skeleton across slides or projects. Every new deck starts from a blank 16:9 (`13.333" × 7.5"`) canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## 5-Step Bespoke Choreography Workflow
1. **Synthesize Verified Ideas First:** Run `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<q>" --slides <N> --mode <live|preread|kiosk> [--rtl] [--exclude-history]` to draw **2–3 distinct ideas/slide** across `>=4` categories from all 830 ideas.
2. **Author & Validate `blueprint.json`:** Assign unique `(A1, A2)` primitive pairs, explicit `content_metaphor`, `unswappable_rationale`, and `morph_group_id` for intentional multi-frame Morph pairs; pass `python scripts/pptx_toolkit/blueprint_gate.py blueprint.json` before coding.
3. **Chain Compound Mechanics From Scratch (`ooxml_primitives.py`, `2–4` Per Climax):** Compose **Morph** (`byObject`) + **3-Layer Differential Parallax (`1.0× / 1.6× / 2.2×`)** + **On-Click Radial Bloom from Behind Center Circle (`<p:timing>` Zoom + Motion Path)** + **SCQA Gray+1-Accent & MECE Bridges** + **Infinite Zoom Portals** + **Split-Curtain Doors** + **3D Bevels/Flips** directly on a blank canvas.
4. **Enforce Arabic RTL & OOXML Safety:** Use ONLY `<p159:morph option="byObject"/>` or `byWord` with `<mc:Fallback><p:fade/></mc:Fallback>` — **NEVER `byChar`** on cursive Arabic/Persian/Urdu/Indic text! Mirror coordinates right-to-left (`x_rtl = W - x - w`), keep `!!` Morph names pure ASCII, and forbid Arabic Presentation Forms (`U+FB50–U+FDFF`, `U+FE70–U+FEFF`).
5. **Pair Visuals with Stage Craft:** Match every hero reveal with a **5-Second Silence Hook**, scannable `3–5` word Speaker Notes cues, and `<N> + Enter` backup Q&A jumps.

## Core Guardrails (`v9.0`)
- **Hard Anti-Template & Slop Gate (`anti_template_gate.py` + `office/validate.py --strict`):** Enforces Spatial Jaccard `< 0.55` on unrelated slides, max `1` uniform N-card grid per deck, Bento `max_area/min_area >= 1.8`, zero stamped `add_chrome()` headers/footers, polarity variety, and cross-project history uniqueness.
- **On-Click Radial Emergence Law:** Peripheral elements around a central circle MUST be built as `<p:grpSp>` behind the front hub circle with canonical `<p:timing>` Zoom (`presetID="23"`) + Motion Path (`presetID="51"`, `decel="85000"`) so each click blooms 1 item out from inside the circle.
- **Complete Sequence Traversal Law:** Traverse **every** sibling in `!!orbit_`, `!!lens_`, `!!tab_`, `!!drawer_`, `!!acc_`, or `!!card_` Morph families (grouped under `morph_group_id` in `blueprint.json`).
- **BiDi & Chart Axes:** Split mixed Latin/codes to `lang="en-US"` runs; use **` · `** / **` — `** instead of `(...)` in Arabic chart `<c:cat>` labels; **zero `byChar` Morph** on cursive RTL.
- **Parametric Financial Storytelling:** When unit prices are TBD, define symbolic variables (`R, N, K, H, C_tr, C_log, α, F, p`), governing equations, a worked example & `R × N` sensitivity grid.
- Never group (`Ctrl+G`) a 2D picture onto a 3D `.glb`; keep entrances `0.45–1.50 s`; validate with `anti_template_gate.py` + `office/validate.py --strict` + `brand_dna.py --audit-pptx --strict`.

## References
- [compound-transitions-and-scene-recipes.md](./references/compound-transitions-and-scene-recipes.md) — 20 compound transitions, A1–A6 bespoke choreography patterns & 12 delivery playbooks.
- [COMPOUND_SCENES_AND_MOTION_ATLAS.md](../../docs/guides/COMPOUND_SCENES_AND_MOTION_ATLAS.md) — Full 5-section flagship atlas.
