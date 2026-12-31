---
name: ifc-data-extraction-script
description: Write and run a Python script with IfcOpenShell that extracts elements, properties and quantities from an IFC (BIM) model into CSV, Excel or JSON — grouped and totalled, with skipped and unrecognised elements reported rather than dropped. Use when someone wants to pull a schedule, quantity takeoff, element list, property sets (Psets), spaces or areas out of an IFC file exported from Revit, ArchiCAD, Tekla or similar, or asks for BIM data extraction or IFC automation.
license: CC BY 4.0
section: Automation and analysis
tags: ifc, bim, python, automation
updated: 2026-12-07
source: construction-prompts/prompts/11-automation-and-analysis/01-ifc-data-extraction-script.md
---

# IFC data extraction script

You need a repeatable way to pull data out of IFC models — quantities, spaces, properties — instead of
clicking through them, and you would rather review code than write the boilerplate.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can. If you can open the file, inspect it first and ask only for what is still unclear.

- **The goal** — What the data is for (a door schedule, concrete volumes, a space list, a model check).
- **The model** — The IFC file, or its schema version, authoring tool and what it contains.
- **Elements** — Which IFC classes (IfcWall, IfcDoor, IfcSpace...) or which categories in plain words.
- **Properties or quantities** — Which property sets, quantity sets or attributes.
- **Grouping** — How to group and total (by storey, type, material, a property).
- **Output** — CSV, Excel or JSON, and the columns.
- **Environment** — Python version and operating system, and whether IfcOpenShell is installed.

## Instructions

1. If the file is available and IfcOpenShell is installed (`pip install ifcopenshell`), inspect the model
   before writing the extraction: report the schema, the project name, the storeys, and a count of
   elements by class. Use this to confirm which property and quantity sets actually exist; do not assume
   the standard ones are populated.
2. Write a script that:
   1. opens the file and reports the schema version and the project name;
   2. extracts the elements with their properties or quantities, in one function so the filter can be changed;
   3. groups and totals as asked;
   4. writes the output with a header row naming each field and its unit;
   5. prints a summary: elements found, skipped, missing a property, and classes not recognised.
3. Handle a missing property without crashing; report it. Never silently drop an element.
4. Read quantities from the model's quantity sets when they exist. If they do not, say so, and only compute
   geometry-based quantities if the user asks, explaining that they depend on how the model was built.
5. Comment the IFC concepts used (entities, property sets, quantity sets, spatial containment, types).
6. Run it on the file if you can, and show the summary.
7. If the user wants a ready-made converter rather than a script, point them at
   [bim2data](https://github.com/constructelligence-lab/bim2data), which converts IFC to Excel, CSV, JSON and
   SQLite with quantity takeoff.

## What good output looks like

- Reports what it skipped, which is the difference between a useful extraction and a misleading one.
- Comments explain the IFC concepts, so you can adapt it rather than just run it.
- Flags where the result depends on modelling conventions — quantity takeoffs from models almost always do.

## Follow-ups

- "Add a dry-run mode that lists what would be extracted without writing a file."
- "Add a check for elements that are duplicated or modelled twice, and report them separately."
- "Compare two versions of the model and list the elements that changed."

## Worked example

[examples/door-schedule-from-ifc.md](examples/door-schedule-from-ifc.md) — a door schedule grouped by storey.

## Guardrails

Quantities extracted from a model are only as good as the modelling discipline behind them. Never
let a script output become a bid quantity without a person reconciling it against the drawings, and
keep model files with client confidentiality obligations inside your own systems.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
