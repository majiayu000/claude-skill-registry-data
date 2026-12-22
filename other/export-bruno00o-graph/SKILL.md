---
name: export
description: >
  Use when saving a @bruno00o/graph graph as a PNG image, an SVG document, or
  an editable draw.io or Visio diagram, choosing its region, scale or exact
  size, pixel ratio, labels, grid, badges and background, keeping or dropping
  the selection in a diagram, exporting large graphs, or drawing PNG files in a
  Web Worker from a graph without a page.
metadata:
  purpose: >
    Saving a @bruno00o/graph graph as a PNG Blob, an SVG string, a draw.io file
    or a Visio drawing with exportPng, exportSvg, exportDrawio and exportVsdx:
    what each one draws or keeps, region, scale or exact size, pixel ratio,
    labels, grid and badges, background, states, time window and flows,
    downloading the result, and the errors and limits.
  type: sub-skill
  library: '@bruno00o/graph'
sources:
  - src/export/index.ts
  - src/export/size.ts
  - src/export/diagram.ts
  - src/export/drawio.ts
  - src/export/vsdx.ts
  - src/export/png.ts
  - docs/content/docs/(guide)/export.mdx
  - docs/content/docs/api/export.mdx
  - docs/content/docs/(guide)/server-side-extracts.mdx
requires:
  - core
---

# Export a graph as PNG, SVG, draw.io or Visio

Load the core skill first (`intent load @bruno00o/graph#core`). `@bruno00o/graph/export` turns a graph into a file. All four functions are asynchronous, read the graph as it is when called (pending data is flushed first) and leave the graph on screen untouched.

| Function | Resolves to | How it works |
| --- | --- | --- |
| `exportPng(graph, options?)` | A `Blob` of type `image/png` | Draws offscreen, in a WebGL2 context of its own freed at the end; a graph from `createGraph` draws on an `OffscreenCanvas`, in a page or a worker, not in Node |
| `exportSvg(graph, options?)` | The text of an SVG document | Written from the scene, without reading pixels back: sharp at any size, selectable text |
| `exportDrawio(graph, options?)` | The text of an uncompressed `.drawio` file | One page; every node a shape and every edge a connector attached to its two nodes, so the file stays editable |
| `exportVsdx(graph, options?)` | A `Blob` of type `application/vnd.ms-visio.drawing` | The same diagram as a Visio drawing (Visio 2013 and later), with no dependency |

All four take a `GraphCore`, so they also work on a graph from `createGraph` (headless skill): the SVG and the diagrams everywhere, Node included, and the PNG in a page or a Web Worker (see [Without a page](#without-a-page-png-in-a-page-or-a-worker)).

For a graph on a map that must include the map tiles, `exportMapPng` from `@bruno00o/graph/map` does it (map skill): it takes `badges`, and no `size` or `grid`, since the image has the size of the map times `pixelRatio`, which takes `'auto'`, `'device'` or a number as in `exportPng`. `exportPng` and `exportSvg` draw the graph alone.

## Setup

1. Mount the graph first (`mountGraph`, `<Graph>` or the map equivalents), or create it with `createGraph`. A graph not made by one of them throws.
2. Import the functions and wrap the result in a download. A PNG is already a `Blob`; an SVG is a string, so wrap it in a `Blob` of type `image/svg+xml`.

```ts
import { defineGraph, mountGraph, nodes } from '@bruno00o/graph'
import { exportPng, exportSvg } from '@bruno00o/graph/export'

type Item = { id: string; name: string }
const items: Item[] = []

const definition = defineGraph({ marks: [nodes(items, { label: 'name' })] })
const graph = mountGraph(document.body, { definition, ariaLabel: 'Sample graph' })

function download(blob: Blob, name: string) {
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = name
  link.click()
  URL.revokeObjectURL(url)
}

download(await exportPng(graph), 'graph.png')
download(new Blob([await exportSvg(graph)], { type: 'image/svg+xml' }), 'graph.svg')
```

An editable diagram is downloaded the same way: `exportDrawio` gives text, so wrap it in a `Blob` of type `application/vnd.jgraph.mxfile`, and `exportVsdx` gives the `Blob` itself.

All four take a `GraphCore`, which a mounted graph is too. A typed instance from `mountGraph` is accepted as is, so a helper can declare its parameter `GraphCore` or `GraphInstance` (`import type { GraphCore } from '@bruno00o/graph'`), or a generic `GraphCore<S>`. There is no flag to ask whether a graph is destroyed: await the export inside `try` and treat any rejection as a failure.

In React, read the graph with `useGraph()` inside `<Graph>`, or keep the instance from the `ref` (react skill), and call the same functions from an event handler.

## Core Patterns

### Options

`exportPng` and `exportSvg` take the same options, plus `pixelRatio` for the PNG and `embedImages` and `images` for the SVG. Every one is optional. The diagrams take fewer options, described in the next section.

| Option | Values | Default |
| --- | --- | --- |
| `region` | `'view'`: what the graph shows now. `'graph'`: frames every node and every shape (a pinned one where it is drawn), plus the labels (hull labels too), loops, curved parallel edges, great-circle arcs and hulls that reach past them | `'view'` |
| `zoom` | Scale of the file, in CSS pixels per world unit. Throws a `RangeError` with `size` | Current zoom of the view |
| `size` | `{ width?, height? }`: exact size of the image in pixels; the zoom is chosen so the region fits inside it, aspect kept. One side only: the other follows the region | The size of the region at its zoom |
| `padding` | Margin around the content in CSS pixels. Used by `region: 'graph'` only, and stays this wide with `size`. Finite, 0 or more | 32 |
| `labels` | `'visible'`: the screen rules (small labels hidden, no overlap). `'all'`: every label whatever its size or overlaps. `'none'` | `'visible'` |
| `grid` | `false` leaves the background grid out, in a PNG and an SVG | `true` |
| `badges` | `false` leaves the badges of the nodes out, those that a state adds included; nodes keep their size and labels | `true` |
| `background` | Any CSS color resolved with the current theme, a `--graph-*` token, or `'transparent'` | `'var(--graph-paper)'` |
| `time` | Moment, in milliseconds after they start, of the dashes of `flow` edges. The image is still | `0` |
| `window` | Time window of the export (`{ start, end }`), or `null` for every element whatever its time. Merged edges that hold only the edges of the window (`aggregateMembers`) keep those of the screen | The window of the graph |
| `pixelRatio` (PNG) | Image pixels per CSS pixel: a number above 0, `'device'` (the device ratio) or `'auto'` (the device ratio, 1 in software) | The device ratio, also in software, or the `pixelRatio` of the definition when it is a number, capped by the drawing buffer; 1 for a graph from `createGraph` |
| `embedImages` (SVG) | Copy every node image into the document as a data URL | `true` |
| `images` (SVG) | `(src) => { href, width, height } \| null`, async allowed: reads each image URL once, the icons of state badges included, and gives the URL to write and the size, or `null` to leave it out. It replaces loading and `embedImages`; made for a graph without a page, which loads nothing | none |

```ts
import { exportPng, exportSvg } from '@bruno00o/graph/export'
import type { GraphInstance } from '@bruno00o/graph'

declare const graph: GraphInstance

const framed = await exportPng(graph, { region: 'graph', padding: 48, pixelRatio: 2 })
const poster = await exportPng(graph, { region: 'graph', pixelRatio: 4, background: 'transparent' })
const readable = await exportSvg(graph, { region: 'graph', zoom: 2, labels: 'all', window: null })
const thumbnail = await exportPng(graph, {
  region: 'graph',
  size: { width: 640, height: 400 },
  grid: false,
  badges: false,
})
const doubled = await exportSvg(graph, { zoom: graph.store.get().view.zoom * 2 })
const linked = await exportSvg(graph, { embedImages: false, background: '#ffffff' })
```

### Choose region, zoom, size and pixel ratio

- By default the file shows what the graph shows: same area, same zoom, same labels, grid, shapes and hulls. `region: 'graph'` frames every node and shape instead, which is the usual choice for a file meant to be read without the screen.
- `zoom` changes the scale of the content, with either region: it is the scale of the file in CSS pixels per world unit, so `zoom` alone sets the size of a `region: 'graph'` file. The current zoom of the view is `graph.store.get().view.zoom`: pass twice that value for twice the screen scale. Nodes sized in world units grow with it, while edge widths, labels and nodes with `units: 'screen'` keep their size in pixels, as when you zoom on screen (a node with `sizeScale`, styling skill, is drawn at the size its factor gives at the zoom of the export, label text keeping its size); a mark with `widthScale: 'shrink'` (edges skill) narrows its edges and shape outlines when the export zoom is below 1, as on screen. A larger `zoom` gives a larger file of the same region, never a crop.
- `size` fixes the image instead: every file has the same pixels whatever the graph, which suits thumbnails and batches. The export picks the largest zoom at which the region fits inside, so the rest of the longer side shows the background. With `region: 'view'`, the whole area the view shows fits inside, so another aspect shows more of the graph around it. A PNG has exactly `size` pixels whatever `pixelRatio`; an SVG takes `size` as its width and height in CSS pixels. Giving `zoom` too throws a `RangeError`, as does a side that is not a finite number of pixels, 1 or more.
- `pixelRatio` is image pixels per CSS pixel and takes the values of the `pixelRatio` of `defineGraph` (`'auto'`, `'device'`, a number above 0; anything else throws), which ignore the definition and the drawing buffer limits. By default it is the device pixel ratio, even when WebGL runs in software and the canvas draws at 1 (core skill), so the image stays sharp; a `pixelRatio` number in the definition replaces it, and the largest drawing buffer of the device caps it. The same holds for a graph that was suspended or mounted suspended. A graph from `createGraph` defaults to 1, the same image on every machine. Without `size`, the file is `CSS size x pixelRatio` pixels: raise it for print. With `size`, the pixels stay and the area drawn is `size / pixelRatio`: a smaller ratio draws the graph with relatively larger labels and edge widths.
- Past 4,096 pixels on a side the PNG is drawn in tiles, so its size is bounded by memory, not by the GPU. Labels are chosen once for the whole image, so none is cut or doubled at a tile edge. The PNG records its pixel density.
- The file is one picture of one moment: positions, containers and hulls are read when the export starts, so a layout or a drag that goes on during the call does not tear it. Hulls follow the `window` and `zoom` of the export, not those of the screen. Shapes are drawn at their data, never at the draft of a shape editor in progress.
- Children of an unfolded group that are spread apart are drawn where the screen shows them; at another `zoom` their pixel gaps scale with it.

### Editable diagrams: draw.io and Visio

`exportDrawio` and `exportVsdx` take the same options, `DiagramExportOptions`. They differ from the PNG and SVG options: no `labels`, `grid`, `badges` or `pixelRatio`, and the units are diagram units, 1 per world unit at `zoom: 1` (a draw.io unit, or 1/96 inch in Visio).

| Option | Values | Default |
| --- | --- | --- |
| `region` | `'graph'`: every node shown. `'view'`: the nodes the view shows, even in part, and the edges between them | `'graph'` |
| `zoom` | Diagram units per world unit. Sizes set in screen pixels (edge widths, labels, `units: 'screen'` nodes) keep their size in units. Throws a `RangeError` with `size` | `1` |
| `size` | `{ width?, height? }` of the page in units; the zoom is chosen so the region fits | the size at `zoom` |
| `padding` | Margin in units around the content for `region: 'graph'`. Finite, 0 or more | 32 |
| `window` | Time window, or `null` for every element | The window of the graph |
| `states` | `'custom'`: the states the definition adds, without `selected`, `hovered` and `focused` or their dimmed `others`. `'all'`: every state in force, as the SVG does. `'none'`: no state | `'custom'` |
| `background` | Any CSS color resolved with the theme, or `'transparent'` for none | `'var(--graph-paper)'` |

```ts
import type { GraphCore } from '@bruno00o/graph'
import { exportDrawio, exportVsdx } from '@bruno00o/graph/export'

declare const graph: GraphCore

const drawio = await exportDrawio(graph, { size: { width: 1200 }, padding: 48 })
const framed = await exportDrawio(graph, { region: 'view', states: 'all' })
const visio = await exportVsdx(graph, { background: 'transparent', window: null })
console.log(drawio.length, framed.length, visio.size)
```

- Hidden elements stay out whatever `states` says: a `hide` state, a layer, a zoom range and the time window apply as on screen.
- Unfolded groups become containers holding their children (draw.io) or groups drawn behind their members (Visio); folded groups are ordinary shapes. Merged edges become one connector.
- Kept: circle, square, diamond and box nodes with fill, stroke, opacity, labels (placement, size, weight, color, font, second line, background); edges with color, width, dashes, dots, arrows at either end and their label; curved edges, loops, arcs and bundled paths as curved connectors (Visio: points sampled along the curve); orthogonal routes and waypoints as connectors through their bends. Labels at the ends of an edge become labels near each end (draw.io) or separate text shapes that stay put when a node moves (Visio).
- Approximated: an edge whose two ends have different colors takes the color, width and dash of its longer end. Pictures are an image shape linked to their URL in draw.io (data URLs kept) and left out of Visio. Left out of both: halos, flows, badges, hulls, the background grid and the shapes of `shapes()` marks. A graph on a map has no tiles in the file.
- Ids: a draw.io cell takes `n:` or `e:` and the key of its element (`#` instead of `:` for a number key), so two exports line up and a script can find a cell again; a Visio shape keeps the key in a `Key` shape data field.
- Moving a node in the editor keeps its edges attached. In Visio the bends of an edge stay where they are, so only its first and last segments follow; a curve keeps its shape and only its ends move.
- Neither waits for images or fonts. The text uses the first family of the theme (Visio: Calibri for `system-ui` and `sans-serif`). `exportVsdx` compresses the parts with `CompressionStream` where the runtime has it, and stores them uncompressed otherwise. draw.io itself saves a PDF, a PNG or an SVG file, from the editor or from the command line of draw.io Desktop (`drawio --export --format pdf graph.drawio`).

### What is in the PNG and SVG file

- Drawn: node shapes, fills, strokes, outlines, halos (with the color and width of the state) and opacity; images cut to the node shape and icons tinted with their `color`; badges (with their icons and rings, those added by the states in force too, unless `badges` is `false`); unfolded groups as containers behind their children, folded groups as nodes; straight and curved edges, loops, dashes, dots, arrows, edge ends, bundled and routed paths; labels with their placement, color, weight, second line and background; the background grid (unless `grid` is `false`); shapes from `shapes()` (just after the grid, under the containers); hulls with their labels (over the containers, under the edges); the state styles in force, such as selection and hover; the theme colors of the moment.
- Left out: HTML anchored with `graph.anchors` or `<Anchor>`, the minimap and the lens (they are not part of the scene), and elements outside the time window of the graph unless `window` says otherwise. Shapes follow the same rules as nodes: their states, raised ones, hidden ones, zoom range, time window and layers, and their labels are written too. On a graph on a map, the SVG draws the shapes on the flat map and `exportMapPng` draws them over the basemap.
- A tilted view exports flat (view skill): the export reads the stacked layers flattened to the ground plane, and logs a development warning. The draw.io and Visio files follow the same flattening.
- The background is `--graph-paper`, filled by the export. On screen the canvas is transparent and the page paints what lies under the graph, which an export cannot read: a CSS pattern on the container is not in the file. Draw it with the `background` grid of the definition, or export with `'transparent'` and lay the image over the same background.
- Edges with a `flow` are drawn as still dashes at `time`. At `0`, every pattern starts at the source of its edge, so two exports of the same graph match. The SVG holds no animation.
- SVG text uses the font of the theme and is not embedded: a viewer without that font falls back to another one, so labels may be a little wider or narrower. An image the browser cannot load, for lack of CORS headers for instance, is left out of the file as it is on screen. Great-circle edges (`geodesic`) are not drawn as arcs in an SVG, and the SVG of a graph on a map always draws the flat map.

### Without a page: PNG in a page or a worker

`exportPng` draws a graph from `createGraph` (headless skill) with WebGL2 on an `OffscreenCanvas` it creates for the export and frees at the end, with every option of a mounted graph and the same image to the pixel when the text is measured with a canvas. The renderer is loaded at the first such export, about 22 kB gzip, unless the page already mounts graphs. It needs no frame, so it goes on in a hidden tab, but an export in bulk belongs in a Web Worker: a hidden tab spaces the timers of its main thread, and the worker keeps the page free (2,000 nodes laid out and exported: 23 s on the main thread of a hidden tab, 4.6 to 5 s in a worker).

```ts
import { defineGraph, type Mark } from '@bruno00o/graph'
import { exportPng } from '@bruno00o/graph/export'
import { createGraph } from '@bruno00o/graph/headless'
import { force } from '@bruno00o/graph/layouts/force'

type Job = { name: string }
declare function marksOf(job: Job): Mark[]
declare const fonts: FontFaceSet

const family = 'Inter'
const loaded = new FontFace(family, 'url(/fonts/Inter-Regular.woff2)').load().then((face) => fonts.add(face))

self.addEventListener('message', async ({ data }: MessageEvent<{ jobs: Job[] }>) => {
  await loaded
  for (const job of data.jobs) {
    const graph = createGraph({
      definition: defineGraph({ marks: marksOf(job), layout: force() }),
      theme: { font: family },
    })
    await graph.settled()
    const png = await exportPng(graph, { region: 'graph', size: { width: 1600 } })
    graph.destroy()
    self.postMessage({ job, png })
  }
})
```

- `fonts` is `self.fonts` in the worker. A worker draws labels in the fonts of the system and the faces added to it: load the font of `theme.font` and add it before creating the graph, which then measures its labels with the canvas in that font, so the frame fits the drawn labels. `exportPng` waits for fonts still loading.
- `pixelRatio` defaults to 1: `size` gives the pixels. `'device'` and `'auto'` read the device ratio of the page, which a worker does not know: 1 there too.
- Node images are fetched and decoded with `createImageBitmap` in a worker. No browser decodes an SVG image there: it is left out, with a warning in development. Use PNG or WebP images, or export from the page.
- Without WebGL2 (WebKit on Linux in a worker, a blocked GPU), it rejects with a `DOMException` named `NotSupportedError`: fall back to `exportSvg`. In Node, Deno or Bun, which have no `OffscreenCanvas`, it rejects with a `TypeError` that points to the server-side extracts guide: rasterize the SVG (headless skill).
- Each export takes a WebGL2 context for its time only: on the main thread it counts among the contexts of the page while it draws, in a worker it does not.

### Large graphs and suspended graphs

A suspended graph (core skill) exports as usual: the PNG takes a WebGL context of its own while it draws, as for any graph, and gives it back at the end. `exportPng` and `exportSvg` read the scene in one pass and build the output in memory. With 50,000 nodes and 100,000 edges, an SVG of the view takes about half a second and weighs about 25 MB, and a PNG of the view takes about the same time. Very large PNGs are encoded strip by strip (287 megapixels: about 11 seconds). For an SVG that heavy, prefer the PNG, or `labels: 'none'`, or a smaller region.

## Common Mistakes

### HIGH Exporting a destroyed graph

An export of a graph that was destroyed rejects with `graph: cannot export a destroyed graph`, like a graph not made by `mountGraph` or `createGraph`. Export before `destroy()`, and catch the rejection when the graph can go away during the call (a route change, an unmount). In React, call the export from a handler while `<Graph>` is mounted.

### HIGH Not awaiting the export

Every export returns a promise. Passing it unawaited to a download helper, or calling `blob.size` on it, works on a promise, not on a file. Await it, and for the SVG wrap the string: `new Blob([svg], { type: 'image/svg+xml' })`.

### MEDIUM Expecting a transparent PNG by default

The default background is `--graph-paper` in the current theme, so a PNG from a dark page has the dark paper behind it. Pass `background: 'transparent'` for an empty background, or any CSS color.

### MEDIUM Expecting the page around the graph

An export draws the scene only: no CSS background on the container, no HTML overlays, no minimap, no lens, no map tiles. Anchored HTML cannot be exported.

### MEDIUM Mixing up zoom and pixel ratio

`zoom` rescales the content (world-sized nodes grow, edge widths and labels keep their pixel size, except marks with `widthScale: 'shrink'` below zoom 1), `pixelRatio` only adds pixels. A sharper print needs `pixelRatio`; a bigger area of detail needs `zoom`. Neither accepts zero, a negative number or `Infinity`: they throw a `RangeError`, as do a `padding` that is negative or not finite and a `time` that is not finite.

### MEDIUM A slow PNG from a graph drawn in software

Where WebGL runs in software, the canvas draws at one pixel per CSS pixel, but `exportPng` still defaults to the device ratio, so on a screen of ratio 2 it shades four times the pixels of the screen: 2,000 nodes take 3.8 s at ratio 2 against 2.4 s at ratio 1 in Chrome with SwiftShader. When speed matters more than sharpness, pass `pixelRatio: 1`, or `'auto'`, which lowers the ratio to 1 in software.

### MEDIUM SVG icons missing from a PNG made in a worker

In a Web Worker, `exportPng` decodes node images with `createImageBitmap`, and no browser decodes an SVG image there: SVG icons and badge icons are left out of the PNG, with one warning in development. Give the nodes PNG or WebP images, or export from the page.

### MEDIUM Passing `zoom` and `size` together

`size` chooses the zoom so that the region fits, so a `zoom` next to it has no meaning: the export throws a `RangeError` (it also throws for a `size` with no side, or a side that is not a finite number of pixels, 1 or more). Give one of them. With `size`, `pixelRatio` does not change the number of pixels: it changes how much of the graph fits.

```ts
import type { GraphInstance } from '@bruno00o/graph'
import { exportPng } from '@bruno00o/graph/export'

declare const graph: GraphInstance

await exportPng(graph, { region: 'graph', zoom: 2, size: { width: 640 } }).catch((error) => console.log(error))
await exportPng(graph, { region: 'graph', size: { width: 640 } })
```

### MEDIUM Exporting another window and expecting its merged-edge counts

The export hides and shows elements for its own `window`, but an aggregated edge of a mark with `aggregateMembers: 'window'` keeps the members, count, label and width of the window on screen, with a development warning once per graph. Move the graph window first, then export without `window`.

```ts
import type { GraphInstance } from '@bruno00o/graph'
import { exportSvg } from '@bruno00o/graph/export'

export async function exportWindow(graph: GraphInstance, start: number, end: number) {
  graph.time.set({ start, end })
  return exportSvg(graph, { region: 'graph' })
}
```

### MEDIUM Expecting the selection in a diagram

`exportDrawio` and `exportVsdx` default to `states: 'custom'`: the states the definition adds are kept, but the selection, the hover and the focus, with the rings and the dimmed `others` that come with them, are left out so the file does not freeze them. A diagram exported with a node selected shows no selection. Pass `states: 'all'` to keep what is on screen, as the SVG does, or `'none'` to keep no state. Any other value throws a `TypeError`.

```ts
import type { GraphCore } from '@bruno00o/graph'
import { exportDrawio } from '@bruno00o/graph/export'

declare const graph: GraphCore

const plain = await exportDrawio(graph)
const asOnScreen = await exportDrawio(graph, { states: 'all' })
console.log(plain === asOnScreen)
```

### MEDIUM A tiny page from a graph on a map

A diagram has one unit per world unit at `zoom: 1`, and the world of a map is 512 units wide: a graph on a map gives a page a few hundred units across, with every node packed together. Pass `size` or `zoom` to get a page you can read.

```ts
import type { GraphCore } from '@bruno00o/graph'
import { exportDrawio } from '@bruno00o/graph/export'

declare const mapGraph: GraphCore

const tiny = await exportDrawio(mapGraph)
const readable = await exportDrawio(mapGraph, { size: { width: 2000 } })
console.log(tiny.length, readable.length)
```

### MEDIUM Exporting a graph with no size

A graph whose element is hidden, or measures less than one pixel (`display: none`, a container with no height), has nothing to draw: the export rejects with a `RangeError` (`nothing to export`). Export a graph that is visible, or with `region: 'graph'` after its first layout.

### MEDIUM Labels missing in a zoomed-out file

`labels: 'visible'` applies the screen rules, so at a small `zoom` the small labels of a large graph are hidden and overlapping ones give way. Use `labels: 'all'` to draw every label, or a larger `zoom`.

### MEDIUM Unknown option values

`region` is `'view'` or `'graph'`, `labels` is `'visible'`, `'all'` or `'none'`. Other strings do not compile.

```ts expect-error=TS2322
import type { GraphInstance } from '@bruno00o/graph'
import { exportPng } from '@bruno00o/graph/export'

declare const graph: GraphInstance

await exportPng(graph, { labels: 'visible-only' })
```

## Completion

The task is done when:

- the export is awaited, from a visible mounted graph or a settled graph from `createGraph`, not destroyed;
- the file has the region, scale or `size`, and pixel size asked for, checked by opening it;
- the background is what the file needs: the paper color, a chosen color or `'transparent'`;
- a PNG is saved as a `Blob`, an SVG as a `Blob` of type `image/svg+xml`, a draw.io file as a `Blob` of type `application/vnd.jgraph.mxfile`, a Visio drawing as the `Blob` `exportVsdx` returns, and the object URL is revoked after the download;
- a diagram has the `states` it needs and a `size` or `zoom` that suits a map;
- every rejection (destroyed graph, no WebGL2, no `OffscreenCanvas` in Node, a drawing buffer refused, an empty area) is handled, with a message for the user;
- `tsc` accepts the code.

## References

Every page has a Markdown version: add `.md` to its URL.

- [Export](https://bruno00o.github.io/graph/docs/export), [Exact size](https://bruno00o.github.io/graph/docs/export#exact-size), [draw.io diagrams](https://bruno00o.github.io/graph/docs/export#drawio-diagrams), [Visio drawings](https://bruno00o.github.io/graph/docs/export#visio-drawings), [exportPng, exportSvg, exportDrawio and exportVsdx](https://bruno00o.github.io/graph/docs/api/export)
- Without a browser: the headless skill and [Server-side extracts](https://bruno00o.github.io/graph/docs/server-side-extracts)
- Examples: [export](https://bruno00o.github.io/graph/examples/export), [PNG export options](https://bruno00o.github.io/graph/examples/png-export-options), [editable diagrams](https://bruno00o.github.io/graph/examples/editable-diagrams)
- A graph on a map with its tiles: [Map](https://bruno00o.github.io/graph/docs/map#export)
