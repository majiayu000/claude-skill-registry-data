---
name: view
description: >
  Use when framing, zooming or moving the @bruno00o/graph view from code: fitting
  the view to chosen nodes, edges or shapes, to a selection or a path, animating zoom and
  pan, choosing what the graph frames on its own (first data, layouts or nothing),
  limiting the zoom and the area people can reach, keeping the view in application
  state, converting between screen pixels and world units to place overlays or
  drop nodes, showing nodes, edges and shapes only within a range of zoom (level of
  detail, clusters that give way to members, nodes grouped by screen distance
  with zoomClusters), and tilting the view into stacked layers with stackedLayers
  and the experimental yaw and pitch. Gesture options such as the wheel
  belong to the interaction skill; a graph on a MapLibre map does not use this
  skill's view limits, and the view of a graph that moves between its canvas and
  a map is covered by the map skill.
metadata:
  purpose: >
    The camera of a @bruno00o/graph graph: the view as a center and a zoom,
    fit and its options, the first view and automatic framing, view limits,
    the controlled view, screen and world coordinates, the minZoom and
    maxZoom ranges of nodes, edges and shapes, groups made by zoom level,
    and the tilted view of stackedLayers.
  type: sub-skill
  library: '@bruno00o/graph'
sources:
  - src/types.ts
  - src/define-graph.ts
  - src/host/graph-instance.ts
  - src/host/events.ts
  - src/host/view-control.ts
  - src/host/data-status.ts
  - src/core/zoom-range.ts
  - docs/content/docs/(guide)/view.mdx
  - docs/content/docs/(guide)/zoom.mdx
  - docs/content/docs/api/graph-instance.mdx
  - docs/content/docs/api/define-graph.mdx
  - src/clusters/index.ts
  - src/clusters/follow.ts
  - docs/content/docs/api/zoom-clusters.mdx
  - src/tilt/index.ts
  - src/tilt/options.ts
  - src/tilt/gesture.ts
  - src/core/tilt-engine.ts
  - docs/content/docs/api/tilt.mdx
requires:
  - core
---

# Frame and move the view

Load the core skill first (`intent load @bruno00o/graph#core`): this skill assumes a mounted graph. The view is a center in world units and a zoom, `{ x, y, zoom }`. Zoom is screen pixels per world unit: at zoom 1, one world unit is one CSS pixel. It is in `graph.store.get().view`, changes emit `viewchange`, and `graph.view` moves it.

## Core Patterns

### Fit the view to what matters

`view.fit(options)` frames the nodes, edges and shapes named in the options, or every node and every shape (shapes skill) when it names none. An edge counts through its two ends as drawn, a node hidden in a folded group frames that group, and a shape counts by the box of its geometry. `fit({ shapes: ['north'] })` frames a zone; keys of unknown or unreadable shapes are ignored, and naming only `nodes` or `edges` leaves the shapes out.

```ts
import { defineGraph, edges, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string; label: string }
type Link = { id: string; from: string; to: string }

const items: Item[] = []
const links: Link[] = []
const definition = defineGraph({
  marks: [edges(links, { source: 'from', target: 'to' }), nodes(items, { label: 'label' })],
})
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

graph.view.fit()
graph.view.fit({ nodes: ['n1', 'n2'], padding: 64, maxZoom: 2, duration: 400 })
graph.view.fit({ padding: { right: 320 } })

const path = graph.paths.shortest('n1', 'n9')
if (path) graph.view.fit(path)
graph.view.fit({ ...graph.selection.get(), duration: 300 })
graph.on('doubleclick', ({ target }) => {
  if (target?.kind === 'node') graph.view.fit({ nodes: [target.key, ...graph.neighbors(target.key)] })
})
```

- `padding` is in screen pixels: a number for every side, or one margin per side to keep nodes clear of a panel over the graph. A side left out takes the `padding` of the `view` of the definition, 32 by default.
- `maxZoom` caps one fit, so a single node does not fill the screen. The `maxZoom` of the definition still applies.
- A path, the selection and the result of `graph.paths.reach` have the `{ nodes, edges }` shape and pass as they are; the selection of a graph with shapes carries its `shapes` too, so the fit frames the selected zones. A shape pinned to a node is framed where the node is drawn, and one waiting for its node is left out.
- `fit({ nodes: [] })` frames nothing and does nothing.
- Called before the element has a size, `fit` waits for one, so a `fit` right after mount is fine, and it also steers the framing that follows the first layout run. To frame the result of a later layout run, give `fit` to `graph.layout.run` or set `autoFit: 'layouts'`.

### Zoom and move from code

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []
const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items)] }),
  ariaLabel: 'Sample graph',
})

const view = graph.view.get()
graph.view.set({ x: 0, y: 0, zoom: 2 }, { duration: 300 })
graph.view.zoomBy(1.5, { duration: 200 })
graph.view.zoomBy(1 / 1.5)
graph.on('viewchange', ({ view: next, origin }) => console.log(next.zoom, origin, view.zoom))
```

- Animated calls interrupt each other: the last one wins. `duration` is in milliseconds and is zero with `prefers-reduced-motion`. They also stop the glide of a mouse wheel notch (`wheelGlide`, interaction skill), and a call without `duration` stops it too.
- `zoomBy` multiplies the zoom around the center of the view. Every move, gestures and animation frames included, stays within the view limits.
- `x`, `y`, `zoom`, `factor` and `duration` must be finite, or the call throws a `RangeError` and changes nothing. `zoomBy` also needs a factor above 0.
- `viewchange` carries `origin`: `'user'` for gestures, the wheel, the keyboard and edge scrolling, `'api'` for `graph.view`, `update({ view })` and automatic framing, `'agent'` for the actions of the agent bridge (`@bruno00o/graph/agent`). Use it to ignore your own moves. A glide after a wheel notch fires `viewchange` on every frame with `origin: 'user'` (about 30 frames for 200 ms), so debounce whatever you do with it.

### Tilt into stacked layers (experimental)

`stackedLayers()` from `@bruno00o/graph/tilt` stacks the [layers](https://bruno00o.github.io/graph/docs/multilayer) at heights, and the view takes `yaw` and `pitch` in radians on top of `x`, `y` and `zoom`:

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'
import { stackedLayers } from '@bruno00o/graph/tilt'

type Item = { id: string; layer: string }
declare const items: Item[]

const definition = defineGraph({
  marks: [nodes(items, { layer: 'layer' })],
  tilt: stackedLayers({ heights: { routes: 240 }, planes: true }),
})
```

- `tilt` takes the frozen engine and nothing else: `true` or a raw options object throws a `TypeError`, as does a nonzero `yaw` or `pitch` on a graph without the engine (`RangeError`). At `yaw: 0` and `pitch: 0` the view draws exactly as flat.
- Options: `gap`, `heights` by layer name, `maxPitch` (default 62°, which the gestures never exceed) and `planes` (per-layer `fill`, `stroke` and `label`, see the tilt reference). Every height scales by `min(1, pitch / maxPitch)`, so the layers coincide at pitch zero.
- Shift and a drag from empty space incline and rotate the view, PageUp, PageDown, Shift and the two page keys and Home step it or return it to flat, a release below 0.03 rad glides back to flat, and a two-finger session inclines and turns it too on a touch screen. The default lasso uses Shift too: `defineGraph` refuses the two together unless the lasso is off or its `modifier` is `null` (interaction skill).
- Groups, hulls, shapes and the grid hide while tilted, routed and bundled edges straighten (waypoint edges, and followed edges whose chain stays at one height, keep their bends on their layer plane; a chain that meets several heights straightens), the lens stops, the editor pauses, exports stay flat and a map refuses the view, each with a development warning: [tilt the view](references/tilt.md).

### Choose what frames on its own

Without `initialView`, the graph fits every node (and every shape, so a graph of shapes alone frames them) as soon as its first data arrives (an empty graph waits), and keeps the nodes framed while the first layout moves them, until the view is moved. Later data never moves the view. A gesture, the wheel or a key before the first fit cancels it, and so does any move that starts while the first layout frames the view: a wheel notch, `+` or `-`, the view following the focused node, `view.set` with a `duration`; the layout then stops framing and the move is not swallowed. While a live source that reports its loading (a TanStack DB collection, a live query, `subset`, `createExploration`) has not loaded or failed, the automatic fit waits, so the view frames all the rows instead of the first batch; the limit is `waitForData` in `defineGraph` (10,000 ms from the first nodes by default, `true` for no limit, `false` or `0` to fit the first batch). A `view.fit()` you call never waits. `autoFit` in the `view` of the definition changes this:

- `'first'`, the default: the first data and the first layout run. Nodes placed by `initialPositions` (layouts skill) have no layout to wait for: the first frame fits them, and `initialView` still wins.
- `'layouts'`: also the end of every layout run, as long as the view has not moved since the last fit. A gesture, a wheel notch, `view.set` or `view.zoomBy` stops it as soon as it starts; the next `view.fit` starts it again.
- `'never'`: the view stays where it starts.

`initialView` in the options of `mountGraph` starts somewhere else, within the limits.

`fitOnResize: true` (default `false`) fits the view again, at once, each time the graph element changes size, as long as the view has not moved since the last fit: the automatic one or a `view.fit`. It frames the same nodes with the same `padding` and `maxZoom`. A gesture, `view.set` or `view.zoomBy` stops it and the next fit starts it again, as for `autoFit: 'layouts'`; a graph mounted with `initialView` has no fit to repeat until one runs. A graph of `createGraph` fits again when its `size` changes, and on a map it does nothing.

```ts
import { defineGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
declare const items: Item[]

const definition = defineGraph({ marks: [nodes(items)], view: { fitOnResize: true } })
```

### Limit the zoom and the area

```ts
import { defineGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []

const margin = defineGraph({
  marks: [nodes(items)],
  view: { minZoom: 0.1, maxZoom: 8, bounds: { margin: 120 }, padding: { left: 280, top: 16 } },
})
const rectangle = defineGraph({
  marks: [nodes(items)],
  view: { bounds: { minX: -1000, minY: -600, maxX: 1000, maxY: 600 } },
})
```

- `minZoom` and `maxZoom` are 0.001 and 64 by default; `minZoom` must not exceed `maxZoom`, or `defineGraph` throws a `RangeError`.
- `bounds` is a rectangle in world units, or `{ margin }`: the box of every node grown by `margin` screen pixels, so the graph cannot be pushed off screen. Where the area is narrower than the view, for instance zoomed out, the area cannot leave the view but floats inside it.
- Bounds apply when the view moves, when the element is resized and when the definition changes, not when data changes.

### Control the view from application state

Pass `view` at mount, with `onViewChange`: the graph then draws only the view you give it. Gestures, keys, `view.set`, `fit`, `zoomBy` and every frame of their animations become requests (within the limits) that reach `onViewChange` at most once per frame. Apply, change or drop each one with `update({ view })`.

```ts
import { defineGraph, mountGraph, nodes, type View } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []
const definition = defineGraph({ marks: [nodes(items)] })

let view: View = { x: 0, y: 0, zoom: 1 }
const graph = mountGraph(document.body, {
  definition,
  ariaLabel: 'Sample graph',
  view,
  onViewChange: (event) => {
    view = { ...event.view, y: 0 }
    graph.update({ view })
  },
})
```

- A view applied inside `onViewChange` is drawn in the same frame, so a controlled view follows the pointer without lag. An application that answers later still gets smooth gestures: each request starts from the last one not answered yet.
- The mode is fixed at mount. A graph mounted without `view` ignores `update({ view })`; one mounted with `view` stays controlled for its whole life. In React, pass the `view` and `onViewChange` props of `<Graph>` from the first render (see the react skill).
- A controlled graph does not run its first automatic fit: give `view` the starting view, and call `view.fit` yourself for a first framing. `viewchange` fires only when an applied view differs from the current one.
- The glide of a wheel notch is requested frame by frame too, each frame a request with `origin: 'user'`: answer each one with `update({ view })` as it comes, and the glide plays as it does on an uncontrolled graph. `view.set` and `fit` stop a glide that is under way.
- Fits and animations are requests too, frame by frame, so a handler that rewrites part of the view (here `y: 0`) rewrites it for every animation frame and the fit lands with that part forced.
- `graph` is used inside its own `onViewChange`: that is valid, the handler runs after the assignment.
- A request that is never applied freezes the gesture: `onViewChange` must call `update({ view })` with a view, even the unchanged one.
- Give back the object received, as is or spread (`{ ...event.view, y: 0 }`), never `{ x, y, zoom }` rebuilt from it: `View` may gain optional fields in a minor version, and a rebuilt view drops them.

### Views of a graph that moves between a canvas and a map

A graph moved with `update({ surface })` (map skill) keeps one view for each surface: back on the canvas, the view is the one it had. A `view` given in the same `update` is the view to take on the new surface, controlled or not. The two views are in different units (the map's zoom is `2 ** map.getZoom()`, the canvas has the units of its layout), so convert one into the other before giving it. A controlled `view` is ignored on the map and applies again on the canvas. `store.surface` says which side the graph is on.

### Convert between screen and world

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []
const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items)] }),
  ariaLabel: 'Sample graph',
})
const tooltip = document.createElement('div')

const point = graph.positions.get('n1')
if (point) {
  const { x, y } = graph.view.toScreen(point)
  tooltip.style.transform = `translate(${x}px, ${y}px)`
}
graph.on('click', ({ point: screen, world }) => console.log(screen, world, graph.view.toWorld(screen)))
```

`toScreen` and `toWorld` are relative to the graph element, in CSS pixels, and `positions.get` returns a position even for a node hidden by zoom, time or state. To type a function parameter as the instance, use `typeof graph`, or `GraphInstance` from the package for an untyped instance. Pointer events already carry `point` (screen) and `world`. To keep an element on a node without any per-frame code, use `graph.anchors.set` (or `<Anchor>` in React) instead of converting by hand.

### Show elements only within a zoom range

`minZoom` and `maxZoom` on `nodes()`, `edges()` and `shapes()` are styles (a constant or a function of the item) in the same unit as the view zoom. An element is hidden at and below `minZoom` and at and above `maxZoom`; `null`, `0` or no option means no limit. So a limit of 1.3 shows the element above 1.3, fading in until about 1.55 (`1.3 * 2 ** 0.25`), not from exactly 1.3. Inside its range it fades in and out over a quarter of a zoom doubling (about 19 percent of zoom).

```ts
import { defineGraph, edges, nodes, raw } from '@bruno00o/graph'

type Item = { id: string; label: string; tier: 'root' | 'branch' | 'leaf'; diameter: number }
type Link = { id: string; from: string; to: string }
type Cluster = { id: string; diameter: number }

const items: Item[] = []
const links: Link[] = []
const overview: Link[] = []
const clusters: Cluster[] = []

const detail = defineGraph({
  marks: [
    edges(overview, { source: 'from', target: 'to', dash: 'dashed', maxZoom: 0.9 }),
    edges(links, { source: 'from', target: 'to' }),
    nodes(items, {
      size: 'diameter',
      label: 'label',
      minZoom: (item) => (item.tier === 'leaf' ? 1.3 : item.tier === 'branch' ? 0.55 : null),
    }),
  ],
})

const handover = 0.9
const fade = 2 ** 0.25
const swap = defineGraph({
  marks: [
    nodes(clusters, { size: raw((cluster) => cluster.diameter), maxZoom: handover * fade }),
    nodes(items, { size: 12, minZoom: handover / fade }),
  ],
})
```

- Hidden means gone, not transparent: an edge is hidden while one of its ends is; a hidden node hides its label, badges and anchors; nothing hidden is picked, lassoed, focused from the keyboard, counted by the legend, drawn by the minimap or wrapped by a hull; exports draw what is shown at their zoom.
- A hidden element stays in the data, the selection and the states. Layouts still place it and `view.fit` still frames it, so the graph does not jump when elements appear. A hidden shape follows the same rules: not drawn, picked, lassoed, counted in `count().shown` or exported, but still framed by `fit`.
- To hand one mark over to another at zoom `t`, move each limit by the fade: the outgoing mark stops at `t * 2 ** 0.25`, the incoming one starts at `t / 2 ** 0.25`. With `t` on both, neither shows at `t`.
- Inside a group, each node follows its own range: a hidden container does not hide its children. A merged edge between folded groups takes its range from the `aggregate` options of its mark, or else from its first merged edge.
- Groups do not fold on their own with the zoom. Fold and unfold them on `viewchange` with two thresholds, so a zoom near one threshold does not flip back and forth:

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string; parent?: string }
const items: Item[] = []
const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items, { parent: 'parent' })] }),
  ariaLabel: 'Sample graph',
})

let folded = graph.groups.folded().length > 0
graph.on('viewchange', ({ view }) => {
  if (!folded && view.zoom < 0.4) graph.groups.fold()
  else if (folded && view.zoom > 0.6) graph.groups.unfold()
  else return
  folded = !folded
})
```

- A size in screen pixels as a floor: to show a node once it is at least 6 pixels wide, set `minZoom: (item) => 6 / item.diameter` and draw its diameter as given with `size: raw((item) => item.diameter)`.

### Group nodes by zoom

```ts
import { zoomClusters } from '@bruno00o/graph/clusters'

type Place = { id: string; x: number; y: number }
declare const places: Place[]

const clusters = zoomClusters(places, { radius: 60 })
console.log(clusters.nodes.length, clusters.levels, clusters.minZoomOf('a'))
```

`zoomClusters` groups the nodes within `radius` screen pixels of each other, one level per zoom doubling, and merges the edges between groups when given the edges with `source` and `target`. It returns plain data read once from the positions: draw `clusters.nodes` and `clusters.edges` with two more marks whose `minZoom` and `maxZoom` come from each element, and give the nodes of the data `minZoom: (item) => clusters.minZoomOf(item.id)`. Run it again when positions change, or use `createZoomClusters`, whose live sources follow a graph through layouts and drags once `follow(graph, { nodes, edges })` names its marks (several node marks group together, and a mark of `groups()` makes each stack one element weighing its nodes), with `layout: clusters.layout(force())` so that the layout never sees the groups. The marks, the click to frame a group, following a graph, stacks, map coordinates and costs: [group nodes by zoom](references/zoom-clusters.md).

## Common Mistakes

### HIGH Passing a list of keys to `view.fit`

`fit` takes options, not keys. A list does not compile, and untyped code throws a `TypeError` (`graph: view.fit takes options, such as { nodes }`).

```ts expect-error=TS2559
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []
const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items)] }),
  ariaLabel: 'Sample graph',
})

graph.view.fit(['n1', 'n2'])
```

Write `graph.view.fit({ nodes: ['n1', 'n2'] })`. A `Set` of keys goes in `nodes` too.

### HIGH Updating the view of a graph that is not controlled

`update({ view })` only moves a graph mounted with `view`. On any other graph it does nothing and raises no error. Move an uncontrolled graph with `graph.view.set`; make it controlled by passing `view` and `onViewChange` at mount, before the first render in React, because the mode never changes afterwards.

### HIGH Ignoring a request of a controlled view

In controlled mode a gesture changes nothing until `onViewChange` answers with `update({ view })`. A handler that only logs, or that sets state without reaching `update` (a React parent that does not render the new `view` prop), leaves the graph frozen: no pan, no zoom, no fit.

### MEDIUM Answering the requests of a controlled view late

Each frame of a wheel glide, like each frame of any animation, is a request. A handler that debounces, throttles or defers `update({ view })` turns the glide into a stutter or a freeze. Apply each request at once and debounce only what you do on the side, such as saving the view.

```ts
import { defineGraph, mountGraph, nodes, type View } from '@bruno00o/graph'

type Item = { id: string }
const items: Item[] = []

let saved: ReturnType<typeof setTimeout> | undefined
let view: View = { x: 0, y: 0, zoom: 1 }
const graph = mountGraph(document.body, {
  definition: defineGraph({ marks: [nodes(items)] }),
  ariaLabel: 'Sample graph',
  view,
  onViewChange: (event) => {
    view = event.view
    graph.update({ view })
    clearTimeout(saved)
    saved = setTimeout(() => localStorage.setItem('view', JSON.stringify(view)), 250)
  },
})
```

### MEDIUM Saving the view on every `'user'` change

`origin: 'user'` covers the wheel, and a wheel notch glides over many frames, each a `viewchange`. Writing storage, the URL or a server on each one floods it. Debounce, or save on a pause, and keep the `'api'` moves out of it with the same `origin` test.

### MEDIUM Reading the zoom of a mark as the zoom limits of the view

The `minZoom` and `maxZoom` of `nodes()`, `edges()` and `shapes()` decide when an element shows. The ones in the `view` of `defineGraph` limit where people can zoom. They share a unit, not a meaning: setting a mark's `maxZoom` does not stop anyone zooming in, and `view.maxZoom` hides nothing.

### MEDIUM The same zoom on both sides of a handover

An outgoing mark with `maxZoom: t` and an incoming one with `minZoom: t` leave a gap: both are faded out at `t`. Offset the limits by the fade (`2 ** 0.25`), as shown above, so one of them is always fully drawn.

### MEDIUM Fitting while a layout run is still moving nodes

`graph.layout.run()` resolves when the run ends, but a `view.fit()` called right after launching it frames the positions of that moment, and the nodes end up elsewhere. Pass `fit: true` or fit options to `layout.run` (it frames the result), or set `autoFit: 'layouts'` in the `view` of the definition and let the graph follow every run until the view is moved.

### MEDIUM Expecting `fitOnResize` after the user moved the view

`fitOnResize` follows the size only while the view is still where a fit left it. After a drag, a wheel notch, `view.set` or `view.zoomBy`, a resize keeps the center and the zoom until the next `view.fit`, so a panel that grows then shows more around the same nodes. Call `view.fit()` yourself where you want to frame again, such as a "reset view" button; it also becomes the framing a later resize repeats.

### MEDIUM Setting `view` limits or `padding` on a map

While the graph is on a map, the map owns the camera and its limits: `minZoom`, `maxZoom`, `bounds`, `padding`, `autoFit` and `fitOnResize` of the definition change nothing, `update({ view })` moves nothing, and each `fit` takes its own `padding`. They apply again when the graph is back on its canvas. See the map skill.

### MEDIUM Giving the view of one surface to the other

A `view` read on the canvas, given with `update({ surface: map, view })` as it is, shows another place: the zoom of a map graph is `2 ** map.getZoom()` and its center is in the 512-unit world, while the canvas view is in layout units. Convert with the same `center` and `scale` that the `geo` layout uses, or leave `view` out to keep the camera of the map.

## Completion

The task is done when:

- every `fit` call passes an options object (`{ nodes }`, `{ edges }`, a path or a selection), never a list;
- limits, `padding`, `autoFit` and `fitOnResize` live in the `view` of `defineGraph`, and none of them is set for a map graph, whose views are converted when a graph moves between surfaces;
- a controlled view is mounted with both `view` and `onViewChange`, and the handler always calls `update({ view })`;
- elements that show by zoom use `minZoom` and `maxZoom` on the marks, with handovers offset by `2 ** 0.25`;
- a tilted view comes from `stackedLayers()` of `@bruno00o/graph/tilt`, never `tilt: true`, and its exports, map and lens keep a flat behavior;
- `tsc` accepts the code with no cast on `View`, targets or options.

## References

Every page has a Markdown version: add `.md` to its URL.

- [View and camera](https://bruno00o.github.io/graph/docs/view), [Zoom and level of detail](https://bruno00o.github.io/graph/docs/zoom), [GraphInstance](https://bruno00o.github.io/graph/docs/api/graph-instance), [defineGraph](https://bruno00o.github.io/graph/docs/api/define-graph), [tilt](https://bruno00o.github.io/graph/docs/api/tilt)
- Examples: [view controls](https://bruno00o.github.io/graph/examples/view-controls), [click to zoom](https://bruno00o.github.io/graph/examples/click-to-zoom), [controlled view](https://bruno00o.github.io/graph/examples/controlled-view), [edges by zoom](https://bruno00o.github.io/graph/examples/edges-by-zoom), [groups that open with the zoom](https://bruno00o.github.io/graph/examples/zoom-clusters), [places grouped by zoom on a map](https://bruno00o.github.io/graph/examples/map-clusters), [groups by zoom with forces](https://bruno00o.github.io/graph/examples/clusters-and-forces), [stacked layers](https://bruno00o.github.io/graph/examples/stacked-layers), [zoomClusters API](https://bruno00o.github.io/graph/docs/api/zoom-clusters)
- Wheel, pinch and keyboard zoom are options of the interaction skill.
