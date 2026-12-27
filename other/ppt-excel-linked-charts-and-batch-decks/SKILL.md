---
name: ppt-excel-linked-charts-and-batch-decks
description: PowerPoint-Excel linked charts, Top-N overlays, Gantt, speedometers, python-pptx batch decks.
---

# Excel-Linked Charts & Batch Chart Decks

Strictly **PowerPoint-Excel chart integration** — live links, Top-N overlays, Gantt/Milestone timelines, speedometers, and **140+ slide blank-canvas Python batch decks**.

> **Zero-Template Mandate (`v9.0`):** Never clone `.pptx`/`.potx` templates, never call `scene_composer.py` presets, and never repeat a card/column skeleton across slides or projects. Every deck starts from a blank 16:9 canvas with Brand DNA tokens only, synthesizes bespoke A1–A6 primitives from the 830-idea bank (`idea_bank.py --synthesize`) into a validated `blueprint.json` (`blueprint_gate.py`), builds from scratch with `ooxml_primitives.py`, and must pass `anti_template_gate.py` + `office/validate.py --strict`. **Exception:** Loading an existing `.pptx` file is allowed **ONLY** when the user explicitly supplies an existing file to populate (`--allow-edit-existing`).

> **Protocol:** [`UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md`](../../docs/guides/UNIVERSAL_MULTILINGUAL_AND_INTAKE_PROTOCOL.md) · **Idea Bank (`1` mapped idea):** `python scripts/pptx_toolkit/idea_bank.py --synthesize --topic "<topic>" --slides <N> --exclude-history` (see [`powerpoint_ideas_bank.json`](../../data/powerpoint_ideas_bank.json))

## When to Use
- Live-linked Excel charts (`1–15` slides, `Use Destination Theme & Link Data`), Bar Gantt/Milestone timelines, Pie speedometers, or `Value From Cells` wheels mapped to **A5** (`SCQA Answer-First Chart`, `Direct-Label Trend`) and **A2** (`Native Spotlight Chart`, `Counterweight Gauge`) primitives.
- Copilot `@create interactive slide` on cloud workbooks, or blank-canvas `Presentation()` + `ooxml_primitives.py` + `pandas` bulk generation (`140+` slides in `~3 s`). *(No standalone Excel spreadsheet tutorials.)*

## Core Rules & Guards
- **Blank-canvas default:** Build programmatic batch decks from `Presentation()` (16:9 `13.333" × 7.5"`, Blank layout) + `ooxml_primitives.py` Brand DNA tokens — never default to `Presentation("template.pptx")`. Run `PPT Debug` placeholder inspection **only** when populating a user-supplied existing `.pptx` file.
- **Visual & link hygiene:** Neutral gray + 1 accent (`Overlap: 100%` Top-N helper overlay); never paste static Pictures when refreshing or animating `By Series`; **break external links / embed** before emailing clients externally.
- **RTL & locale:** `Categories in reverse order` when requested; match workbook decimal/currency locale to PowerPoint labels; isolate tickers (`YoY +14.2%`, `Q4`).
- **Verify:** `File > Info > Edit Links to Files`, `anti_template_gate.py` + `office/validate.py --strict`, plus first/middle/last slide visual inspection.

## Full Reference
- [linked-charts-and-batch-automation.md](./references/linked-charts-and-batch-automation.md) — Linking, Gantt, speedometer, `PPT Debug`, batch code & archived skill guide.
- [google-slides-parity-and-api.md](./references/google-slides-parity-and-api.md) — Google Slides API `batchUpdate`, linked Sheets charts, RTL shaping & [`SlidesFromSheets.gs`](../../templates/google_slides_bridge/SlidesFromSheets.gs).

## Connected Sibling Repositories
- **Excel (`28` skills):** [`excel-agent-skills`](https://github.com/HusamJad2003/excel-agent-skills) — source KPI workbooks, charts, GL tie-outs & Google Sheets (`Code.gs`).
- **Access & SharePoint (`12` skills):** [`access-agent-skills`](https://github.com/HusamJad2003/access-agent-skills) — multi-user DBs, `modPowerPointExportBridge.bas` (`{{TOKEN}}` deck updates) & SharePoint Lists.
