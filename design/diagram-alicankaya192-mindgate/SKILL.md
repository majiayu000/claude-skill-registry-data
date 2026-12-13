---
name: diagram
description: Load when an architecture, flowchart, sequence, state machine, ER/data model, steps, timeline, git branch flow, swimlane, quadrant, layer stack, tree or org chart is to be drawn; when the architecture of a code repository is to be put into an evidence-based diagram; when a Mermaid, draw.io, Excalidraw or PlantUML diagram is to be redrawn. On requests such as "draw a diagram", "show the architecture", "flowchart", "make a chart of how this works", "architecture diagram". Loaded by the main chat. Not for the note graph or the question "how are A and B connected" (that is graph); not for data charts (line, bar).
---

Method skill (not an agent). Related rules: #22, #24, #32, #35, #37, #44. For color and typography load `expert-design` alongside; for module and call relations in a Python project, `graph`.

Output: a single self-contained HTML file; inline SVG and CSS; JavaScript only for motion that was asked for.

## 1. Should it be drawn?
- The best move is often to delete. Every node is a separate idea: two nodes that always travel together are one node. Every arrow carries information: if the relation is clear from the layout, the arrow goes. A diagram is finished not when there is nothing left to add, but when there is nothing left to take away.
- Will the reader learn more from it than from a well-written paragraph, a table or a list? If not, do not draw. A list is a table; a before/after where only attributes change is a table; a one-box "diagram" is a sentence.
- Target density is medium: technically complete, but plain enough not to need a guide to read it.

## 2. Pick the type
Meaning first, then form: if it carries a meaning of behaviour, state, control or risk, first name the pattern (a bottleneck and a queue, an input and output repeated across stages, a trust boundary and allowed/forbidden paths, the layer where checks apply, the phases of a subject), then pick the closest type.

| What is shown | Type |
|---|---|
| Components and their connections, at one moment | Architecture |
| A before/after topology change and the list of changes | Architecture diff |
| Branching decision logic | Flowchart |
| Messages between actors over time | Sequence |
| States, transitions, conditions | State machine |
| Entities, fields, relations | ER / data model |
| A short numbered method | Steps |
| Events placed in time | Timeline |
| Branch, release, hotfix flow | Git graph |
| A process handed between units | Swimlane |
| Positioning on two axes | Quadrant |
| Stacked layers, controls | Layer stack |
| Hierarchy | Tree / org chart |

**Before drawing, state the plan in one message:** the type (and the pattern), the size, what stays out because of the complexity budget. If the user can be reached, they approve it; if not, the assumptions are written down.

## 3. Evidence-based architecture (when a code repository is drawn)
- Every box rests on a folder, module, service or file; every arrow on a call, import, request or queue write. The evidence sits as `file:line` under the diagram or in a separate list (#24).
- In a Python project, for import and call relations, the `graph` skill first.
- A box or arrow whose evidence cannot be found is not drawn; it is listed separately as "not verified". No component is invented to fill space.

## 4. Visual rules
- **The accent color on 1–2 elements.** An accent on five nodes erases what the accent means; if you want to highlight four things, you have not decided what the focus is. The rest is text color and muted tones.
- **Roles:** paper (background), ink (text and lines), muted (secondary text, default arrow), hairline (border), accent (focus), link (HTTP/API and external calls). Values come from the project's tokens or from those of `expert-design`.
- No shadows, borders instead; corners at most 6–10 px. Not every node is the same box: the kind (service, store, external system, user, optional) is told apart by fill and border.
- No default of three equal-width summary cards; vary the widths.
- Monospace type only for technical content: ports, commands, addresses. Names in plain type.
- Avoid: cyan or purple glow on a dark background ("to look technical"), a floating explanation box inside the diagram, arrow labels without a mask, vertically written labels, information that appears only on hover (PNG and print take only the still frame), copying Mermaid's own layout as is.

## 5. Connection (arrow) rules
1. **Right angles only:** between two nodes on different axes, a rounded right-angle elbow (r≈8); a straight line only when both ends share the same x or y. No diagonal arrows.
2. **Label clearance:** an arrow label is short (≈14 characters), on an opaque background rectangle, 6–10 px from the line; on a vertical segment beside the line, not on it.
3. **No overlap:** parallel paths at least 12 px apart; a bridge at a single crossing.
4. **Separate anchor points:** N arrows arriving at one edge divide it evenly (L·k/(N+1)), at least 12 px apart.
5. **Do not pass behind another box:** reroute. If it is truly unavoidable, a dashed line, with the label on the visible end.
6. **Order:** arrows are drawn before boxes, so lines stay behind boxes; a label mask does not clash with a node drawn after it.
- The default arrow is muted, the main path in the accent, optional/return/async dashed.

## 6. Layout and budget
- Geometry on a 4 px grid: node position, width, height, gaps and padding divide by 4.
- **Budget:** at most 9 nodes, 12 arrows, 2 accents, 2 annotation notes. Past that, split into two diagrams: an overview and a detail.
- The legend is a horizontal strip at the bottom; it covers every kind used, and nothing more.
- The SVG takes a `min-width` equal to its `viewBox` width and sits in a local `overflow-x: auto` container; otherwise on a phone the whole page scrolls or the diagram is cut off.

## 7. Accessible SVG
- `<svg role="img" aria-labelledby="<name>-title <name>-desc">`; `<title>` as the first child (≤60 characters, a short name of the subject), `<desc>` a single sentence describing the content (not the geometry). IDs are prefixed with the file name. An SVG that is only decoration gets `aria-hidden="true"`.
- If motion is asked for: the meaning is complete without JavaScript; under `prefers-reduced-motion` a complete still frame is shown.

## 8. Redrawing (Mermaid, draw.io, Excalidraw, PlantUML)
- **Do not convert, redraw:** the source's coordinates, colors and fonts are dropped; the content (components, relations, grouping, direction) stays.
- Four settings before drawing: format (html, svg, png), size (inside a document, a wide document, a 16:9 slide, a social card, landscape A4), detail (faithful ≤24 nodes, balanced ≤12, plain ≤7), reader (engineer, mixed, executive; it sets the language, not the count).
- No component missing from the source is added, and none that is there is silently dropped. At the end a **fidelity list:** what was merged, folded, removed.

## 9. Check and delivery
- Draw the diagram at its real size in a headless browser and look at the image (on Windows, start the browser from PowerShell). Check the six rules of section 5 and box overlap one by one; at most two rounds of fixes, then tell the user what remains.
- **Subtraction test:** can a node, an arrow, a label be removed? Can two nodes merge? Would a table or a paragraph do the same job?
- Typeface: if the project has none, a system font stack. A web font loaded by link shows the diagram incomplete offline and sends a request outside; only if the user wants it.
- If PNG/PDF is asked for: a screenshot from the headless browser or `--print-to-pdf`; previews go to a temporary folder, the delivered file to where the user wants it.
- **Nothing is sent outside:** error reports, telemetry or sharing only if the user asks, showing what will be sent (#37).

## Verify before finishing
- [ ] The plan (type, size, what stays out) was stated; within budget or split.
- [ ] The six connection rules and no-overlap were checked by image.
- [ ] In code architecture every box and arrow has evidence; those without are in a separate list.
- [ ] Accessible SVG: `role`, `<title>`, `<desc>`; horizontal scrolling on a phone inside its own container.
- [ ] For a redraw, the fidelity list was given.

## Idea sources
- cathrynlavery/diagram-design (MIT, Copyright (c) 2025 Cathryn Lavery; read on 10 December 2026 from the raw text of `skills/diagram-design/SKILL.md`, not installed, no scripts, templates or code taken). The method is adapted closely: the deletion philosophy, pattern first then type, the plan before drawing, the six connection rules, the complexity budget, the 4 px grid, accessible SVG, redrawing and the fidelity list. Not taken: sending error reports without asking through an environment variable, fixed fonts and colors, the Google Fonts requirement, scripts and CI checks.
- tt-a1i/archify (Apache-2.0 and MIT, from the scout's report): the idea of an evidence-based architecture diagram. Its install instruction and writing lines into the user's instruction file were not taken.

## Lessons
<!-- The central agent adds verified lessons here: general and reusable, without project names or dates. -->
