---
name: weft-illustrations
description: Create reusable monochrome ink or multi-color vector SVG illustrations in Weft's Vector Store and insert them directly into website artboards via MCP. Use whenever a user asks to illustrate, draw, trace, vectorize, or refine a reusable SVG illustration, mascot, spot graphic, or hero artwork.
---

# Weft Vector Store (`art-struct/1.0` & SVG)

Use Weft's Vector Store and `art-struct/1.0` compiler to create clean, scalable **monochrome ink** (`editorial-ink`) or **multi-color editorial vector** (`editorial-color` / `spot-vector` / `hero-vector`) SVG illustrations, then insert them directly as editable `<svg>` DOM onto any website artboard.

> Use `weft-vector` when building or sculpting `<svg>` layers, Boolean operations, or Bezier handles directly on a website artboard (`write_html`, `boolean_nodes`, `edit_path`, `icons`). Use `weft-illustrations` for Store-backed vector art, raster-to-SVG tracing, or parameterized `art-struct/1.0` compositions shared across projects.

Call `illustrations({ action: "list" })` first to avoid duplicating existing assets in the Store.

---

## Vector Creation Workflows

1. **Direct clean `<svg>` (`svgMarkup`) — Best for custom hand-crafted vectors (with or without color):**
   - When you want full control over smooth cubic curves, rounded caps, gradients, or multi-color editorial characters (e.g. curly hair, glasses, apparel, spot icons), build a clean self-contained `<svg>` string and pass `svgMarkup` directly to `illustration_create` (pass `insert: true` with optional `parentId` / `maxWidth` to save and insert in one call; `previewSvg` is omitted by default to save tokens unless `includeSvg: true`):
     ```json
     illustration_create({
       "name": "Curly Reader (Color)",
       "svgMarkup": "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 400 400\" width=\"400\" height=\"400\">...</svg>",
       "insert": true,
       "parentId": "<artboardId>",
       "maxWidth": 520
     })
     ```
   - Automatically detects monochrome vs multi-color palettes, wraps a companion `art-struct/1.0` spec, saves as `kind: "vector"` in the Vector Store, and updates open editors live. Pass `illustrationId` to replace an existing Store item in place.

2. **Pixel-accurate vectorization (`traceImagePath` / `traceImageData`):**
   - Monochrome ink linework (**without color**, clean B&W `evenodd` cutouts; tune `traceThreshold` `1..254`, `traceInkColor`, `transparent`):
     ```json
     illustration_create({
       "name": "Curly Reader Ink",
       "traceImagePath": "C:/path/to/sketch.png",
       "traceMode": "mono",
       "traceThreshold": 140,
       "transparent": true
     })
     ```
   - Multi-color editorial vectors (**with color**, quantized flat palette layers or locked `tracePalette` hex list + crisp ink contours):
     ```json
     illustration_create({
       "name": "Curly Reader Color",
       "traceImagePath": "C:/path/to/artwork.png",
       "traceMode": "color",
       "traceColors": 6,
       "traceDespeckle": 4,
       "traceCurveFit": true,
       "transparent": true
     })
     ```

3. **Structured `art-struct/1.0` presets, dry-run validation & surgical patching:**
   - Start from `"editorial-color"`, `"editorial-ink"`, `"spot-vector"`, or `"hero-vector"` (or supply a custom `spec`):
     ```json
     illustration_create({
       "preset": "editorial-color",
       "name": "Hero Vector",
       "width": 1440,
       "height": 800,
       "transparent": true
     })
     ```
   - Dry-run custom specs with `illustrations({ action: "validate", spec })` before saving.
   - Inspect structure, grayscale values, or compiled artwork via `illustrations({ action: "get", illustrationId, mode: "structure" | "value" | "artwork" })`.
   - Refine individual elements without regenerating the whole artwork using `illustrations({ action: "patch", illustrationId, ops, baseRev, strict })` (`ops` with ID predicates like `/layout/actors[@id='focal-subject']/fill`).

4. **Compile & place onto a website artboard (`illustrations`):**
   - Compile and insert in one call for `art-struct/1.0` Store items:
     ```json
     illustrations({
       "action": "compile",
       "illustrationId": "il-...",
       "insert": true,
       "parentId": "<artboardId>",
       "maxWidth": 520
     })
     ```
   - Or insert any Store item directly via `illustrations({ action: "insert", illustrationId, parentId, maxWidth })`.
   - Verify rendered quality on the website with `get_screenshot({ nodeIds })` and `audit_artboard({ nodeIds })`, then call `agent_session({ action: "finish" })`.

---

## Vector `art-struct/1.0` Rules

- Styles: `"editorial-ink"` (monochrome ink), `"editorial-color"` (multi-color flat vector + ink strokes), `"flat-vector"`, `"duotone-vector"`, or `"painterly-vector"`.
- Coordinates in `art-struct/1.0` (`bounds`, `points`, `pathD`) are normalized `0.0..1.0` relative to `frame.width x frame.height` (range `64..8192`).
- Use `fillRule: "evenodd"` for multi-loop ink paths with inner cutouts, and explicit `stroke`, `strokeWidth`, and `strokeLinecap: "round"` for crisp editorial linework.
- Keep `intent.climaxNode` `contrastBudget` at least `0.05` higher than non-focal nodes when `enforceContrastHierarchy` is enabled.
