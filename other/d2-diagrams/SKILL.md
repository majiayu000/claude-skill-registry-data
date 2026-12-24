---
name: d2-diagrams
description: >-
  Draw diagrams with D2 (d2lang.com) that read well where they are published: pick the layout engine
  for the shape of the diagram, style it with classes, place icons, render it with a pinned D2 and the
  page's own fonts, and look at the result before calling it done. Carries what was verified about
  D2 0.9.0 and what was tried for the spin-stack blog. Use when asked to make, restyle or compare a
  diagram in D2, or to decide whether D2 fits a figure at all.
---

# D2 diagrams

D2 turns a text description into an SVG. It is good at structure (what connects to what, what sits
inside what) and leaves the placement to a layout engine. That trade is the whole decision: when the
placement *is* the message (a timeline, a chart, a hand-off over time, a figure with a deliberate
composition), a hand-written SVG wins; when the structure is the message (an architecture, a
pipeline, who calls whom), D2 is faster and stays correct as the diagram changes.

**Read the docs before writing D2, never from memory.** Syntax and engine capabilities changed
between releases (TALA became open source and bundled in 0.9.0). Before using a keyword, check its
page on d2lang.com/tour, and run `d2 layout <engine>` and `d2 themes` with the pinned binary. The
facts in `references/d2-0.9.md` were checked against the docs and the binary on 2026-11-19;
recheck them when the pin moves.

## Workflow

1. **Decide whether D2 fits.** Name what the reader should see at a glance. If it depends on exact
   positions, proportions or time on an axis, stop and use the page's hand-drawn SVG tooling.
2. **Know where it will be shown.** The column width it is scaled into, the smallest readable type
   there, light/dark background, and what else renders it (a PNG for social cards through librsvg
   or sharp is common). A diagram 2,000 units wide in a 960 px column shows its text at half size.
3. **Pin and fetch D2** with `scripts/render.sh` (it verifies the release's SHA-256). Same version
   as the other repositories that render D2: in spin-stack, `ami/versions.yaml` names it.
4. **Choose the engine** for the shape (table in `references/d2-0.9.md`):
   - TALA when containers need their own direction, or a shape must sit `near` another one.
   - ELK when one global direction is enough and containers need a width or height.
   - dagre for small, simple, single-direction graphs.
   - A grid (`grid-rows`/`grid-columns`) when the arrangement must be fixed: the engine does not
     move grid cells.
5. **Write it with classes**, one per kind of thing, colours from the page's palette, never ad hoc
   per node. Connections styled once with a glob (`(** -> **)[*].style...`).
   For a look that reads well, start from the recipe in `references/d2-0.9.md` ("A look that
   reads well"): borderless raised actors, tinted pills for the rest, colour in the text, the
   explanation in a note beside its node rather than inside the box.
6. **Render, then look.** Rasterize with the same renderer the page's pipeline uses
   (`rsvg-convert` for librsvg) and read the PNG. Check: overall width against the column, label
   overlaps, empty quadrants, icons inflating boxes, fonts actually applied.
7. **Iterate on structure before style.** Most problems are layout: engine, direction, grid. Fonts
   and colours last.
8. **Record what was tried** in `references/spin-stack-blog.md` (or the equivalent for another
   project): the variant, the command, what it looked like, why it was kept or dropped.

## Hard-won rules

- Direction inside a container is honoured only by TALA. With dagre or ELK it is ignored and the
  global direction wins: ELK stacked a two-row pipeline into one 1280×3424 column.
- Put an icon's position on it: `icon.near: top-left` (or an `outside-*` value). A centred icon
  makes the engine grow the box around it.
- Larger `font-size` does not make a laid-out diagram more readable in a fixed column: the engine
  grows the whole drawing in proportion. Reduce what is drawn, or fix the arrangement with a grid.
- `stroke-width` is an integer from 1 to 15; a fraction is rejected at compile time.
- D2 embeds custom fonts with `@font-face`. librsvg (and sharp, which uses it) ignores them and falls
  back to a system font: a PNG made that way does not show the page's font even when the browser
  does. If PNGs matter, install the font where librsvg runs, or accept the fallback.
- Markdown labels (`|md ...|`) render through `foreignObject`. librsvg cuts and unstyles them. Avoid
  them when a PNG is made from the SVG.
- In zsh an unquoted `$FLAGS` is not split into words: pass fonts as `D2_FONT_*` environment
  variables (or an array), not as a string of flags.
- Flags and environment variables override `vars.d2-config`.
- A layout engine with seeds (TALA: `--tala-seeds`, default 1,2,3) is deterministic for the same
  seeds and input: pin them when a diff of the SVG should mean a change of the diagram.

## Files

- `references/d2-0.9.md`: engines, grids, positions, styles, themes, fonts, CLI flags, as verified.
- `references/spin-stack-blog.md`: the blog's constraints, its palette, the variants tried for one
  figure and how each looked, and where to pick up.
- `scripts/render.sh`: fetch the pinned D2 (checksum-verified), render one `.d2` with given fonts,
  engine and sketch mode, and rasterize a PNG preview.
- `examples/supply-chain.d2`: the spin-stack blog's supply-chain figure in D2, the best variant so
  far (TALA, classes, icons placed top-left).
