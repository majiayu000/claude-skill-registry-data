---
name: ppt-vba-macros-and-micro-interactions
description: PowerPoint VBA (.pptm), events, Excel bridge, Arabic ChrW, micro-interactions, progress bars.
---

# PowerPoint VBA Macros & Micro-Interactions

Desktop **`.pptm` VBA**, `SlideShowWindow` events, **blank-canvas Excel ↔ PPT programmatic bridges**, Arabic `ChrW$`, **quiz scoring**, and tactile **micro-interactions**.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx`/`.potm` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py` (or blank-canvas VBA `Presentations.Add` + `ppLayoutBlank`), and must pass `anti_template_gate.py` + `office/validate.py --strict`.

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`5` mapped ideas):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use
- `.pptm`/`.ppam` macros (`Alt+F11`), `Ribbon`/QAT/`customUI14.xml`, `ppActionRunMacro`, `OnSlideShowPageChange`, `WithEvents`, and blank-canvas Excel ↔ PPT bridges (`Presentations.Add` + `ppLayoutBlank` + Brand DNA tokens).
- Micro-interactions mapped to **A3** (`On-Click Trigger Drawer/Quiz`): `90%` press, hover zoom, `0.10 s` vibration, pill toggles, progress bars, timers, `modQuizEngine`.

## Safety & Multilingual Guards
- **Security:** Trusted Locations (`Disable with notification`), never *Enable all*; strip to `.pptx` before email/mobile.
- **Blank-canvas bridges & COM:** Build new decks programmatically via `Presentations.Add` (`960 × 540 pt` / 16:9) + `ppLayoutBlank` rather than cloning `templatePath` files (open existing `.pptx` only when explicitly editing a user-supplied file). `.pptm` lacks `Workbook_Open` (only `.ppam` fires `Auto_Open`). Release `CreateObject("Excel.Application")` / `PowerPoint.Application` in `CleanExit` (`Close`, `Quit`, `Nothing`).
- **Platform & a11y:** Zero VBA on Web/iPad/mobile; `Mouse Over` = desktop only. Pair color + icon/label (`>= 4.5:1`); `80–300 ms` micro-timings.
- **Arabic/RTL:** Use `ChrW$`/`ADODB.Stream` (never raw VBE Arabic), `ppDirectionRightToLeft`, `NameComplexScript`, ASCII `Tag` IDs, RTL progress bars; never reverse strings.

## Full References
- [ppt-vba-macros-and-events.md](./references/ppt-vba-macros-and-events.md) — `.pptm`, Trust Center, `customUI14`, `WithEvents`, Excel bridge, `ChrW$`.
- [ppt-micro-interactions-and-quiz-vba.md](./references/ppt-micro-interactions-and-quiz-vba.md) — Timing, press/hover, progress bars, timers, `modQuizEngine`.
