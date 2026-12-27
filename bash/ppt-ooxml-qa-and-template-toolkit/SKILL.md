---
name: ppt-ooxml-qa-and-template-toolkit
description: Executable PowerPoint OOXML QA, blank-canvas bespoke builders, ooxml_primitives.py, blueprint_gate.py, anti_template_gate.py, apply_theme.js, XSD and RTL-Morph validator.
---

# PowerPoint OOXML QA & Bespoke Build Toolkit (`v9.0`)

Cross-platform executable toolchain in [`scripts/pptx_toolkit/`](../../scripts/pptx_toolkit/) covering **blank-canvas bespoke creation**, **anti-template enforcement**, **XSD/RTL/Morph QA**, and **user-supplied legacy file surgery**.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, never stamp repeated `add_chrome()` header/pill/footer frames, and never repeat a card/column skeleton across slides or projects. Every new deck starts from a blank 16:9 (`13.333" × 7.5"`) canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`.

## Route by Task
- **Create (new bespoke deck — DEFAULT):** Run `idea_bank.py --synthesize` → validate `blueprint.json` with `blueprint_gate.py` → build from a **bare 16:9 blank canvas** (`python-pptx` `Presentation()` Blank layout + `ooxml_primitives.py`, OR PptxGenJS `LAYOUT_WIDE` with `pres.theme` + `SchemeColor` + zero pre-baked content placeholders) → run `apply_theme.js` to inject the 12-slot Brand DNA theme.
- **Edit (ONLY user-supplied existing `.pptx`/`.potx`/`.pptm`/`.ppsx` or intentional `!!` Morph continuity frames):** `unpack.py` → `add_slide.py` / `clean.py` → edit `slideN.xml` via `xml_compat`/minidom → `pack.py` (never bash `zip -XrDy`). **NEVER** use `unpack.py`/`add_slide.py` to clone a starter template for a new project!
- **QA (required — `v9.0`):**
  1. `blueprint_gate.py blueprint.json` (pre-build: unique `(A1, A2)`, valid 830-bank IDs across `>=4` categories, `content_metaphor`, `unswappable_rationale`, history check).
  2. `slide_text.py out.pptx --check-placeholders` (fails on `xxx`, `lorem`, `TODO`, `[insert`, layout boilerplate).
  3. `anti_template_gate.py out.pptx --blueprint blueprint.json [--allow-edit-existing] [--record-history]` (layout Spatial Jaccard `< 0.55`, uniform N-card/rounded-rect slop, stamped `add_chrome()` headers, polarity stagnation, cross-project history, zero-template-cloning, visual modality variety).
  4. `office/validate.py out.pptx [--original src.pptx] --strict -v` (XSD, charts, `<p:timing>`, tags, themes, **RTL/Morph**, **Complete Sequence Traversal**, **Chart BiDi Parentheses**, and integrated anti-template checks).
  5. `brand_dna.py --audit-pptx out.pptx [--brand-dna brand_dna.json] --strict` + `thumbnail.py out.pptx <deck>-thumbs`.

## Non-Negotiable Guards
- **Default canvas:** `LAYOUT_16x9` is `10"×5.625"` (not `13.3"`; use `LAYOUT_WIDE` for `13.333"×7.5"`).
- **Hex & charts:** 6-digit hex only (no `#`, no 8-digit alpha); `outEnd` on stacked bars corrupts PowerPoint; combo secondary axes require both `valAxes` and `catAxes`.
- **RTL & Morph:** Never emit `byChar` Morph on cursive RTL (`U+0600–U+06FF`) or pre-shaped Presentation Forms (`U+FB50–U+FEFF`).
- **Typography & anti-slop:** Respect `ppt-typography-and-font-pairing` Brand DNA fonts (`Inter`, `IBM Plex`, `Dubai`, `Cairo`, `Noto`, `Cambria`, `Segoe UI` — never force Arial/Calibri/Times New Roman when Brand DNA specifies editorial fonts; embed or allow `~10%` LibreOffice metric slack). Ban title accent underlines, decorative edge bars, and stamped chrome.

## Full Reference
- [ooxml-qa-pptxgenjs-and-template-engineering.md](./references/ooxml-qa-pptxgenjs-and-template-engineering.md) — `v9.0` toolchain, PptxGenJS footguns, legacy file XML surgery, font reliability, and Windows/Linux CLI recipes.
