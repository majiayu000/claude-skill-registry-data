---
name: stencilcraft
description: >-
  StencilCraft is an open-source cut-preparation app (vinyl, stencil and laser): kerf
  compensation, sheet tiling with registration marks, SVG/DXF/PDF/PNG/JPEG/G-code export,
  Pathfinder/offset/replicate and path-editing commands, live text, raster trace and cutter
  output. The desktop app, headless `stencilcraft-cli` and its MCP server share one
  195-command engine; MCP lists 134 tools. Trigger whenever the user mentions StencilCraft,
  a `.stencilcraft` file, `stencilcraft-cli`, "stencilcraft mcp" or `--control PORT`, asks
  what it can do or which formats/shortcuts it has, wants art prepared or exported for a
  vinyl, blade/stencil or laser cutter, a design kerf-compensated, tiled or traced, or a
  cutter job or G-code written, automated or troubleshooted — even when the app is not
  named. Not for 3D CAD (SolidCraft) or 2D drafting (CADCraft).
  Supports skill workflows on macOS, Windows and Linux.
---

Matches StencilCraft 0.1.1.

# StencilCraft

**Start here.** StencilCraft is an early-stage (0.1.1) cut-preparation studio for vinyl, blade/stencil and laser cutters. Route: `stencilcraft-cli` (headless) →
`stencilcraft-cli mcp` (MCP stdio) → the desktop app's `--control PORT` socket, or `stencilcraft-cli mcp --control PORT` as a bridge → the GUI, for a human. Check
`stencilcraft-cli --version` prints `stencilcraft-cli 0.1.1` and the desktop prints `StencilCraft 0.1.1`; a differing installed build wins — re-check counts and formats
before acting. Biggest limits: no Cricut hardware control (export only), no automatic Print & Cut sensor alignment or calibration, `.studio`/`.studio3` import is
read-only and lossy, `cut` is a dry run unless `--device` is given, many commands have no dedicated MCP wrapper (use `command_execute`), and the SVG importer ignores
text, masks and filters. Native files are `.stencilcraft` JSON, format version 2 only.

Deep tables are in [`references/automation.md`](references/automation.md) (195 command ids, 134 MCP tools, CLI verbs/flags, legacy/control methods) and
[`references/formats-and-machines.md`](references/formats-and-machines.md) (format fidelity, kerf/tiling details, 40-row cutter catalog, transports, Print & Cut, desktop
shortcuts/templates).

## Overview

StencilCraft is an open-source, pure-Rust cutting-preparation application (egui/eframe desktop app for macOS, Windows and Linux) by the ArtCraft team at
[storytold/stencilcraft](https://github.com/storytold/stencilcraft), dual-licensed MIT OR Apache-2.0. It is an independent, clean-room implementation in the class of
Silhouette Studio and Cricut Design Space: draw or import vector art, assign cut/engrave/score/other operations, apply kerf compensation (offset outlines so the cut part
lands at its drawn size), tile oversized art across sheets, and export SVG, DXF, PDF, PNG/JPEG or G-code — or encode a job for a catalogued cutter (dry run by default;
hardware send is explicit). The document model is a millimetre `.stencilcraft` JSON document (shared `craft-stencilcraft` crates), and every user-visible edit is a
serde-tagged engine command run by the same `Engine` from the desktop UI, CLI, MCP server and control channel. The project is early alpha ("scaffold+", `ROADMAP.md`);
`docs/gaps.md` is the ranked shortfall list.

## Use only the references needed

Do not read the whole reference library by default. Select the section or search its headings for the task at hand. Before acting or promising support, check the relevant limitations and capabilities; before calling unfamiliar commands, consult the relevant operation section and discover the actual installed command/parameter schema. Before edits, publishing, file replacement, external/account actions, or hardware operations, consult the applicable workflow and limitations. Use non-destructive examples or copies when testing. Do not declare success without the applicable verification checks.

- [Capabilities (1)](references/guide-capabilities-01.md): Engine and automation surfaces; Document, editing and formats; Cutting machines and Print & Cut.
- [Capabilities (2)](references/guide-capabilities-02.md): Platform and packaging.
- [Known limitations and not-implemented](references/guide-limitations.md): Check before promising compatibility or operating on real files; contains app-specific failure modes and unsupported features.
- [How to operate](references/guide-operation.md): Launch and settings; Getting the CLI; Headless examples and workflow.
- [Working with an AI agent](references/guide-workflows.md): Read the relevant workflow before changing documents or invoking external, hardware, or account actions.
- [Verification protocol](references/guide-verification.md): Read before declaring a result verified; use the checks that apply to the requested output.

### Existing detailed reference tables

For exact tables and specialized workflows, read only the file relevant to the task:

- [Automation reference — commands, MCP, CLI and control channel](references/automation.md)
- [Formats, documents, machines and desktop reference](references/formats-and-machines.md)

## Verification protocol

Follow [the app-specific verification protocol](references/guide-verification.md) for the requested deliverable. Read back the actual result, rather than trusting a command exit status alone.
