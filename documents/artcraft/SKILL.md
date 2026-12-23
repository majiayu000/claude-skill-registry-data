---
name: artcraft
description: >-
  ArtCraft Skills router — pick and load the right ArtCraft app skill. Use when the user asks about
  "ArtCraft" in general, asks which ArtCraft app or skill fits a job, wants to install or use
  "ArtCraft skills", or describes a creative job without naming the app (edit a photo, open a PSD,
  cull raws, draw vectors, design a screen, lay out a page, write a DOCX, build a PPTX or XLSX,
  edit a PDF, make motion graphics, cut video, mix audio, draft CAD/DXF/DWG, animate 2D, paint
  textures, build PBR materials, model 3D CAD, take notes, manage mail/calendar). Routes to the
  20 ArtCraft app skills — photocraft, lightcraft, vectorcraft, figcraft, designcraft, wordcraft,
  deckcraft, gridcraft, pdfcraft, effectcraft, filmcraft, soundcraft, cadcraft, anicraft,
  craft-anything, texturecraft, materialcraft, solidcraft, notecraft, mailcraft. Not a substitute
  for the app skill itself: load the matching SKILL.md before acting.
---

Matches ArtCraft Skills 3.3.2 (router, 2026-12-20).

# ArtCraft Skills

**Start here.** This is the router for the [ArtCraft Skills](https://github.com/gokalpgecekusu/artcraft-skills)
collection: 20 app skills plus this router for the open-source ArtCraft creative suite. This file
only picks the right skill — the app's `SKILL.md` carries the commands, capabilities, limits and
verification protocol. Load it before answering.

- Every app follows the same route ladder: headless CLI (`<app>-cli`) → stdio MCP
  (`<app>-cli mcp`) → live control channel → GUI last. The app skill gives the exact args.
- Never invent an ArtCraft command, flag, tool name or format-support claim from memory: read the
  app skill and use its discovery commands (`<app>-cli commands`, MCP `tools/list`).
- The apps are early alpha; the app skill says what is implemented, partial or missing. State
  that plainly instead of promising parity.

## How to route

1. **Named app?** If the user names an app (PhotoCraft, WordCraft, SolidCraft, …), load that app's
   skill immediately.
2. **File or format?** Map the file to the app in the table below (e.g. `.psd` → `photocraft`,
   `.docx` → `wordcraft`, `.dxf` → `cadcraft`, `.aep` → `effectcraft`).
3. **Job description?** Match the intent in the "Use when" column. Use the disambiguation notes
   below for the overlapping pairs.
4. **Still ambiguous?** Ask one short question that names the candidates (e.g. "Do you want video
   editing (FilmCraft), motion graphics (EffectCraft) or 2D animation (AniCraft)?"), or state your
   pick and why.
5. **Load the app skill** — invoke it by name (it is installed beside this router) or read
   `<skills-root>/<skill>/SKILL.md` from the installed skills directory. Then follow that file's
   route ladder, discovery commands and verification protocol.

For a cross-app job, load each app skill involved and hand files between apps in their native
formats; do not describe an app from another app's skill.

## Pick the skill

| App | Load skill | Use when the task involves | Typical formats |
|---|---|---|---|
| ArtCraft (all apps) | [`artcraft`](SKILL.md) | Routing, install/update, "which app should I use?" | — |
| PhotoCraft | [`photocraft`](../photocraft/SKILL.md) | Layered image editing, masks, retouching, PSD work, PDF pages as artboards | `.psd`, `.pcraft`, `.ora`, PDF |
| LightCraft | [`lightcraft`](../lightcraft/SKILL.md) | Photo library, culling, cataloguing, non-destructive raw development | raws (DNG, CR2/CR3, ARW, NEF, RAF) |
| VectorCraft | [`vectorcraft`](../vectorcraft/SKILL.md) | Vector illustration, paths, artboards, SVG/PDF/AI/EPS interchange | `.svg`, `.ai`, `.eps`, PDF |
| FigCraft | [`figcraft`](../figcraft/SKILL.md) | Interface design, prototyping, components, auto layout, whiteboards | `.fig`, `.xd` |
| DesignCraft | [`designcraft`](../designcraft/SKILL.md) | Page layout and publishing, preflight, print/EPUB export | `.designcraft`, IDML/INDD, PDF/X, EPUB |
| WordCraft | [`wordcraft`](../wordcraft/SKILL.md) | Word processing, document formatting and conversion | `.docx`, `.doc`, `.odt`, `.rtf`, `.md`, PDF |
| DeckCraft | [`deckcraft`](../deckcraft/SKILL.md) | Presentations, slide masters, decks | `.pptx`, `.potx`, `.ppsx` |
| GridCraft | [`gridcraft`](../gridcraft/SKILL.md) | Spreadsheets, formulas, pivot tables, data import/export | `.xlsx`, `.xls`, `.ods`, `.csv` |
| PdfCraft | [`pdfcraft`](../pdfcraft/SKILL.md) | Reading, editing, forms, redaction, OCR, PDF conversion | `.pdf` (Office ⇄ PDF conversion is partial; see skill) |
| EffectCraft | [`effectcraft`](../effectcraft/SKILL.md) | Motion graphics, compositing, VFX, After Effects interchange | `.aep`, `.aepx`, `.ecproj` |
| FilmCraft | [`filmcraft`](../filmcraft/SKILL.md) | Non-linear video editing, colour grading, captions, mixing, export | `.fcproj`, `.prproj`, `.filmcraft` |
| SoundCraft | [`soundcraft`](../soundcraft/SKILL.md) | Audio/MIDI editing, recording, mixing, plug-ins | `.scraft`, `.scgrp` |
| CADCraft | [`cadcraft`](../cadcraft/SKILL.md) | 2D drafting, dimensions, layers, DXF/DWG round trips | `.dxf`, `.dwg`, `.scr` |
| AniCraft | [`anicraft`](../anicraft/SKILL.md) | 2D vector animation, timelines, keyframes, tweens, symbols | `.anicraft`, `.fla`, `.xfl` |
| Craft Anything | [`craft-anything`](../craft-anything/SKILL.md) | Studying or rebuilding a website, desktop app, game or file with the workbench | `.cany` and inspected inputs |
| TextureCraft | [`texturecraft`](../texturecraft/SKILL.md) | 3D texture painting, PBR channels, mesh-map baking | `.tcmat`, `.tcraft`, `.tcmask` |
| MaterialCraft | [`materialcraft`](../materialcraft/SKILL.md) | Node-based procedural PBR materials, SBS library, texture export | `.mcmat`, `.mcraft`, `.sbs` |
| SolidCraft | [`solidcraft`](../solidcraft/SKILL.md) | Parametric 3D CAD, sketches, features, assemblies, drawings, STEP export | STEP, IGES, STL, 3MF, OBJ, `.scprt` |
| NoteCraft | [`notecraft`](../notecraft/SKILL.md) | Notes, notebooks, canvas pages, OneNote/Joplin import | `.one`, `.onepkg`, `.jex` |
| MailCraft | [`mailcraft`](../mailcraft/SKILL.md) | Mail, calendar, contacts and tasks, account setup | `.eml`, `.mbox`, `.pst`, `.ics`, `.vcf` |

## Disambiguate

- **PhotoCraft vs LightCraft:** layered pixel editing and PSDs belong to `photocraft`; cataloguing,
  culling, ratings and raw development belong to `lightcraft`. Both can edit images; do not send a
  raw workflow to PhotoCraft or a PSD layer job to LightCraft.
- **VectorCraft vs FigCraft vs AniCraft:** vector art and SVG/AI belongs to `vectorcraft`; interface
  design and prototyping (frames, components, auto layout) to `figcraft`; timeline animation
  (keyframes, tweens, symbols) to `anicraft`.
- **WordCraft vs DesignCraft vs DeckCraft:** flowing text documents to `wordcraft`; page layout,
  styles and print/EPUB publishing to `designcraft`; slides to `deckcraft`.
- **FilmCraft vs EffectCraft:** video editing, cuts and grading to `filmcraft`; compositing, motion
  graphics and VFX to `effectcraft`. Both edit media; pick by the deliverable.
- **PdfCraft vs the source app:** use `pdfcraft` to read/edit/convert an existing PDF; use the
  source app's skill when the job is authoring the document (WordCraft, DeckCraft, DesignCraft,
  PhotoCraft, CADCraft) and export PDF as the last step.
- **SolidCraft vs CADCraft vs the 3D material apps:** parametric 3D solids and STEP belong to
  `solidcraft`; 2D DXF/DWG drafting to `cadcraft`; painted 3D textures to `texturecraft`; procedural
  PBR materials to `materialcraft`.
- **NoteCraft vs MailCraft:** notes and canvas pages to `notecraft`; mail, calendar, contacts and
  tasks to `mailcraft`.
- **Craft Anything vs everything else:** use `craft-anything` when the job is studying or rebuilding
  software itself (disassembly, traces, extraction, evidence); it is not an editor for the other
  apps' documents.

## Install and update

The full collection — this router plus 20 app skills — is MIT licensed and lives at
<https://github.com/gokalpgecekusu/artcraft-skills>.

```sh
npx skills add gokalpgecekusu/artcraft-skills              # all 21 skills
npx skills add gokalpgecekusu/artcraft-skills --skill artcraft   # just this router (then add app skills)
```

For per-agent install targets, the separate CLI downloads, the unified `craft-ai-mcp --stdio`
gateway and control-channel authentication, read the repository's
[`AGENTS.md`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/AGENTS.md). The
[`README.md`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/README.md) is the human
overview; [`llms.txt`](https://github.com/gokalpgecekusu/artcraft-skills/blob/main/llms.txt) is the
short machine-readable summary.

## Working with an AI agent

- **Load, don't recall.** The app skill is the contract: read its "Start here", capabilities and
  known-limitations sections before promising a result.
- **Verify against the installed build.** Each app skill opens with `Matches <AppName> <version>.`;
  if the installed app differs, the installed app wins — re-read `<app>-cli commands` or the MCP
  tool list before acting.
- **Say what is missing.** When the app skill lists a limitation (alpha fidelity, missing feature,
  unsupported format), tell the user instead of working around it with invented commands.
- **Respect each app's permission model.** Some actions require the person's approval (for example
  Craft Anything approvals/spending, mail encryption, agent-folder confinement); never bypass them.
