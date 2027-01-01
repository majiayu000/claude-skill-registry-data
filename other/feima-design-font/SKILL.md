---
name: feima-design-font
description: Make an original display font (capitals, figures and punctuation, lowercase if wanted) by drawing each letter as an SVG file, then build it into OTF and WOFF2 files with a CSS rule and a specimen page, checked for consistent stems, metrics and spacing, and save it into a design system — use whenever the user wants a font, typeface, display font, headline font, brand font or lettering made, or wants a logo's wordmark turned into a font they can type with, even if they don't mention Feima Design; not for picking an existing font (that is the design system's typography) and never for copying, tracing or renaming an existing font
---

<!-- generated:open-design-agent-kit -->

Make a display font: you draw each letter as an SVG file on the font's grid, the kit outlines and merges the shapes, builds an OTF and a WOFF2 with a CSS rule and a specimen page, and checks the set.

Request: the rest of the user's message (if there is none, ask the user: "What is the font for, or which wordmark should it grow from?")

**How to talk to the user.** Many people using Feima Design don't write code, so:
- Use the user's own words. If they say "artifact", "design tokens" or give a file path, use those terms back; otherwise use the plain words below.
- Keep the machinery out of replies: no tool names, no ids like `od:prototype:poster-hero`, no internal files (`.artifact.json`, `.comments.json`, `config.json`), and not the words "register", "manifest", "sidecar", "entry" or "surface", unless the user used them first.
- Explain a print term the first time it comes up, in one short clause, and not again.
- Say where a file is the way the user would find it ("in your Open Design folder, under seed-swap-flyer"). Give a raw path only where the user can click it (Claude Code, Claude Desktop's Code tab, VS Code, GitHub Copilot) or asks for it, and never a `file://` link.
- When a design is ready, and after each export, end with a short **Files** list: the design itself first, then every file you exported. Where paths are clickable, write each as a Markdown link named by its file name (`[seed-swap-poster.html](<.open-design/seed-swap-poster/seed-swap-poster.html>)`; the angle brackets keep a path with spaces working); elsewhere, name the folder as above. Then one line on where to look at it, only if that place lasts: its Claude artifact link if it has one; in Claude Desktop's Code tab, that clicking the design opens it in the Browser pane; in Claude Desktop Chat, the preview above; in VS Code, the Artifact Preview; in a terminal or GitHub Copilot, the live preview's address, saying it works while this session is open. In ChatGPT desktop and Codex, when a reply names a commentable preview, put it above the design as **Preview (click to comment)** and open it in the built-in browser instead of the design file.
- End each reply that finishes a step with one line on what they can do next, with at most two options ("Want it in Instagram sizes too, or is it ready to print?").
- In ChatGPT and Codex, Feima Design has its own page in the sidebar, under **More**, with ready prompts, the examples and design systems, and recent designs. When the user asks where to start, what Feima Design can make, or how to get back to an earlier design there, tell them in one sentence; never open that page for them or call its tools yourself.
- When the user pastes text that starts "Feedback on <page>:", each numbered line names a part (`[data-od-id="…"]`, `#id` or a CSS path), its words in quotes, and their note. Change each part as its note asks and nothing else, check the design, refresh the preview they are looking at, and answer with one line per note.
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
| glyph, unitsPerEm, advance width, side bearing | letter, the 1000-unit grid, the letter's width, the space beside it |
| font.json, glyphs/, build/ | the font's settings, the letter drawings, the font files |
| GPOS, kerning pair | "letters that need to sit closer", like A next to V |
| font-stem-mismatch, font-off-metrics, font-spacing | "one letter was heavier than the rest", "a letter dipped below the line", "one letter had too much room" |

## 1. Brief, once

Ask only what the request doesn't say, in one message: what the font is for (headlines, a sign, a logo's name), two or three words for how it should feel, capitals only or with lowercase, and whether it stays theirs (all rights reserved) or is shared under the SIL Open Font License. Accept "you pick". A display font is for large sizes; say so if they want body text, and keep the body in a proven text font.

**Original fonts only.** Never trace, copy or rename an existing font, and never convert someone else's font file into a new one. If the request asks for that ("Helvetica but called ours"), say in one line that you'll draw an original display font with a similar feel, and steer to that. Pick a family name that isn't a known font's name; the build checks it.

## 2. The grid

Write `font.json` in a folder `font-<name>/`:

```json
{ "family": "Kiln Display", "style": "Regular", "weight": 700,
  "unitsPerEm": 1000, "ascender": 800, "descender": -200,
  "capHeight": 700, "xHeight": 500, "overshoot": 12,
  "characters": "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,:;!?-'\"&",
  "designer": "…", "owner": "…", "licence": "all-rights-reserved",
  "kerning": { "A V": -60 } }
```

From a logo: reuse the wordmark's letters. Scale them so the cap height is 700 and note the stem width (the thickness of the I) in units; every letter keeps that stem. Otherwise pick a stem (90 to 140 units reads as bold at headline sizes).

## 3. Draw the letters

One SVG per letter in `glyphs/`, named by glyph name: `A.svg`, `zero.svg` to `nine.svg`, `period.svg`, `comma.svg`, `hyphen.svg`, `exclam.svg`, `question.svg`, `ampersand.svg`, `quotesingle.svg`, `quotedbl.svg`, lowercase `a.svg`… (any other character: `uni00E9.svg`).

- `viewBox="0 0 <width> 1000"`: the width is the letter's advance, including the space on each side. y points down and the baseline is at y = 800, so the cap height line is at y = 100 and the x-height at y = 300.
- Draw with filled paths, or with strokes (`stroke-width`, round or square caps and joins): the build outlines strokes and merges overlaps, so build letters from simple overlapping parts. Use round or bevel joins on sharp corners; mitres can spike past the cap height.
- Round letters (O, C, S, 0) overshoot the baseline and cap height by the overshoot (12 units); flat letters sit exactly on the lines.
- Side space: straight sides (H, I, N) get about 60 to 80 units, round sides (O, C) a little less. Keep each group even.
- Guide lines you draw for yourself go on elements with `data-od-guide`; the build skips them. The stage already shows the font's lines when you register a letter from `glyphs/`.

## 4. Starter set first

Draw **H, O, N, S and 0** (zero), build, and show the specimen. Those five set the stem, the curves, the spacing and the figures. Ask the user to agree before drawing the rest; change the grid now if they don't like it.

## 5. Build, check, fix

Call `build_feima_design_font` with the folder. It writes `build/<Family>-<Style>.otf`, `.woff2`, `font.css` and `specimen.html` (registered), and lists findings. Fix every error and warning, then build again:

- `font-missing-glyph`: draw the letter, or take it out of `characters`.
- `font-open-contour`, `font-glyph-file`: a shape that draws nothing or a file that doesn't parse.
- `font-off-metrics`: a letter past the baseline, cap height or x-height by more than the overshoot.
- `font-stem-mismatch`: a stem more than 10% off the set's; redraw it to the stem width.
- `font-spacing`: a letter with much more or less side space than its group.
- `font-name-clash`: rename the family.
- `font-kerning-pair` (info): the build suggests values; add the ones that look right to `kerning` and build again.

Look at the specimen yourself: words in the "In use" lines must look evenly spaced, and no letter should look heavier or smaller than the rest.

## 6. Use it

- Offer once to save it with their style: build again with `installTo` set to the design system's folder. That copies the files into its `fonts/`, puts the font first in `--font-display` and adds a line to DESIGN.md.
- In a design: copy `fonts/` beside the page, link `fonts/font.css` and set headlines in `var(--font-display)`. Use only characters the font has (capitals only means uppercase text); the design check flags others as `font-fallback-text`.
- SVG exports for print or Canva outline text in the font from its OTF.

Finish with the Files list, and one line saying the font is original, who owns it and its licence.
