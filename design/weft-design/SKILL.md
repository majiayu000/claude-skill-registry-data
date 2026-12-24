---
name: weft-design
description: Design screens, pages or components on the weft canvas through its MCP tools. Use when the user asks to design, mock up, lay out or redesign a screen, landing page, app view, dashboard or component in weft, or to change something already on the canvas.
---

# Designing on the weft canvas

weft is a live HTML/CSS canvas. Every layer is a real DOM node, styled by the project's shared root CSS (variables
and classes) plus inline overrides. You work through the `weft` MCP server; the user watches the canvas update live.

Using the tools correctly is not the same as designing well. A screen that is valid, token-based and passes
`audit_artboard` can still look like every other generated page. This skill therefore runs every new screen through
three stages, **direction → build → critique**, and borrows the judgment for them from the design skills bundled in
this plugin.

## Design companions

| Skill (in this plugin) | Use it for | Read |
|---|---|---|
| `frontend-design` | A point of view: grounding the design in its subject, the plan, the list of generated-looking defaults to avoid, restraint, copy | `../frontend-design/SKILL.md`, all of it, before any new screen |
| `impeccable` | Modes, the craft floor (checks and refusals), critique and focused passes (layout, typeset, colorize, polish, bolder, quieter) | `../impeccable/reference/craft-floor.md` before writing; other playbooks on demand |
| `ui-ux-pro-max` | Data: palettes, font pairings and styles per product type; UX rules; the pre-delivery checklist | `../ui-ux-pro-max/references/pro-rules.md`; its search script below |
| `animation-principles` | Motion: what to animate, how long, which easing | `../animation-principles/SKILL.md`, then one or two topics |

These skills were written for coding agents that edit source files and run a browser. In weft, translate them:

- "Write the code" means `write_html`, `update_styles` and `update_node`; every shared style, `@keyframes` and
  `@media` rule goes into `root_css`.
- "Take a screenshot" means `get_screenshot({ nodeIds, widths })`; the mechanical checks are `audit_artboard`.
- `DESIGN.md` and `PRODUCT.md` mean the project's Design.md (`design_docs`, see `linkedDesignDoc` in `get_basic_info`).
- Fonts come from `fonts({ action: "add", family })` (Google Fonts) and are used by the `cssFamily` it returns.
- Skip `impeccable`'s setup step and engine commands (`scripts/impeccable context`, `shot`, `live`, `font-fetch`,
  hooks): weft already supplies the project context, rendering and font loading. Use its reference playbooks directly.
- Ignore stack detection and framework advice (React, Tailwind, GSAP code); weft is plain HTML and CSS.

## 1. Orient

1. `get_basic_info()`: the open project, its pages, the artboards on the current page, fonts, open comments and
   `linkedDesignDoc`. If a Design.md is linked, `design_docs({ action: "get", name })` and follow it strictly: it
   replaces stage 2 except for anything it leaves open. `get_guide({ topic })` only when you need syntax or rules.
2. `inspect_nodes()` (with no arguments) when the request says "this", "here" or "the selected…".
3. `search_design_system({ query })` for each kind of thing you will need (for example "primary", "radius", "button",
   "card", "arrow"). Reuse what exists: `var(--name)` for variables, `class="name"` for classes, components through
   `components({ action: "instantiate", … })`, icons as `<icon name="…" />`. Only invent what is missing.

Small edits to an existing screen (a colour, a label, one section in the current style) skip stage 2: keep the
incumbent look, read the craft floor, make the change, then run stage 4 on what you touched.

## 2. Direction (new screens, new projects, redesigns)

1. **Brief.** Name the subject, the audience, the screen's one primary job and its `impeccable` mode (Persuade:
   landing, pricing; Operate: apps, dashboards, tools; Read: docs, articles; Experience: portfolios, showcases). If the
   request doesn't say, propose them in one line and carry on; the user can redirect you on the canvas.
2. **Starting data (optional).** For a product category you don't know well, run the bundled search from this
   plugin's `skills/ui-ux-pro-max` folder:
   `python3 scripts/search.py "<product type> <industry> <tone>" --design-system --tokens css`
   (`--domain typography`, `--domain color` or `--domain landing` for one concern). Treat the answer as the category's
   baseline, the thing to depart from deliberately, not as the design.
3. **Plan**, following `frontend-design`: 4–6 named colours with hex values, one or two typefaces with their roles
   and a type scale, a layout concept with a small ASCII wireframe and its alignment, and the principles that make this
   screen specific. Pick the one memorable element and keep everything around it quiet.
4. **Challenge the plan.** Compare it with `frontend-design`'s list of generated-looking defaults and the "Refuse" list
   in `impeccable`'s craft floor. Rewrite any part you would have produced for any similar brief, and say in one line
   what you changed. The user's own words always win over these lists.
5. **Commit it.** Add the fonts (`fonts({ action: "add", family })`), then write the whole token system in one
   `root_css({ action: "update", css })`: colour roles, type scale, spacing scale, radii, shadows, `--duration-*` and
   `--ease-*`, plus the shared classes you already know you need (see `weft-design-system`). For a new project with
   no Design.md, save the plan with `design_docs({ action: "create", name, content })` and attach it with
   `design_docs({ action: "link", name })`, so later screens and sessions keep the same world.

## 3. Build

Read `../impeccable/reference/craft-floor.md` before the first `write_html`.

1. New screen: `create_artboard({ name, pageName, width, height: "fit-content", styles: { backgroundColor: "var(--color-bg)" } })` (`pageName` finds or creates the page; pass optional `html` to scaffold & populate in one call). Mobile is 390 wide, desktop 1280+.
2. Add any further variables, classes and animations in one `root_css({ action: "update", css })` call (real CSS with
   nesting, states, `@keyframes`, `@starting-style`, `@property` and `@media`, including
   `@media (prefers-reduced-motion: reduce)`).
3. Write larger screens section by section (`write_html({ parentId, html })`, about 10–40 layers per section; optionally announce with `agent_session({ action: "start_section", parentId, name, height })`):
   - Open with the most characteristic thing in the subject's world, not a default hero.
   - Use flexbox and gap for layout, not absolute positioning. Keep text measure under about 75 characters.
     Fixed-size compositions (posters, covers, social images) are the exception: there, layering art behind and
     over text with `position: absolute` and `z-index` is the design, and `audit_artboard` will report those
     overlaps and the bleed off the edge as expected.
   - Headings, paragraphs and lists keep the browser's default margins on the canvas: set `margin: 0` in their
     classes and space them with `gap`, or a big `h1` pushes everything below it down.
   - Write real, specific copy in the product's language; buttons say what they do.
   - Name layers with `data-name="…"`. Colours, type and spacing come from `var(--…)`.
   - Repeated parts: write one, check it, then repeat it or make it a component (`components({ action: "create", … })`).
   - Use real icons (`icons`, `<icon name="…" />`) or authored SVG, never emoji or Unicode glyphs.
4. After the first section, take one `get_screenshot({ nodeIds: [artboardId] })` and compare it with the plan before
   writing the rest. Don't screenshot every section.
5. Motion: only where it answers an action, plus at most one orchestrated moment per screen. Pick timing and easing
   from `animation-principles` and put it in the classes with a reduced-motion fallback.
   - weft strips scripts, so build reveals in CSS. To make an image build up (paint in, draw itself, assemble from
     pieces), prepare it as ordered transparent layers outside weft, upload them as assets, stack them in one
     positioned group as `<img>` layers sharing one animated class, and stagger them with inline `animation-delay`.
     Every layer in place gives the finished image, so reduced motion (`animation: none`) shows the final state.
   - Image work weft doesn't do (cutting a subject out, stylising a photo) happens in a script; upload the result
     with `assets` or the canvas's `/api/assets` endpoint and use the returned URL.
   - Check motion with `export({ format: "video", nodeId, duration, fps })` and look at a few frames; a screenshot
     shows only the end state.

## 4. Critique and finish

1. `get_screenshot({ nodeIds: [artboardId], widths })` at each target width, and `audit_artboard({ nodeIds, checkContrast: true })`.
2. Critique the render as a reviewer would, not as its author:
   - the Verify list in `impeccable`'s craft floor (contrast, depth, spacing, type, motion, states, copy, coverage);
   - the pre-delivery checklist in `../ui-ux-pro-max/references/pro-rules.md`;
   - `frontend-design`'s test: does any part read as a default rather than a choice for this brief? Remove one
     accessory.
   For a fuller review or a stuck screen, use `weft-review`, which runs `impeccable`'s critique.
3. Fix everything found in one batched call (`update_styles`, `update_node({ updates })`, `root_css`), preferring the
   shared class or variable over each layer. Screenshot once more.
4. `agent_session({ action: "select", nodeIds })` to show the user the result, then `agent_session({ action: "finish" })`.
5. Questions or choices for the user: `comments({ action: "create", nodeId, text })` pins them on the layer they're about.

## Edit

- Batch every change into one call: `update_styles({ updates: [{ nodeIds: [id], styles: { … } }, …] })` (each entry
  takes a `nodeIds` array), or `update_node({ updates: [{ nodeId, text, name, addClasses, attrs: { src, alt }, … }] })`
  for text, names, classes and attributes (`attrs`, for example to swap an image's `src`). Use `manage_nodes` with `action: "move"`, `"duplicate"`, `"delete"`, or `"update_matching"`.
- Rebuild a layer in place: `write_html({ targetNodeId, mode: "replace", html })`.
- Absolutely positioned layers: `manage_nodes({ action: "align", nodeIds, align })` (left, center, right, top, middle, bottom,
  distribute-h, distribute-v, tidy) instead of working out left/top yourself.
- Focused passes on an existing screen: read the matching `impeccable` playbook (`reference/layout.md`, `typeset.md`,
  `colorize.md`, `bolder.md`, `quieter.md`, `distill.md`, `polish.md`) and apply it through the tools above.
- Vector shapes: `boolean_nodes({ nodeIds, op })` with union, subtract (first minus the rest), intersect or
  difference; `op: "flatten"` makes one plain path; `op: "split"` breaks a path apart.
- Draw new vectors with `write_html` (`<svg viewBox="…"><path d="…" /></svg>`). Reshape existing ones point by point:
  `edit_path({ nodeId })` lists the points, then `edit_path({ nodeId, edits: [{ op: "move", index, x, y }, { op: "mode",
  index, mode: "mirrored" }, { op: "insert", x, y }, …] })` moves, smooths, adds or deletes points in one step. For multi-part canvas vectors and Booleans see `weft-vector`; for reusable or traced Vector Store SVGs (`illustration_create`, `illustrations`), see `weft-illustrations`.
- Detach a component instance: `update_node({ nodeId, detachComponent: true })`.
- `history({ action: "undo" })` takes back only your own last step. Use `checkpoints({ action: "save", name })` before a big rewrite.
