---
name: feima-design-icons
description: Make a set of icons in one style (from the bundled Lucide set, tuned to the brand's stroke and corners, or drawn new on the same grid) as SVG files with a specimen sheet and a sprite, checked for one stroke, the pixel grid and even size, and saved into a design system — use whenever the user wants an icon set, custom icons, icons in their brand's style, a sprite or icon font replacement, or icons drawn for an app or website, even if they don't mention Feima Design; for one or two icons inside a design, call get_feima_design_icons instead
---

<!-- generated:open-design-agent-kit -->

Make an icon set: one style, one grid, one stroke, as SVG files the kit checks together and keeps with the design system.

Request: the rest of the user's message (if there is none, ask the user: "Which icons, and what are they for?")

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
| stroke-width, linecap, viewBox | line weight, rounded or square ends, the 24-pixel grid |
| icon-stroke-mismatch, icon-off-grid, icon-optical-size | "one icon was heavier than the rest", "a line sat between pixels", "one looked bigger" |
| get_feima_design_icons, Lucide | the icon library (Lucide, free to use) |

## 1. What they need

Ask once, only what the request doesn't say: the list of icons (or the screens they're for), the size they show at (16, 20 or 24 px), and the feel (line weight, rounded or sharp). Default: 24 px, the active style's settings, else Lucide's (2, rounded).

## 2. Settings first

Decide the set's settings and say them in one line: line weight on the 24 grid (1.5 light, 2 regular, 2.5 bold), ends (`round` or `square`), corners on rectangles, and the size. If a design system is active, its `--icon-*` tokens are the settings; to change them, update its tokens.css (`--icon-set`, `--icon-stroke`, `--icon-cap`, `--icon-join`, `--icon-radius`, `--icon-size`).

## 3. Start from the library

Call `get_feima_design_icons` with `names` (or `search` for each idea) and your `stroke`. Use a library icon wherever one fits: it is already on the grid. Draw new ones only for what the library lacks (a product's own objects), on the same rules:

- `viewBox="0 0 24 24"`, `fill="none"`, `stroke="currentColor"`, the set's stroke width, cap and join on the root.
- Keep 1 unit of padding: draw inside the 22-unit live area.
- Keylines: a circle is 20 across, a square 18, a tall rectangle 16 × 20, a wide one 20 × 16, so different shapes look the same size.
- Horizontal and vertical lines on whole or half units, so they stay crisp at 24 px.
- No fills, text, filters or embedded pictures.

## 4. Files

Write one SVG per icon in a folder `icons-<name>/`, named by what it shows (`transfer.svg`, `card-freeze.svg`), and register each with kind `svg` and `svgRole: "icon"`. Then write:

- `sprite.svg`: every icon as a `<symbol id="…">`, for `<svg><use href="sprite.svg#transfer"/></svg>`.
- `specimen.html`: the set on a grid at 16, 24 and 48 px, on light and dark, with each name under it.

## 5. Check and fix

Run `check_feima_design_artifact` on one icon of the set: it checks the whole folder. Fix every finding: one stroke and one end style for all, lines on the grid, no icon heavier than the rest or reaching into the padding, nothing thinner than 1 px at 16 px. Look at the stage image: at 16 px each icon must still be recognisable.

## 6. Keep them with the style

Offer once to save the set with their design system: copy the SVG files into an `icons/` folder beside its DESIGN.md and set `--icon-set: custom` with the settings in its tokens.css. From then on `get_feima_design_icons` returns their own icons first, and design system exports carry them.

Icons from the library are Lucide (ISC licence): free to use, also commercially; keep the licence notice if they publish the set as a package.
