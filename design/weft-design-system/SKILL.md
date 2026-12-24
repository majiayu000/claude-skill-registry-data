---
name: weft-design-system
description: Set up, audit or extend a weft project's design system (root CSS variables, shared classes, components, icons and W3C design tokens). Use when the user asks for tokens, a style guide, a theme, dark mode, a component library, consistent styles, or to import styles or tokens from another project or a tokens.json file.
---

# Growing a weft design system

A weft project's design system is its **root CSS** (variables in `:root` and shared classes, with states, nesting and
`@media`), its **components** (reusable layer trees whose instances follow edits) and its **icons**. Every change
restyles every layer that uses it, on every screen.

## Look first

- `search_design_system({ query: "" })` lists everything; narrow with a query ("color", "space", "button") or
  `kinds: ["variables" | "classes" | "components" | "icons"]`.
- `root_css({ action: "get", format: "summary" })` adds per-class usage and the unused classes and variables.

## Choosing the values

A design system makes a direction consistent; it doesn't supply one. Before writing tokens for a new project, settle
the direction as stage 2 of `weft-design` describes (with `frontend-design`'s plan, and `ui-ux-pro-max` data when
useful), then turn it into variables:

- Colour: a neutral ramp for surfaces and text, one accent, and status colours, each with an `on-` colour that
  passes 4.5:1. Tint neutrals towards the palette rather than using pure grey.
- Type: one or two families added with `fonts({ action: "add", family })`, and a modular scale of 5–7 steps
  (`--font-size-*`) with matching line heights; display sizes tighter, body near 1.5.
- Space: one scale (`--space-1` … `--space-10` on a 4 or 8px base); radii and shadows in two or three steps that
  differ by hierarchy, not one value for everything.
- Motion: `--duration-fast` / `--duration-base` / `--duration-slow` (about 120 / 220 / 400ms) and `--ease-out` /
  `--ease-in-out` curves, chosen with `animation-principles` (`references/10-by-time-scale/`).
- `ui-ux-pro-max` can print a starting token set:
  `python3 scripts/search.py "<product type> <tone>" --design-system --tokens css` from its folder. Rename its
  variables to this project's names and revise anything generic before importing it.
- Record the decisions in the project's Design.md (`design_docs`) so later work follows them.

## Tokens

- Name variables by role, not value: `--color-primary`, `--color-text-muted`, `--space-4`, `--radius-md`,
  `--font-size-body`, `--shadow-1`.
- Add or change them in one call: `root_css({ action: "update", css: ":root { --color-primary: #0f62fe; --space-4: 16px; }" })`.
  `null` removes one through the structured form: `root_css({ action: "update", vars: { "--old": null } })`.
- Dark mode: `@media (prefers-color-scheme: dark) { :root { --color-bg: #0a0b0d; } }`.
- W3C design tokens: `root_css({ action: "export_tokens" })` returns tokens.json;
  `root_css({ action: "import_tokens", tokens, mode: "merge" | "replace" })` reads one in.
- From another project: `root_css({ action: "import", sourceProjectId, varsOnly, classes })`.

## Classes & Motion

- One class per repeated pattern (`.card`, `.btn`, `.btn--primary`), built from variables only (including `--duration-*` and `--ease-*` tokens).
- States, breakpoints, `@starting-style`, and animations live in the class; `@keyframes` and `@property` sit alongside `:root` and classes in `root_css`:
  `@keyframes fadeUp { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } } .card { animation: fadeUp var(--duration-base, 0.3s) var(--ease-out, ease) both; &:hover { … } @media (prefers-reduced-motion: reduce) { animation: none; transition: none; } }`.
- When two layers repeat the same inline styles, move them into a class and swap the layers over with
  `manage_nodes({ action: "update_matching", … addClasses, styles })`.

## Components and icons

- `components({ action: "create", name, nodeId })` turns a finished layer into a component (it becomes the first instance), or
  `components({ action: "create", name, html })` with `data-slot="title"` for the parts instances may override.
- `components({ action: "instantiate", component, parentId, overrides })` places one; `components({ action: "update", component, patch })` changes every instance.
- `icons({ action: "register", icons: [{ name, svg }] })` once, then `<icon name="…" />` anywhere in `write_html`.

## Check

Review a system with `../ui-ux-pro-max/references/pro-rules.md` (light/dark contrast, layout and spacing) and
`impeccable`'s `reference/extract.md` (what deserves to become a token or component).

`write_html` and `update_styles` return lint hints when a layer uses a raw colour, spacing, radius or font size that
should be a variable; `audit_artboard({ nodeIds, checkContrast: true })` checks contrast. Fix them by pointing the
layers at variables or classes, not by hand-editing each layer.
