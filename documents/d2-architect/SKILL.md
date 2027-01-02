---
name: d2-architect
version: 1.2.1
description: "Diagrams-as-code standards: D2 0.12 .d2 sources rendered to committed SVG or PNG (ELK/dagre layout, frames, classes) for standalone or complex diagrams; inline Mermaid fences for Markdown, where GitHub renders fences in place and .mmd file views natively. Use when creating, rendering, or reviewing .d2, .mmd or Mermaid diagrams or diagram render tasks."
---

# D2 Architect

Conventions for diagrams that live in git: readable sources, rendered artifacts, and the
right rendering surface for each audience. GitHub renders three things natively and one
never, and picking the right surface is most of this skill:

| Need | Surface | GitHub behavior |
|---|---|---|
| Diagram belongs to a doc page | Inline fenced `mermaid` block in the Markdown | Rendered in place (md files, issues, PRs, wikis) |
| Diagram browsed on its own | `.mmd` / `.mermaid` file committed to the repo | Rendered as the file view; cannot be embedded in a page |
| Complex layout, frames, styling, or embed plus rich graphics | `.d2` source plus committed rendered `.svg` | Not rendered; the committed SVG is what displays |

One diagram, one surface: never maintain the same diagram in both Mermaid and D2.

## 1. When to use

- **Use** D2 when the diagram has frames or swimlanes, many nodes, or must be embedded in
  a page with graphics GitHub cannot render from source. The rendered SVG is committed.
- **Use** Mermaid inline when the diagram belongs to a doc page and fits a flowchart or
  sequence diagram: zero toolchain, renders everywhere GitHub renders Markdown.
- **Use** a standalone `.mmd` when the diagram is browsed on its own and never needs to
  be embedded; GitHub renders the file view, no local tooling required.
- **Skip** diagramming anything a table or a bulleted list states better.

## 2. File conventions

- Sources live in the repo's `docs/diagrams/` (or equivalent docs folder); group into
  domain subfolders once diagrams grow. Render tasks should follow any depth.
- Commit the source and its rendered artifact together. Edit the source, never the SVG.
- Never gitignore the rendered `.svg`: on GitHub it is the only thing that displays.
- Pin the layout engine inside the `.d2` file so every machine renders the same graph.
- Keep a `README.md` index in `docs/diagrams/` once the folder grows past a handful of
  diagrams: one line per diagram (source -> artifact, what it shows), so the right one is
  findable without opening each.

## 3. D2 essentials

- `direction: right|down|left|up` at the root. A container's `direction` only matters
  when it differs from the default (`down`); setting `down` inside a frame is a no-op.
- Frames group stages (swimlanes); edges cross frames; an edge label is `a: b -> c: label`.
- `classes:` carry reusable styles (fill, font-color, stroke, bold); a node opts in with
  `class: primary`.
- Layout engines (both bundled): `dagre` (default, fast) and `elk` (Eclipse Layout
  Kernel, layered; usually narrower columns on flow-like graphs). Pin it in the file:
  `vars: { d2-config: { layout-engine: elk } }`.
- Some words are reserved in the edge grammar; `link` is the one that bites. If a node
  name fails to compile, rename it (`link` -> `manifest` is the classic trap).

## 4. Render and verify

- Render with the repo's diagram task or the CLI directly: `d2 in.d2 out.svg`. PNG works
  from 0.12.x on; 0.7.x PNG export is broken (it fetches a dead Playwright bundle).
- Check the aspect ratio after rendering: `grep -o 'viewBox="[^"]*"' out.svg | head -1`.
  A width/height ratio beyond ~4:1 means the layout needs restructuring (frames,
  direction, `grid-rows`/`grid-columns`), not a bigger canvas.
- `d2 fmt file.d2` normalizes formatting; run it before committing.
- Mermaid needs no local render for GitHub. `mmdc` (@mermaid-js/mermaid-cli) is only for
  local `.mmd` exports (PNG/SVG/PDF) and pulls a ~200 MB Chromium; install it only when
  exports are a real need.

## 5. Gotchas

- An external `.mmd` referenced from a Markdown page does not render; `.mmd` renders only
  as its own file view. Embed a fenced block for pages.
- GitHub's Mermaid has known quirks (sequence-diagram padding, actor popovers). A Mermaid
  diagram that will not lay out is a signal to move it to D2.
- Mermaid labels are plain text: the render standard (`htmlLabels:false`, RECIPES.md)
  escapes HTML style tags (`<b>`, `<small>`) into literal label text instead of formatting
  them. Use `<br/>` for line breaks; carry emphasis in the wording, not in tags.
- The `oss.terrastruct.com/d2` Go module is a stale mirror, stuck at v0.7.1; install
  `github.com/d2lang/d2@latest`.

Skeletons, the render-task shape, and the export commands are in [RECIPES.md](RECIPES.md).
Pinned versions in [STACK.md](STACK.md).
