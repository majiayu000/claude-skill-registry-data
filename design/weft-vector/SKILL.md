---
name: weft-vector
description: Design, combine, and refine vector illustrations, logos, icons, badges, and Bezier paths on the weft canvas using write_html, boolean_nodes, edit_path, manage_nodes, and icons. Use when the user asks to create vector illustrations, design a logo or mark, draw custom icons or shapes, run boolean operations (union, subtract, intersect, difference, flatten, split), or edit path points and Bezier handles.
---

# Vector designing in weft

weft vectors are real `<svg>` layers styled and measured on the canvas, backed by a server-side Boolean engine (`boolean_nodes`) and point-by-point Bezier editor (`edit_path`). Use them to build crisp logos, icons, badges, diagrams, and layered vector illustrations.

## Workflow by artifact

- **Logos & brand marks**: Start on a clean square grid (e.g. `viewBox="0 0 64 64"`), build primitives with `write_html` or sculpt compound silhouettes with `boolean_nodes` (`subtract` / `union`) + `edit_path`, test light and dark stages plus `16px / 24px / 36px` legibility in `get_screenshot`, and register the finished mark with `icons`.
- **Illustrations & multi-part scenes**: Compose layered shapes inside a shared `<svg>` (or positioned `<svg>` layers inside a frame) from back to front using named `<g>` / shape layers (`data-name="…"`). Sculpt organic curves with `edit_path` (`mode: "mirrored"` or `"asymmetric"` + `handles`), align/distribute repeated elements with `manage_nodes({ action: "align", … })`, and flatten finished Boolean cutouts once their silhouette is locked.
- **UI icons**: Keep strokes and corner radii consistent on a shared viewBox (e.g. `24×24`), then call `icons({ action: "register", … })` once and reuse `<icon name="…" />` across artboards.

## 1. Draw shapes cleanly (`write_html`)

- Allowed SVG tags inside `<svg>`: `g`, `path`, `circle`, `rect`, `ellipse`, `line`, `polyline`, `polygon`, `defs`, `linearGradient`, `radialGradient`, `stop`, `filter`, `feGaussianBlur`, `clipPath`, `mask` (`<stop>` inside gradients, `<feGaussianBlur>` inside `<filter>`). Never nest HTML inside `<svg>` or SVG shapes outside `<svg>`/`<g>`/`<defs>`/`<clipPath>`/`<mask>`.
- Use presentation attributes (`viewBox`, `width`, `height`, `d`, `fill`, `stroke`, `stroke-width`, `stroke-linecap`, `stroke-linejoin`, `fill-rule`, `opacity`, `cx`, `cy`, `r`, `rx`, `ry`, `x`, `y`, `points`, `offset`, `stop-color`, `stop-opacity`, `stdDeviation`, `filter`, `clip-path`, `mask`) plus local fragment references `url(#id)` for `<defs>` gradients, filters, clip paths, and masks. Never use external `url()` or `href`.
- Keep gradients/filters for static artwork; `boolean_nodes` (`union`/`subtract`/`intersect`/`difference`/`flatten`) and `edit_path` operate on vector geometry (`path`, `circle`, `rect`, `ellipse`, `line`, `polygon`). For reusable raster-traced or `art-struct/1.0` Store illustrations, see `weft-illustrations`.
- Name layers with `data-name="…"`.
- When preparing shapes to align or combine, place them inside a shared frame with `position: absolute; left: …px; top: …px; width: …px; height: …px`, and line them up first with `manage_nodes({ action: "align", nodeIds, align, to })` (`left`, `center`, `right`, `top`, `middle`, `bottom`, `distribute-h`, `distribute-v`, `tidy`).

## 2. Combine, flatten, and split (`boolean_nodes`)

- **Combine 2+ layers**: `boolean_nodes({ nodeIds: [baseId, …], op: "union" | "subtract" | "intersect" | "difference" })`.
  - Sources can be `<svg>` layers, shape elements inside them, or empty styled `<div>` boxes (background + `border-radius` become a rounded rectangle).
  - Order matters: `subtract` cuts subsequent layers out of the **first** layer, and the result inherits the first layer's paint and parent.
  - Creates one live Boolean `<svg>` containing `<g data-bool="…">` (hidden named sources + visible `<path data-bool-role="result">`) and returns `{ id, resultId }`.
- **Flatten (1 layer)**: `boolean_nodes({ nodeIds: [id], op: "flatten" })` bakes a live Boolean into one plain `<path>`, or converts `rect`/`ellipse`/`circle`/`line`/`polygon` into `<path>`.
- **Split (1 layer)**: `boolean_nodes({ nodeIds: [id], op: "split" })` breaks a multi-subpath path into separate `<svg>` layers (returns `{ ids }`).

## 3. Edit points and Bezier handles (`edit_path`)

1. **Read first**: `edit_path({ nodeId })` lists `{ nodeId, svgId, subpaths, d, viewBox, scale? }` with each point's `index`, `x`, `y`, `mode`, and relative `in` / `out` handles in `viewBox` units.
   - `nodeId` can be a `<path>`, a primitive shape (converted to `<path>` on edit), or an `<svg>`/`<g>` with **one** visible shape.
   - A Boolean's `resultId` cannot be edited directly: either edit a hidden source path (found via `inspect_nodes({ nodeId, include: ["children"] })` on `<g data-bool>`, which recalculates `resultId` automatically) or `flatten` first.
2. **Apply batched edits in one undo step**: `edit_path({ nodeId, edits: […] })` runs edits sequentially (each sees the previous result) and automatically refits the `<svg>` `viewBox` and frame bounds:
   - `move`: `{ op: "move", index, x, y }` or `{ op: "move", index, dx, dy }` (optional `subpath`, default `0`)
   - `mode`: `{ op: "mode", index, mode: "straight" | "mirrored" | "asymmetric" | "independent" }` (`mirrored` on a corner adds smooth handles)
   - `handles`: `{ op: "handles", index, in: { x, y } | null, out: { x, y } | null }` (`null` removes a handle)
   - `insert`: `{ op: "insert", x, y }` (nearest point on curve) or `{ op: "insert", index, t }` (`0..1` on segment `index`, preserving curve shape)
   - `add` / `delete`: `{ op: "add", index, x, y }` (after `index`) / `{ op: "delete", index }`
   - `close` / `open`, `add_subpath` (`{ op: "add_subpath", points: [[x, y], …], closed }`), `delete_subpath` (`{ op: "delete_subpath", subpath }`)

## 4. Reuse, verify, and finish

- For marks or icons used more than once, register them once with `icons({ action: "register", icons: [{ name, svg }] })` and reference `<icon name="…" />` in `write_html` (deduplicated as `<symbol>`/`<use>` on export).
- Check silhouette and small-scale legibility (e.g. `16px`, `32px`, and hero size) with `get_screenshot({ nodeIds })` and `audit_artboard({ nodeIds })`.
- Use `history({ action: "undo" })` to revert your last step, `agent_session({ action: "select", nodeIds })` to focus the result, and `agent_session({ action: "finish" })`.
