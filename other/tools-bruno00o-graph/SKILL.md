---
name: tools
description: >
  Use when adding companions to a @bruno00o/graph graph, such as a minimap, a
  legend that filters, a legend of entries declared by the application for
  colors set by rules, a magnifying lens, HTML pinned to nodes, a preview of a
  folded group on hover, hulls around sets of nodes with a label that names
  them, a background grid, or the TanStack Devtools panel.
metadata:
  purpose: >
    The tools drawn beside or over a @bruno00o/graph graph: minimap, legend,
    lens, anchored HTML, previews of groups, hulls, background grid and the
    devtools panel, how each one is created and destroyed, what it reads, and
    where it does not work.
  type: sub-skill
  library: '@bruno00o/graph'
sources:
  - src/minimap/index.ts
  - src/legend/index.ts
  - src/legend/view.ts
  - src/legend/entries.ts
  - src/host/lens.ts
  - src/host/anchors.ts
  - src/hulls.ts
  - src/preview/subgraph.ts
  - src/preview/hover.ts
  - src/preview/react.tsx
  - src/devtools/index.ts
  - src/watch-graphs.ts
  - src/devtools/react.tsx
  - docs/content/docs/(guide)/minimap-and-legend.mdx
  - docs/content/docs/(guide)/lens.mdx
  - docs/content/docs/(guide)/drawing-layers.mdx
  - docs/content/docs/(guide)/previews.mdx
  - docs/content/docs/(guide)/devtools.mdx
  - docs/content/docs/api/minimap.mdx
  - docs/content/docs/api/legend.mdx
  - docs/content/docs/api/hull.mdx
  - docs/content/docs/api/devtools.mdx
  - docs/content/docs/api/anchor.mdx
  - docs/content/docs/api/preview.mdx
  - docs/content/docs/api/use-hover-preview.mdx
requires:
  - core
---

# Add companions to a graph

Load the core skill first (`intent load @bruno00o/graph#core`): the graph, its definition and its states work as described there. Every tool here follows a mounted graph and is destroyed with it.

| Tool | Where it lives | Created with |
| --- | --- | --- |
| Minimap | Own entry `@bruno00o/graph/minimap` | `mountMinimap(graph, options)` |
| Legend | Own entry `@bruno00o/graph/legend` | `createLegend(graph, options)` then `mountLegend(legend, options)` |
| Lens | Main entry | `interaction.lens` in the definition, `graph.lens.set(...)` |
| Anchored HTML | Main entry | `graph.anchors.set(element, options)` |
| Hulls | Main entry | `hull(...)` in `hulls` of the definition |
| Background grid | Main entry | `background` in the definition |
| Devtools | `@bruno00o/graph/devtools` and `/devtools/react` | `graphDevtoolsPlugin()` |

Not on a map: a graph on a map keeps legends, anchors, hulls and devtools, but has no minimap (the map has its own navigation), no lens and no background grid (the map draws the background). A graph that only lives on a map (`mountMapGraph`, `<MapGraph>`) gets an empty minimap that warns in development, and `graph.lens.set` shows nothing. A graph that moves between its canvas and a map (map skill) keeps its companions: the minimap empties on the map and draws again on the canvas, the lens hides and comes back, and the devtools show the surface. A suspended graph (core skill) keeps its minimap, legend and devtools, which show it suspended; hulls and grid wait in the copy of its last frame until it resumes. Only the lens that follows the pointer goes away; a lens set at a point stays, shows on the kept frame and is there after `resume`.

## Setup

The companions need a mounted graph: one made by `mountGraph` (or `<Graph>`, `mountMapGraph`, `<MapGraph>`). Any other object throws an `Error`. In React, `<Minimap>`, `<Legend>` and `useLegend` read the graph of the enclosing `<Graph>`, or take a `graph` prop or option (see the react skill).

```ts
import { defineGraph, edges, mountGraph, nodes } from '@bruno00o/graph'
import { createLegend, mountLegend } from '@bruno00o/graph/legend'
import { mountMinimap } from '@bruno00o/graph/minimap'

type Item = { id: string; name: string; group: string; weight: number }
type Link = { id: string; from: string; to: string }

const items: Item[] = []
const links: Link[] = []

const definition = defineGraph({
  marks: [
    edges(links, { source: 'from', target: 'to' }),
    nodes(items, { color: 'group', size: 'weight', label: 'name' }),
  ],
  states: {
    match: { outline: 'var(--graph-accent)', label: true },
    faded: { opacity: 0.08, label: false, hide: true },
  },
})
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

const minimap = mountMinimap(graph, { corner: 'bottomRight', width: 200, height: 150 })

const legend = createLegend(graph, { highlight: 'match', hidden: 'faded' })
const view = mountLegend(legend, { titles: { color: 'Group', size: 'Weight' } })
document.body.append(view.element)
```

## Core Patterns

### Minimap

`mountMinimap(graph, options)` draws the whole graph (its nodes, its edges up to `maxEdges`, and under them the shapes of `shapes()` marks as pale fills and thin outlines) with the rectangle of the current view. Shapes are simplified to half a pixel of the minimap, those under 3 pixels drawn as their box; past `maxShapePoints` points in all (200,000), the next ones are boxes, and `0` draws no shapes. Dragging the rectangle pans, pressing elsewhere centers the view there, and the wheel zooms.

- It sits in a `corner` of the graph element: `'topLeft'`, `'topRight'`, `'bottomLeft'` or `'bottomRight'` (default). With `corner: null`, it leaves `minimap.element` to you, to place anywhere in the page.
- `width` and `height` default to 200 by 150, and a value that is not above 0 falls back to the default. Other options: `margin`, `padding`, `maxEdges` (20,000: past it the minimap draws nodes only), `maxShapePoints`, `nodeSize`, `nodeColor`, `selectionColor`, `background`, `mask`, `viewColor`, `pan`, `zoom`. Colors are CSS colors, `--graph-*` tokens included, resolved with the theme.
- `minimap.update(options)` changes the options it is given and keeps the others; an option set to `undefined` returns to its default. `minimap.destroy()` removes it, and destroying the graph does too.
- It draws in a worker when the browser has workers and `OffscreenCanvas`, at a pace bounded by its cost; at 500,000 nodes it costs the page a few milliseconds. It draws nodes, group containers and edges, never labels, badges, hulls or the grid. It is hidden from assistive technologies and takes no focus.

```ts
import { mountMinimap } from '@bruno00o/graph/minimap'

const placed = mountMinimap(graph, { corner: null, width: 240, height: 160, nodeSize: 3 })
document.querySelector('#overview')?.append(placed.element)
placed.update({ width: 300, selectionColor: null })
```

In React, `<Minimap corner="bottomLeft" />` inside `<Graph>`; with `corner={null}` it renders a `div` where it stands. Example: [minimap options](https://bruno00o.github.io/graph/examples/minimap-options).

### Legend

The legend is read from the scales and the marks, not written, for nodes, edges and the shapes of `shapes()` marks. `createLegend` keeps its state in a store; `mountLegend` renders it as plain HTML styled by the theme tokens.

- `legend.store.state` holds sections: `color` (categories with the nodes, edges and, in a graph with a shape mark, shapes drawn in each, or a ramp for a sequential scale), `size` and `width` (the ends of the domain and a rounded value between), `marks` (the sections of marks with `scales` of their own, nodes first, then edges, then shapes; ids `n0`, `e1`, `s0`), `looks` (node shapes and images, edge line patterns, and shapes split into areas and lines by pattern with their fill and outline, ids like `s:0:area:0`; shown for a kind of element drawn with more than one look), `layers`, `hovered` and `off` (the ids switched off). `legend.keys(id)` has `shapes` only in a graph with a shape mark.
- A mark with `sizeScale` (styling skill) still draws its legend symbols at a fixed size, as the minimap does with its nodes.
- Raw colors (`raw()`) and `fill` or `stroke` colors have no category: those elements count only under their look. The looks of `graph.looks` (core skill) are not read at all: a node with a look counts under the color, shape and pattern its mark gives it, so explain a look with an entry of your own (below). At most 64 categories are listed, plus the ones switched off.
- A category that no element draws at the moment stays listed with counts of zero: a value of a `domain`, or a value that a `history` (time skill) gives at other moments, since the scales of a mark with a history cover its whole journal. `createLegend(graph, { empty: 'hide' })` (also `<Legend empty="hide" />` and `useLegend({ empty: 'hide' })`) leaves them out; `'show'` is the default. Counts are those of the moment.
- `mountLegend` writes no text of its own. Titles come from `titles`, values from `format`, looks from `lookText`, layers from `layerText`, and the scales of a mark from `markTitle` or its `name`. Pass `sections` to choose and order them. `view.destroy()` removes the legend element and leaves the legend itself. A helper that takes the graph types it `GraphInstance` (`import type { GraphInstance } from '@bruno00o/graph'`) or `ReturnType` of the function that mounts it; `createLegend` itself takes a `GraphCore`, so it also reads a graph made by `createGraph` without a page (headless skill). Items are toggle buttons unless `toggle: false`; `[data-graph-legend]` marks the element and `[data-item]` its items.
- Under the pointer or the keyboard focus, an item puts its elements in the `highlight` state; a click, Enter or Space switches it off, and its elements go to the `hidden` state. Both are **free states you declare** in the definition, and name in `createLegend`.
- `hidden` only restyles unless the state has `hide: true`: with `hide`, the elements of an off item disappear from the graph, keep their selection, and the item stays listed. Without a `hidden` state, switching off only changes `legend.store.state.off`, for you to filter the data with.
- `legend.hover(id)`, `toggle(id, off?)`, `only(id)` (the others of its section off), `reset()` and `keys(id)` (the merged edges of an edge category, only those in the time window for a mark with `aggregateMembers: 'window'`) drive the same behavior from a renderer of your own. `legend.update(options)` merges like the minimap. Destroying the legend empties its two states.
- Colors set by `fill`, `stroke`, style functions or states have no section to read. `entries` declares sections of your own: each entry has an `id`, a `label`, a `swatch` drawn like the legend's own, and rules `nodes`, `edges` or `shapes` (`(item, key) => boolean`, typed from the marks) that make it a category with the same highlight, switch and `only`, item id `a:` and its `id`. `legend.store.state.entries` holds them with their counts, and `sections` of `mountLegend` takes `'entries'`. Rules compare by identity, so hoist them. Recipe and costs: [references/legend-entries.md](references/legend-entries.md).

Filter the data from the legend when no `hidden` state is given:

```ts
import { defineGraph, edges, mountGraph, nodes } from '@bruno00o/graph'
import { createLegend } from '@bruno00o/graph/legend'

type Item = { id: string; group: string }
type Link = { id: string; from: string; to: string }

const items: Item[] = []
const links: Link[] = []

const define = (shown: readonly Item[]) =>
  defineGraph({
    marks: [edges(links, { source: 'from', target: 'to' }), nodes(shown, { color: 'group' })],
  })

const graph = mountGraph(document.body, { definition: define(items), ariaLabel: 'Sample graph' })
const legend = createLegend(graph)

let filtered = legend.store.state.off
legend.store.subscribe(() => {
  const { color, off } = legend.store.state
  if (off === filtered) return
  filtered = off
  const categories = color?.type === 'categories' ? color.items : []
  const hidden = new Set(categories.filter((item) => item.off).map((item) => item.value))
  graph.update({ definition: define(items.filter((item) => !hidden.has(item.group))) })
})
```

In React, `<Legend highlight="match" hidden="faded" titles={{ color: 'Group' }} />` inside `<Graph>`, or `useLegend` for a legend drawn by your components:

```tsx
import { defineGraph, edges, nodes } from '@bruno00o/graph'
import { Graph, Legend, Minimap, useLegend } from '@bruno00o/graph/react'

type Item = { id: string; name: string; group: string }
type Link = { id: string; from: string; to: string }

const items: Item[] = []
const links: Link[] = []
const definition = defineGraph({
  marks: [edges(links, { source: 'from', target: 'to' }), nodes(items, { color: 'group' })],
  states: { match: { outline: 'var(--graph-accent)' } },
})

function Swatches() {
  const { state, legend } = useLegend({ highlight: 'match' })
  if (state.color?.type !== 'categories') return null
  return state.color.items.map((item) => (
    <button key={item.id} type="button" onClick={() => legend?.toggle(item.id)}>
      {String(item.value)}
    </button>
  ))
}

export function Chart() {
  return (
    <Graph definition={definition} ariaLabel="Sample graph" style={{ height: 480 }}>
      <Minimap corner="bottomLeft" />
      <Legend titles={{ color: 'Group' }} highlight="match" />
      <Swatches />
    </Graph>
  )
}
```

Examples: [minimap and legend](https://bruno00o.github.io/graph/examples/minimap-and-legend), [legend of your own](https://bruno00o.github.io/graph/examples/custom-legend).

### Lens

A magnifier: a circle that draws the graph under it at a higher zoom, without moving the view and without distorting positions. Labels too small or crowded for the view appear in it, and picking inside it hits what it shows.

- Off by default. `interaction: { lens: true }` or `{ lens: { radius, zoom, key } }` in `defineGraph` shows it under the pointer while `key` is held (`'Alt'`, Option on a Mac, by default; `key: null` for code only). `radius` is in screen pixels (120), `zoom` multiplies the view zoom (3, at least 1). The wheel over the lens changes its magnification from 1 to 32.
- `graph.lens.set(input)` shows, moves or resizes it with or without the option; fields left out keep their value. `at` is a point in screen pixels relative to the graph element (a fixed lens, which you drag by its empty inside), `'pointer'` (follows the pointer, hides when it leaves) or `'focus'` (follows the keyboard-focused node). `set(null)` hides it. A non-finite `at`, `radius` or `zoom`, or a `radius` of 0 or less, throws a `RangeError`. `graph.lens.get()` returns the shown lens, or `null` when hidden, and `lens.toWorld(point)` converts a screen point through it. Each change emits `lenschange` and updates `lens` in the store.
- The lens leaves out exports and the minimap, never moves anchored HTML, and is hidden while the graph is on a map (`lenschange` to `null`, shown again on return unless `lens.set(null)` removed it). On a touch screen, show it from a button of your application.

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string; name: string }
const items: Item[] = []

const definition = defineGraph({
  marks: [nodes(items, { label: 'name' })],
  interaction: { lens: { radius: 140, zoom: 4, key: 'Alt' } },
})
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

graph.lens.set({ at: { x: 200, y: 160 } })
graph.lens.set({ at: 'pointer', zoom: 5 })
graph.lens.set({ at: 'focus' })
graph.on('lenschange', ({ lens }) => console.log(lens?.zoom ?? 'hidden'))
graph.lens.set(null)
```

Example: [lens](https://bruno00o.github.io/graph/examples/lens).

### Anchored HTML

`graph.anchors.set(element, options)` pins an HTML element to the graph. The graph places it every frame with a CSS transform, so it follows pan, zoom and node moves with no code of yours. It returns a function that removes the element; `graph.anchors.remove(element)` does the same. Calling `set` again on the same element changes its options.

Give exactly one target:

| Option | Follows |
| --- | --- |
| `node` | A node, by key |
| `nodes` | The bounding box of several nodes, missing keys skipped |
| `state` | The bounding box of the nodes in a state, such as the selection |
| `edge` | The anchor of the edge label, halfway along the visible line |
| `point` | A point in world units |

- `when` (a state name) shows the element only while its node or edge is in that state, such as `'hovered'` or `'selected'`: a tooltip. It is accepted with `node`, `nodes` and `edge`, not with `point` or `state`. A state given to `state` or `when` must be declared in the definition, or be `selected`, `hovered` or `focused`; otherwise `set` throws.
- `side` is `'top'`, `'right'`, `'bottom'`, `'left'` or `'center'` (default), 4 pixels from the node edge and outline; `align` is `'start'`, `'center'` or `'end'` along that side; `offset` is a `{ x, y }` shift in screen pixels; `scale: true` makes the element grow with the zoom.
- The element is hidden while its target is gone or off screen. It keeps its own size (read with a `ResizeObserver`).
- The anchor layer clips what overflows the graph element. `keepInside: true` moves the element to the opposite side when its side lacks room (offset mirrored), then slides it along the side to stay in the frame; the wrapper (parent of the element) carries the side taken in `data-side` for a CSS arrow. Off by default: without it, a card above a node near the top is cut.
- Pointer events go through to the graph unless `interactive: true`, for buttons and menus. The wheel still goes to the graph unless the element under it can scroll or its content called `preventDefault` (a graph inside that zooms keeps it), and keys pressed inside do not reach the graph shortcuts.
- Anchored elements are HTML over the canvas: no export draws them, and they stay above the lens.

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string; name: string }
const items: Item[] = []

const definition = defineGraph({ marks: [nodes(items, { label: 'name' })] })
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

const tooltip = document.createElement('div')
graph.on('pointerenter', ({ target }) => {
  if (target.kind !== 'node') return
  tooltip.textContent = String(target.key)
  graph.anchors.set(tooltip, { node: target.key, side: 'right', when: 'hovered' })
})

const menu = document.createElement('div')
graph.on('contextmenu', ({ target, world, originalEvent }) => {
  originalEvent.preventDefault()
  const at = target?.kind === 'node' ? { node: target.key } : { point: world }
  graph.anchors.set(menu, { ...at, side: 'right', align: 'start', interactive: true })
})
```

`target.datum` is typed from the marks in `pointerenter` and `click` handlers (read `target.datum.name` instead of the key for a label). The anchor stays in place after the pointer leaves, hidden by `when`, so one element is reused for every hover. In React, use `<Anchor>` inside `<Graph>`, or anywhere with its `graph` prop (react skill). Examples: [context menu](https://bruno00o.github.io/graph/examples/context-menu), [path costs](https://bruno00o.github.io/graph/examples/weighted-path).

### Previews of folded groups

`subgraphOf(graph, keys)` (`/preview`) reads the nodes a group holds at any depth, folded or not, the edges between them, and the nodes around with one merged edge each, in new arrays for marks with `key: 'key'`; keys stay those of the graph. `createHoverPreview(graph, { element, inner })` shows `element` next to the folded group under the pointer after 350 ms, keeps it while the pointer heads to it, pins it on a click, a tap or the keyboard focus, closes it on Escape, a press elsewhere, a pan or when the group goes away, and suspends the inner graph while closed. `useHoverPreview` (`/preview/react`) returns the element to portal into. One preview per graph. Details and typed examples: [references/previews.md](references/previews.md).

### Hulls and the background grid

A hull is a shape drawn under edges and nodes around a set of nodes: build it with `hull()` and list it in `hulls`. It encloses a list of keys, every node of a mark (`hull({ nodes: people })` with **the same mark object** listed in `marks`), the nodes of a mark grouped by a field (`by`, one hull per value) or the nodes in a state (`hull({ state })`). It follows its nodes through layouts, drags and transitions, may cover nodes of other sets, is drawn in exports, and takes `shape`, `padding`, `color`, `fill`, `stroke`, `strokeWidth` and a `label` that names it with text drawn by the graph. For an area with geometry of its own, use a `shapes()` mark (shapes skill); for structure the reader folds, use group containers (groups skill). Every option, the label and a typed example are in [references/hulls.md](references/hulls.md).

`background: { grid: 'lines' | 'dots' }` draws a grid under everything that follows pan and zoom, in `--graph-grid` and `--graph-grid-major`. Lines fall on multiples of `spacing` (16, positive) times a power of 4 chosen by the zoom, and every fourth line is darker. `adaptive: false` keeps one level at `spacing` that grows and shrinks with the zoom and fades out when denser than about 8 pixels. The canvas stays transparent: the page paints `--graph-paper`.

Examples: [drawing layers](https://bruno00o.github.io/graph/examples/drawing-layers), [backgrounds](https://bruno00o.github.io/graph/examples/backgrounds).

### Devtools panel

`graphDevtoolsPlugin()` adds a Graph panel to TanStack Devtools: frame rate and timings, node, edge and shape counts, the labels drawn (node, edge and shape labels), issues (shape problems included), selection, named states and layout runs, for every graph mounted on the page. The View section shows the surface the graph draws on, whether it is active, suspended, lost its WebGL context or has none (`GraphRendering`: `'unavailable'`), whether WebGL draws on a GPU or in software (`GraphDrawing`), and the pixel ratio with its reason (`GraphPixelRatioReason`: `'device'`, `'software'`, `'definition'`, `'limit'`, `'map'`; core skill). `messages.surface`, `surfaceName`, `rendering`, `renderingName`, `drawing`, `drawingName`, `pixelRatio` and `pixelRatioName(ratio, reason)` replace their texts, and the history survives a move onto a map and back. Texture memory includes the vertex buffers of software rendering. A hovered shape shows as `shape <key>`; `messages.shapes`, `messages.shapeIssue` and `messages.shapeTarget` replace its texts, and `messages.labelCounts(nodes, edges, shapes)` formats the labels drawn (the shape count shows only when above 0; a function of two arguments leaves it out). The graph measures nothing until a panel is open and visible.

```ts
import { graphDevtoolsPlugin } from '@bruno00o/graph/devtools'
import { TanStackDevtoolsCore } from '@tanstack/devtools'

const devtools = new TanStackDevtoolsCore({ plugins: [graphDevtoolsPlugin()] })
devtools.mount(document.body.appendChild(document.createElement('div')))
```

```tsx
import { graphDevtoolsPlugin } from '@bruno00o/graph/devtools/react'
import { TanStackDevtools } from '@tanstack/react-devtools'

const plugins = [graphDevtoolsPlugin()]

export function Devtools() {
  return <TanStackDevtools plugins={plugins} />
}
```

- `@tanstack/devtools` (vanilla) and `@tanstack/devtools-utils` (React entry) are optional peer dependencies: install them. Create the plugin once, outside the render, as above.
- Without the shell, `GraphDevtoolsPanel` (React) or `new GraphDevtoolsCore().mount(element, { theme })` render the panel anywhere. `theme` is `'dark'` or `'light'` (dark by default).
- Every text comes from `messages` (`title`, `number`, and the rest): pass only the ones to replace. Keep the `messages` object stable in React, since a new one mounts the panel again.
- `watchGraphs({ added, removed })` from the main entry is how the panel finds the graphs, and the public way to list the graphs of the page without the devtools packages: a panel of your own, a test harness or an error reporter. `added` runs for each graph alive when watching starts, then for each graph built by `mountGraph`, `mountMapGraph`, `<Graph>`, `<MapGraph>` or `createGraph` (a `GraphInstance`, or a `GraphCore` for `createGraph`); `removed` runs as `destroy` starts, when the graph already answers as destroyed. It returns a function that stops, a throwing callback is reported and stops nothing, and graphs of another copy of the package are not seen.
- Times are main-thread times, not GPU times. Leave the panel out of production builds like the rest of TanStack Devtools.

Example: [devtools](https://bruno00o.github.io/graph/examples/devtools).

## Common Mistakes

### HIGH A minimap or a lens on a map

While a graph is on a map, the minimap is empty and `graph.lens.set` shows nothing: the map owns the camera and has its own navigation. Do not add them to a graph that only lives on a map (`mountMapGraph`, `<MapGraph>`); on a graph that moves between a canvas and a map they come back on the canvas. The legend, anchors and hulls work on a map; the background grid is dropped. On the globe an anchor sits where its target is drawn, scales with the globe there with `scale: true`, and hides behind the horizon (map skill, which also says where `graph.element` stacks).

### HIGH A legend state that the definition does not declare

`highlight` and `hidden` name free states. A name missing from `states` does not compile when the graph is typed, and throws an `Error` at run time otherwise. Declare the state with the style you want.

```ts expect-error=TS2322
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'
import { createLegend } from '@bruno00o/graph/legend'

type Item = { id: string; group: string }
const items: Item[] = []

const definition = defineGraph({
  marks: [nodes(items, { color: 'group' })],
  states: { faded: { opacity: 0.1 } },
})
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

createLegend(graph, { highlight: 'match' })
```

Source: [createLegend](https://bruno00o.github.io/graph/docs/api/legend#errors).

### HIGH A `hidden` legend state that does not hide

A `hidden` state declared with only `opacity` fades the elements of an off item, it does not filter the graph. Add `hide: true` to filter: the elements disappear, keep their selection, and the item stays in the legend. Without a `hidden` state, read `legend.store.state.off` and filter the data yourself.

### HIGH A hull made from another mark object

`hull({ nodes: people })` matches the nodes of the mark **object** passed to `marks`. A second `nodes(items, ...)` call, or a mark rebuilt in a React render while the hull keeps the old one, encloses nothing. Keep one `people` constant for both, and a hull with no node draws nothing. A hull around a state needs that state declared: an undeclared name does not compile.

```ts expect-error=TS2322
import { defineGraph, hull, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []

defineGraph({
  marks: [nodes(items)],
  hulls: [hull({ state: 'flagged' })],
})
```

### MEDIUM A function as the text of a hull without `by`

`hull({ label: { text: (group) => … } })` reads the group of one hull of `by`. A hull around keys, a mark or a state has no group: the types refuse the function (`TS2769`, typed block in [references/hulls.md](references/hulls.md)) and a plain object cast to get past it draws no label. Give a string, or add `by`. An empty string also draws nothing.

### MEDIUM `when` on a point or a state anchor

`when` shows an anchored element while its node or edge is in a state. A `point` or a `state` target takes none, and the types refuse it. A point anchor shows whenever the point is on screen; a state anchor shows while the state has nodes.

```ts expect-error=TS2345
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []

const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items)] }),
  ariaLabel: 'Sample graph',
})

graph.anchors.set(document.createElement('div'), { point: { x: 0, y: 0 }, when: 'hovered' })
```

### MEDIUM Expecting anchored HTML in an export

Anchors are HTML over the canvas, not part of the scene: `exportPng` and `exportSvg` leave them out, and so do the lens and the minimap. Hulls and the background grid are drawn in exports.

### MEDIUM A minimap with `corner: null` that is never placed

With `corner: null` the minimap is not added to the page: append `minimap.element` yourself (in React, `<Minimap corner={null} />` renders the `div`).

### MEDIUM Assuming that a listed category has elements

A legend category can have counts of zero: a `domain` value with no element, or a value that a history gives at other moments, listed with its color so that it does not appear and disappear while the cursor moves. Code that takes the first category, divides by a count or draws a bar from it must test the counts, or ask the legend to leave the empty ones out.

```ts
import type { GraphInstance } from '@bruno00o/graph'
import { createLegend } from '@bruno00o/graph/legend'

declare const graph: GraphInstance
const legend = createLegend(graph, { empty: 'hide' })
const { color } = legend.store.state
const drawn = color?.type === 'categories' ? color.items.filter((item) => item.nodes + item.edges > 0) : []
```

### MEDIUM A switch over legend looks without `case 'shapes'`

A legend made from a typed graph with a shape mark lists shape looks (`kind: 'shapes'`, with `geometry`, `fill`, `stroke` and `dash`) in `looks`, and shape marks with scales of their own in `marks`. A `switch (look.kind)` written for nodes and edges, with an exhaustive check, no longer compiles: add `case 'shapes'`. Without typed marks the types leave shape looks out while the store holds them: compare `kind` with `'shapes'` before the other cases.

```ts expect-error=TS2322
import { defineGraph, edges, mountGraph, nodes, type ShapeGeometry } from '@bruno00o/graph'
import { createLegend } from '@bruno00o/graph/legend'
import { shapes } from '@bruno00o/graph/shapes'

type Item = { id: string; group: string }
type Link = { id: string; from: string; to: string }
type Zone = { id: string; kind: string; geometry: ShapeGeometry }
declare const items: Item[]
declare const links: Link[]
declare const zones: Zone[]
const definition = defineGraph({
  marks: [
    shapes(zones, { name: 'zones', color: 'kind' }),
    edges(links, { source: 'from', target: 'to' }),
    nodes(items, { color: 'group' }),
  ],
})
const graph = mountGraph(document.body, { definition, ariaLabel: 'Zones and items' })
const legend = createLegend(graph)

for (const look of legend.store.state.looks) {
  switch (look.kind) {
    case 'nodes':
      console.log(look.shape)
      break
    case 'edges':
      console.log(look.dash)
      break
    default: {
      const unknown: never = look
      console.log(unknown)
    }
  }
}
```

### MEDIUM Reading a subgraph during a React render

`subgraphOf` applies the changes the graph has not drawn yet, which updates its store: during a render React reports an update of another component. Read it in a layout effect keyed on the target, or in a store subscriber, and keep the result in state ([references/previews.md](references/previews.md)).

### MEDIUM A `suspended` prop on the graph inside a preview

The preview suspends the inner graph while closed and resumes it when it opens. A `suspended` prop on the inner `<Graph>` fights it and leaves the preview empty or awake. Leave the prop out, pass the graph by `inner`, and mount it with `keepFrame: false` so an opening never shows the previous group.

### MEDIUM The lens that never shows

`interaction.lens` is off by default. Turn it on and hold Alt (Option on a Mac) over the graph, or call `graph.lens.set(...)`. The key does nothing while a text field has the focus.

### MEDIUM Panel messages created in render

A new `messages` object passed to `GraphDevtoolsPanel` mounts the panel again at every render. Hoist it, as with the plugin.

## Completion

The task is done when:

- each companion is created from a mounted graph, once, and destroyed with it (nothing to clean up by hand except elements you placed yourself);
- the minimap and the lens are left out of graphs that only live on a map;
- the states named by the legend, hulls and anchors are declared in `states`, and `hidden` has `hide: true` when it must filter;
- colors set by rules of the app are explained by legend `entries` whose swatches use the values of the style, declared outside render;
- hulls use the mark constants listed in `marks`, and a label function sits on a hull with `by`;
- a preview of groups reads its subgraph outside the render and leaves the inner graph's suspension to the preview;
- the graph element is not covered by anchored HTML that should let pointer events through (`interactive` only for buttons and menus);
- `tsc` accepts the code with no cast.

## References

Every page has a Markdown version: add `.md` to its URL.

- Guides: [Minimap and legend](https://bruno00o.github.io/graph/docs/minimap-and-legend), [Lens](https://bruno00o.github.io/graph/docs/lens), [Drawing layers](https://bruno00o.github.io/graph/docs/drawing-layers) ([hull labels](https://bruno00o.github.io/graph/docs/drawing-layers#labels)), [Previews](https://bruno00o.github.io/graph/docs/previews), [TanStack Devtools](https://bruno00o.github.io/graph/docs/devtools)
- API: [mountMinimap](https://bruno00o.github.io/graph/docs/api/minimap), [createLegend and mountLegend](https://bruno00o.github.io/graph/docs/api/legend), [hull](https://bruno00o.github.io/graph/docs/api/hull), [Devtools](https://bruno00o.github.io/graph/docs/api/devtools), [Anchor](https://bruno00o.github.io/graph/docs/api/anchor), [preview](https://bruno00o.github.io/graph/docs/api/preview), [useHoverPreview](https://bruno00o.github.io/graph/docs/api/use-hover-preview)
- The values a legend explains come from the scales: see the styling skill.
