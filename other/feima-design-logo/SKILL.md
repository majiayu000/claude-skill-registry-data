---
name: feima-design-logo
description: Design a logo as clean SVG files (a primary lockup, a stacked version, a symbol-only mark, one-colour and reversed versions and a favicon), checked at 16 and 32 px and on dark grounds, with a usage sheet, and save it into a design system — use whenever the user wants a logo, wordmark, logotype, brand mark, monogram, favicon or app icon made or redrawn as a vector, or a logo pack (one-colour, reversed, mark only), even if they don't mention Feima Design; not for a whole brand kit from a website (that is feima-design-design-system-from-url) or a poster with a logo on it
---

<!-- generated:open-design-agent-kit -->

Design a logo: you draw it as plain SVG files, the kit shows each one on light and dark grounds and at 16, 32 and 128 px, checks them, and exports them for the web, Office, Figma, Canva and print.

Request: the rest of the user's message (if there is none, ask the user: "Which name, and what is it for?")

**How to talk to the user.** Many people using Feima Design don't write code, so:
- Use the user's own words. If they say "artifact", "design tokens" or give a file path, use those terms back; otherwise use the plain words below.
- Keep the machinery out of replies: no tool names, no ids like `od:prototype:poster-hero`, no internal files (`.artifact.json`, `.comments.json`, `config.json`), and not the words "register", "manifest", "sidecar", "entry" or "surface", unless the user used them first.
- Explain a print term the first time it comes up, in one short clause, and not again.
- Say where a file is the way the user would find it ("in your Open Design folder, under seed-swap-flyer"). Give a raw path only where the user can click it (Claude Code, Claude Desktop's Code tab, VS Code, GitHub Copilot) or asks for it, and never a `file://` link.
- When a design is ready, and after each export, end with a short **Files** list: the design itself first, then every file you exported. Where paths are clickable, write each as a Markdown link named by its file name (`[seed-swap-poster.html](<.open-design/seed-swap-poster/seed-swap-poster.html>)`; the angle brackets keep a path with spaces working); elsewhere, name the folder as above. Then one line on where to look at it, only if that place lasts: its Claude artifact link if it has one; in Claude Desktop's Code tab, that clicking the design opens it in the Browser pane; in Claude Desktop Chat, the preview above; in VS Code, the Artifact Preview; in a terminal or GitHub Copilot, the live preview's address, saying it works while this session is open.
- End each reply that finishes a step with one line on what they can do next, with at most two options ("Want it in Instagram sizes too, or is it ready to print?").
- When a design has just been finished (made, imported or rebuilt, and checked), the first of those options is looking at it to refine it, since that is where the next round starts: offer to open it in the preview, where they can click any part to comment and send the comments to you ("Want to open it in the preview and mark anything to change, or save this as your style?"). If they are already looking at it (the preview above, a preview you opened in this session, VS Code's Artifact Preview, the Browser pane), don't offer it again: say in that line that they can comment on it there. Other offers (more sizes, saving a style, a library, a Claude artifact) come second. On a yes, follow the `feima-design-preview` skill.
- Libraries (where designs are kept, with their versions): never ask about one before the first design of a request. Make a library offer only when a reply hands you one, only as the closing next step, once, in its words; it replaces the other next-step options except the preview offer on a just-finished design. "Not now" and "always" are answers to record, not to argue with. When a design was added to a library by itself, say so in one line. Where a reply says which library you're working in, say it in one sentence at the start, as a statement.

| Instead of | Say |
|---|---|
| artifact, entry, registered | your design, saved |
| design system, active design system | your style (the first time: "a saved style: colours, fonts and spacing") |
| surface, skill, template, recipe | kind of design, starting layout, or nothing |
| workspace, output directory | your folder, your Open Design folder |
| bleed | print edge ("a few millimetres extra that the printer trims off") |
| trim size | final size |
| preflight findings, errors | "I checked it and fixed…", "one thing to look at:" |
| export | save as PDF, save as an image |
| inline preview, MCP App | the preview above |
| library, marker, orphan | your library ("where your designs are kept"), designs in no library |

| Instead of | Say |
|---|---|
| lockup, variants, pack | the logo, its versions |
| svgRole, kind svg | (nothing: just the logo) |
| viewBox, outlines, profile | the file, text turned into shapes, the version for Canva (or Office, print…) |
| svg-small-detail, logo-reversed-contrast | "too thin to read as a favicon", "too faint on dark backgrounds" |

## 1. Brief, once

Ask only what the request doesn't say, in one message: the exact name as it should be written, what it's for and who sees it, two or three words for how it should feel, colours they already use, and where it will live (website, app icon, signage, embroidery, print). Accept "you pick".

**Original marks only.** If the brief asks for another company's mark or something "like" it (a swoosh like Nike's, an apple like Apple's), say in one line that you'll make an original mark with the same feeling, and steer to that. Never draw a known logo, a look-alike, or a symbol that could be mistaken for one.

## 2. Directions

Use the `feima-design-explore` skill for 3 directions as plain marks (a wordmark, a symbol with wordmark, a monogram or emblem), each an SVG file. Keep them black on white so the shapes are judged, not the colours. Show them with the stage (light, dark, small sizes) and let the user pick, or pick the strongest and say why.

## 3. Draw it well

- Primitives on a grid: circles, rectangles, straight lines and a few simple curves, on a square viewBox for the mark (e.g. `0 0 64 64`) and a tight viewBox for the lockup. Round coordinates to the grid; no stray decimals.
- Draw the mark once and reuse it with `<use href="#mark"/>` in the other versions while you work.
- Lettering: pick a font, then turn the wordmark into shapes when you export (the `print` and `canva` exports do it). Give letters even spacing by eye, not by the font's defaults.
- Every file starts with `<title>` (the name) and has no scripts, outside links, filters or embedded pictures.
- Strokes and gaps at least 1/16 of the mark's height, so the favicon still reads at 16 px.

## 4. The logo pack

Write the files in one folder, `logo-<name>/`, and register each with `register_feima_design_artifact`: kind `svg`, a title, and `svgRole`:

| File | svgRole |
|---|---|
| `logo-<name>.svg` (primary lockup) | `logo` |
| `logo-<name>-stacked.svg` | `logo` |
| `logo-<name>-mark.svg` (symbol only, square) | `mark` |
| `logo-<name>-one-colour.svg` (one colour or `currentColor`) | `logo-one-colour` |
| `logo-<name>-reversed.svg` (for dark grounds) | `logo-reversed` |
| `favicon.svg` (the mark, simplified if needed) | `favicon` |

## 5. Check and fix

Run `check_feima_design_artifact` on each file and fix every error and warning: a thin detail at 16 px (simplify the favicon, or use the mark), a one-colour version with two colours, a reversed version under 4.5:1 on dark, a mark that isn't square. Look at the stage image yourself: the 16 px copy must still say what the mark is.

## 6. Exports and usage sheet

- PNGs for the favicon set: export `favicon.svg` as `png` at 16, 32, 180 (apple-touch-icon) and 512 px.
- For other apps: `export_feima_design_artifact` with format `svg` and `svgProfile`: `office` (PowerPoint and Word), `figma`, `canva` (text as shapes, SVG 1.1, under 3 MB) or `print` (text as shapes).
- A usage sheet `usage.html`: the versions, clear space (the height of one letter or of the mark's main shape), the minimum size, the colours with their hex values, and do and don't examples (no stretching, no recolouring, no effects, no busy photos behind it).

## 7. Save it to a design system

Offer once to keep the logo with their style: copy `logo-<name>.svg` to `logo.svg`, the reversed one to `logo-on-dark.svg` and the mark to `mark.svg` beside the design system's DESIGN.md (`create_feima_design_design_system` for a new one). Designs made with that style then place the logo by file instead of redrawing it.

Finish with the Files list, and one line saying the logo is original and that a trademark search is the owner's step before they rely on it.
