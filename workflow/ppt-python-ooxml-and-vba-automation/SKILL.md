---
name: ppt-python-ooxml-and-vba-automation
description: >-
  Automates PowerPoint generation, batch styling, and export using python-pptx,
  custom OOXML XML manipulation (native Morph transitions, 3D camera/bevel XML,
  .glb Content_Types), native Arabic RTL shaping (rtl="1", lang="ar-SA", a:cs
  complex-script fonts), PowerPoint VBA macros (Alt+F11), PptxGenJS quick
  patterns, and canonical GitHub AI Agent-Skill architecture patterns. Use when
  building data-driven .pptx files in code, automating recurring slide decks,
  patching Morph/3D XML, or authoring PowerPoint automation skills.
---

# PowerPoint Python, OOXML & VBA Automation

Generate standardized, bilingual (**Arabic RTL + English**), **Morph-enabled**, and **3D-styled** `.pptx` presentations reliably—using **VBA macros** for zero-Python office workflows or **`python-pptx` + `lxml` OOXML patching** for production automation pipelines.

## When to Use This Skill
- Generating high-volume, data-driven decks programmatically from CSV, JSON, or APIs via **`python-pptx`**.
- Injecting native **`<p159:morph>`** transitions, **`!!` object-matching names**, or **3D camera/bevel XML** (`<a:scene3d>`, `<a:sp3d>`) that high-level libraries lack.
- Formatting crisp **Arabic RTL** text in code (`rtl="1"`, `algn="r"`, `lang="ar-SA"`, `<a:cs typeface="Dubai"/>`) without corrupting Unicode order.
- Running zero-Python **VBA macros** (`Alt + F11`) for automated slide creation, batch brand styling, or batch PNG/PDF export.
- Designing reusable PowerPoint **AI Agent Skills** grounded in verified GitHub ecosystem patterns (`anthropics/skills/pptx`, `hugohe3/ppt-master`, `scanny/python-pptx`, `gitbrent/PptxGenJS`).

## Progressive Disclosure Reference
- [python-pptx, OOXML Morph/3D, Arabic RTL, VBA & GitHub Skill Patterns](./references/python-pptx-ooxml-vba.md) — Production Python helpers, OOXML XML snippets, VBA batch styling/export macros, `PptxGenJS` gotchas, headless verification loop, and verified GitHub/Microsoft URLs.

## Universal Language & Script Execution
Generate locale-correct `.pptx` files in **any language and script worldwide** using native OOXML standards—never string reversal or baked glyph hacks:
- **BCP-47 Language & Tri-Slot Fonts:** Set accurate `lang` attributes on every text run (e.g., `en-US`, `fr-FR`, `de-DE`, `es-ES`, `ru-RU`, `hi-IN`, `ja-JP`, `zh-CN`, `ko-KR`, `ar-SA`, `he-IL`) and populate all three OOXML font slots explicitly: `<a:latin typeface="..."/>` (Latin/Cyrillic/Greek), `<a:ea typeface="..."/>` (CJK East Asian), and `<a:cs typeface="..."/>` (Complex Script RTL/Indic/Thai).
- **Native RTL & Layout Mirroring:** Apply `<a:pPr rtl="1" algn="r"/>` on RTL paragraphs, drive horizontal placement/column mirroring from one explicit `is_rtl` layout flag, and never manually reverse strings (`text[::-1]`) or run pre-shapers. Use `option="byObject"` or `byWord` (never `byChar`) when injecting `<p159:morph>` on cursive scripts.
- **UTF-8, Locale Formatting & ASCII IDs:** Force explicit `encoding="utf-8"` on all JSON/CSV/XML I/O, format dates/currencies/decimals with explicit locale rules (e.g., `Babel` / `Intl`—never rely on machine OS defaults), and keep `!!` Morph matching keys and VBA symbol names in pure ASCII (`!!card_01`, `Btn_Next`) so automation runs identically on every OS locale.

## Mandatory Interactive Discovery Interview (Ask Before Building)
Before writing any generation script, OOXML patcher, or VBA macro, run a concise **single-round discovery interview** (max 6 questions, in the user's language) with recommended defaults:

| # | Question | Recommended Default |
| :--- | :--- | :--- |
| 1 | **Automation runtime?** (`python-pptx` + `lxml`, `PptxGenJS` Node/TS, zero-Python PowerPoint VBA macro, raw OOXML patcher, or reusable `SKILL.md` package) | `python-pptx` + `lxml` on widescreen `13.333" × 7.5"` |
| 2 | **Inputs, template & volume?** (CSV/JSON/API schema, branded `template.pptx` Slide Master available vs. scratch build, slide count / batch volume) | Branded `template.pptx` if supplied; otherwise clean modular widescreen master |
| 3 | **Visual aesthetic & brand tokens?** (editorial light studio, corporate grid, bold minimal, exact hex palette, logo/footer lockup, chart/table style) | Editorial light studio palette with 1 brand accent + crisp hierarchy |
| 4 | **Motion, Morph & 3D OOXML specs?** (static slides, `<mc:AlternateContent><p159:morph option="byObject"/>`, `!!` names, `advTm` timings, `<a:scene3d>` / `<a:sp3d>` depth) | Static unless motion requested; wrap any Morph tag with `<p:fade/>` fallback |
| 5 | **Target language(s), BCP-47 locale & fonts?** (language(s), `is_rtl` mirroring, `<a:latin>`/`<a:ea>`/`<a:cs>` font stack, date/currency/number formatting) | Match user's prompt locale with explicit UTF-8 + tri-slot OOXML fonts |
| 6 | **Verification & delivery constraints?** (Windows PowerPoint COM PNG render vs. Linux LibreOffice + `pdftoppm`, macro-stripped `.pptx`, CI automation, max file size) | ZIP/XML check + full PNG visual render (PowerPoint COM preferred for RTL/CJK/3D) |

- **Fast-Track Rule:** If the user says **`"use recommended defaults"`** (or supplies a complete technical spec upfront), begin coding directly after echoing your chosen defaults in 3 lines.
- **Pre-Build Confirmation Brief:** Summarize the runtime, input/template contract, OOXML Morph/3D features, BCP-47/font configuration, and verification method before generating code or `.pptx` artifacts.

## Automation Method Selector
| Need | Best Tool | Key Advantage |
| :--- | :--- | :--- |
| Zero-Python office automation / batch export | **PowerPoint VBA** (`Alt + F11`) | Runs natively inside desktop PowerPoint; full access to live shapes & exports |
| Data-driven backend / CI deck generation | **`python-pptx` + `lxml`** | Template-first Slide Master inheritance, native editable charts, OOXML patching |
| Serverless / Node / React web `.pptx` export | **`PptxGenJS`** (`LAYOUT_WIDE`) | Runs directly in browser or Node.js/TypeScript |
| Custom Morph / 3D / Complex Script XML | **`lxml` OOXML Patching** | Unlocks `<p159:morph>`, `<a:scene3d>`, `<a:sp3d>`, and `<a:cs>` tags |
| Reusable agent automation playbook | **GitHub `SKILL.md` Pattern** | Progressive disclosure (`SKILL.md` + `references/` + `scripts/` + `templates/`) |

## Verification Loop (Mandatory Before Shipping)
1. **Structural ZIP/OOXML Audit:** Verify the output opens cleanly as a ZIP archive, check slide XML count, and confirm expected `<p159:morph>` tags.
2. **Render to PNG:** Use Windows **PowerPoint COM** inside `try/finally` (exact native fonts, Arabic BiDi, 3D rendering) or **LibreOffice + `pdftoppm`** on Linux/CI.
3. **Visual Inspection:** Inspect rendered PNGs for text overflow, clipped Arabic diacritics, font fallbacks, low contrast, and overlapping cards. XML validity alone *never* catches layout bugs.

## Craft & Verification Gate
- **Anti-AI-Slop Standard:** Ban default unstyled `python-pptx` Calibri/blue-bar boxes, generic dark-navy neon-border templates, hardcoded overlapping absolute coordinates without overflow checks, fake raster chart images when native editable charts belong, and silent XML corruption. Enforce clean modular builders, crisp typographic hierarchy, consistent margins, and real visual polish.
- **Post-Build Verification Checklist:**
  1. Confirm valid ZIP archive, expected slide XML count, well-formed `lxml` namespaces, `<mc:AlternateContent>` Morph fallbacks, and `[Content_Types].xml` entries (e.g., `.glb` if 3D embedded).
  2. Audit UTF-8 integrity, BCP-47 `lang` tags, tri-slot fonts (`a:latin`/`a:ea`/`a:cs`), zero reversed RTL strings, and clean `.pptx` macro stripping (never ship `.pptm` unintentionally).
  3. Confirm Windows PowerPoint COM automation executes inside `try/finally` with zero orphaned `POWERPNT.EXE` processes.
  4. Render every slide to PNG and **visually inspect** for clipping, overflowing text, clipped diacritics, font fallbacks, broken BiDi punctuation, contrast issues, and overlapping elements.
- **Multi-Skill Handoff:** When code-generated decks also need consulting storylining, advanced visual recipes, custom Morph choreography, or multi-discipline orchestration, route through [powerpoint-studio-orchestrator](../powerpoint-studio-orchestrator/SKILL.md).

## ALWAYS DO / NEVER DO

### ALWAYS DO
- **ALWAYS** start `python-pptx` decks from a branded **`template.pptx`** (Slide Master) or explicit `13.333" × 7.5"` widescreen `16:9` dimensions.
- **ALWAYS** set **`<a:pPr rtl="1" algn="r"/>`**, **`lang="ar-SA"`**, and **`<a:cs typeface="Dubai"/>`** on Arabic runs so PowerPoint renders proper RTL shaping and punctuation.
- **ALWAYS** wrap **`<p159:morph>`** inside **`<mc:AlternateContent>`** with a **`<p:fade/>`** fallback so older viewers never throw repair dialogs.
- **ALWAYS** verify **`Sub ... End Sub`** completeness when pasting AI-generated VBA macros, and strip macros by saving final deliverables as `.pptx` (not `.pptm`).
- **ALWAYS** release PowerPoint COM objects inside **`try/finally`** (`Close`, `Quit`, `ReleaseComObject`) to avoid orphan background `POWERPNT.EXE` processes.

### NEVER DO
- **NEVER** manually reverse Arabic strings (`text[::-1]`) or bake pre-shaped glyphs via `arabic_reshaper`—breaks copy/paste, screen readers, and PowerPoint's native BiDi engine.
- **NEVER** assign **`text_frame.text = "..."`** when modifying styled runs (it wipes formatting and resets RTL); edit `run.text` instead.
- **NEVER** pass raw `.svg` or `.emf` files to `python-pptx`'s `add_picture()` (raises `UnidentifiedImageError`)—convert to high-DPI PNG first.
- **NEVER** use `LAYOUT_16x9` (`10" × 5.625"`) in `PptxGenJS` expecting modern wide slides—use **`LAYOUT_WIDE`** (`13.333" × 7.5"`), and never include `#` prefixes in hex colors.
- **NEVER** ship generated `.pptx` files without visually inspecting rendered slide PNGs.
