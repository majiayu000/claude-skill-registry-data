---
name: svg-designer
version: 1.1.2
description: Pure-vector SVG craft for brand marks, icons and diagrams - integer viewBox geometry, font-to-path outlining, evenodd cutouts, circular-crop avatar math, light/dark/mono variants, sanitized delivery, PNG export and stdlib SVG linting. Use when authoring, auditing, optimizing or exporting SVG logos, icons, badges or technical diagrams.
---

# SVG designer

Produces clean, deterministic, pure-vector SVG assets that scale from a 16 px favicon to print,
survive circular crops and dark grounds, and ship without hidden font or security traps.
Companion skills: [brand-identity-designer](../brand-identity-designer/SKILL.md) for identity
strategy and logo rounds, [mockup-kit](../../frontend/mockup-kit/SKILL.md) for comparison
galleries, [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) for accessible interface icons,
[motion-designer](../../frontend/motion-designer/SKILL.md) for SVG animation choreography, and
[social-post-designer](../social-post-designer/SKILL.md) for template usage. Code skeletons and
outlining notes live in [RECIPES.md](RECIPES.md).

## 1. Pure-vector master contract

Every canonical SVG master (logo, lockup, emblem, standalone badge) must be self-contained:

- **Explicit integer `viewBox`.** Always declare `viewBox="0 0 W H"` with positive integer
  dimensions; omit hard-coded `width`/`height` only when fluid sizing is desired, or set them
  to match the `viewBox` ratio so aspect ratio never distorts.
- **Zero `<text>` in delivered masters.** Outline every glyph into `<path>` geometry so renders
  stay identical across OSes, browsers, headless renderers and design tools with no font
  installed. Keep editable text only in working drafts or dynamic technical diagrams when
  explicitly intended (`--allow-text`).
- **Zero embedded rasters or external refs.** Reject `<image>`, `data:image/` URIs, external
  `@font-face`, CSS `@import`, or `http://`/`https://` `href` dependencies.
- **Zero editor bloat.** Strip `inkscape:*`, `sodipodi:*`, XML comments, unused `<defs>`,
  stray `id` attributes and empty `<g>` wrappers. Keep coordinate precision at 1-2 decimals.

## 2. Geometry, winding and stroke craft

- **Cutouts and counters.** Use `fill-rule="evenodd"` or opposite contour winding for hollow
  letter counters, rings and negative-space stamps so cutouts stay transparent on every ground
  (never paint a fake white patch over a counter).
- **Optical centering over bounding-box math.** Asymmetric glyphs, triangles and play/chevron
  marks appear shifted at their geometric center; nudge toward visual mass and verify at small
  pixel sizes.
- **Consistent corner grammar.** Reuse one bevel angle, corner radius or stroke cap across the
  vertical lockup, horizontal lockup and short mark so the family reads as one system.
- **Strokes on marks vs diagrams.** Outline strokes to filled paths in brand marks so weight
  scales predictably across renderers. Reserve `vector-effect="non-scaling-stroke"` for
  zoomable technical diagrams where thin line weight should remain constant.
- **Pixel-grid alignment for UI icons.** Snap vertical and horizontal stems on 16, 24 and 32 px
  icons to the integer grid (or half-pixel for odd stroke widths) to prevent blurry edges.

## 3. Small-size and circular-crop survival

- **Circular avatar safe math.** Social avatars crop squares into circles. On a `200x200`
  `viewBox`, keep an outer circular plate at `r <= 92` and keep inscribed strokes/marks inside
  72-76% of the diameter so corners never clip at 110, 48, 32 or 16 px.
- **Real-pixel testing.** Judge small marks at actual 1:1 pixel sizes (110, 48, 32 and 16 px),
  never zoomed in. Simplify fine notches or drop hairline accents that merge below 32 px.
- **Light, dark and 1-ink variants.** Ship explicit semantic hex fills for standalone brand
  masters (primary, dark-ground, 1-ink dark, 1-ink white) and use `currentColor` for UI icons
  so they inherit accessible text contrast.
- **Minimum width and clear space.** Record a minimum width and clear-space unit beside every
  master (for example, `1u` equal to the wordmark bar height or one quarter of the short-mark
  diameter).

## 4. Programmatic font-to-path outlining

- **Deterministic generators beat manual tracing.** When a lockup combines custom geometric
  paths with a wordmark, script the conversion from the bundled font file using `fonttools`
  (`DecomposingRecordingPen` + `SVGPathPen`) with `uharfbuzz` for shaping, or `opentype.js` in
  JS, so the master rebuilds reproducibly across `.woff2`, `.otf` (CFF), `.ttf` and `.woff`.
  Avoid hand-rolling WOFF1 `glyf` parsers, which break on `.woff2`, CFF/OTF, composite glyphs
  (accented Latin) and off-curve start points and drop kerning.
- **Preserve contour and shaping fidelity.** Decompose composite glyphs, shape with `uharfbuzz`
  for `GPOS`/`kern` kerning and ligatures, flip the font Y-axis into SVG space, and normalize
  final coordinates to the target `viewBox`.
- **Keep the build step close to the repo.** Commit the generator script and run it via the
  repo task runner whenever copy, tracking or colour tokens change. Skeleton notes in
  [RECIPES.md](RECIPES.md).

## 5. Delivery, accessibility and security

- **Choose the right embedding mode.** Use `<img>` for standalone cached logos and static
  illustrations, inline `<svg>` only when CSS styling (`currentColor`), animation or dynamic
  tokens are needed, and `<symbol>` sprites when reusing many monochrome icons.
- **Accessible labeling and ID hygiene.** Decorative icons inside labeled controls carry
  `aria-hidden="true" focusable="false"`. Meaningful standalone graphics carry `role="img"`
  plus a concise `<title>` without static `id` attributes inside canonical masters (on `<img>`,
  use `alt`). When inlining the same SVG multiple times or embedding `<defs>` IDs (`clipPath`,
  `mask`, `linearGradient`, `aria-labelledby`), scope or hash every `id` and `#ref` per
  instance (for example React `useId()`), because duplicate DOM IDs break `aria-labelledby` and
  duplicate `<defs>` IDs blank every visible copy if the first instance is `display: none`.
- **Sanitize untrusted SVG and isolate direct serving.** Treat uploaded or third-party SVGs as
  active documents. Strip `<script>`, `on*` event attributes, `data:`/`javascript:`/`vbscript:`
  URIs, `<!DOCTYPE>`/`<!ENTITY>`, `<?xml-stylesheet?>`, `<animate>`/`<set>`, `<foreignObject>`,
  CSS `@import`/`@font-face` and non-fragment `href`/`url()` references before storing or
  serving. Never inject raw untrusted SVG with `innerHTML`. Because `<img>` isolates SVG only
  while embedded, serve directly navigated uploaded/untrusted `.svg` files from a separate
  sandboxed origin or send `Content-Security-Policy: default-src 'none'; sandbox` with
  `X-Content-Type-Options: nosniff` (or `Content-Disposition: attachment`).

## 6. Deterministic raster export and verification

- **Rasterize from the SVG master.** Export PNG sizes (such as 1024, 512, 320, 32 and 16 px
  with transparent backgrounds where needed) directly via headless Chromium (Playwright) or
  Resvg using exact pixel viewports and integer scale factors. Never upscale a raster.
- **Lint every master before handoff.** Run:

```sh
python3 scripts/check_svg.py path/to/logos
```

- Pass `--allow-text` only for non-master working drafts or text-labeled diagrams, and
  `--allow-external` only when external namespaces or references are deliberately required.
  Full rasterizer and verification snippets live in [RECIPES.md](RECIPES.md).

## Cross-skill ties

- [brand-identity-designer](../brand-identity-designer/SKILL.md) - identity audit, token roles,
  four logo roles, contrast checks and ADR handoff.
- [mockup-kit](../../frontend/mockup-kit/SKILL.md) - dated comparison pages for mark variants
  and real-pixel previews.
- [ui-ux-architect](../../frontend/ui-ux-architect/SKILL.md) - icon contrast (3:1 SC 1.4.11) and focus/a11y
  rules in interactive UI.
- [motion-designer](../../frontend/motion-designer/SKILL.md) - stroke-draw (`pathLength="1"`) and
  `transform-box: fill-box` SVG animation discipline.
- [social-post-designer](../social-post-designer/SKILL.md) - inline/exported logo use inside
  post templates and avatars.

## Out of scope

- Full brand strategy, palette selection, naming and ADRs: use `brand-identity-designer`.
- Web/SVG animation choreography and motion tokens: use `motion-designer`.
- Photo cutouts and raster background removal: handle in a raster photo pipeline, not SVG.
