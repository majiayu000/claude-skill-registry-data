---
name: antv
description: "Use when choosing or implementing an AntV visualization in a web app: routes G2, S2, G6, X6, L7, and F2, covers AntV G2 5 chart setup, data, encode, transforms, views, events, scales, themes, lifecycle, accessibility, SSR, and the official AntV Chart MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# AntV

Original USEAI guidance for AntV in web applications, with implementation rules for AntV G2 5 and a routing table for the wider AntV family. Checked on 2026-12-24 against the published `@antv/g2` 5.4.9 package and the official G2 v5 documentation (the site displayed 5.4.8 on that date). It owns library mechanics and bundles no AntV code or assets. The packages named here report MIT licenses; the projects live at [github.com/antvis](https://github.com/antvis).

## Scope and version check

- **Check installed versions first.** Run `npm ls @antv/g2` (or the package you are using) and read the lockfile. G2 v4 and v5 use different APIs; the G2 rules below target the v5 grammar and will mislead a v4 project. For another release, use that release's documentation.
- **Own the mechanics, not the visual system.** Choose chart type, palette, axes, labels, legend, density, and dimensions with `tob-data-viz-and-density` for enterprise PC Web, `toc-data-viz-and-density` for consumer mobile and H5, or the product's named design system. AntV built-in themes are library defaults, not brand sign-off.
- **Keep the family boundaries clear.** This skill covers G2 in depth. S2, G6, X6, L7, and F2 are separate products with separate APIs, rendering models, lifecycle rules, and documentation. Use the table below only to choose one, then read that product's version-matched docs before writing code.

## Choose the right AntV package

| Need | Package | Checked version | What it is for |
|---|---|---|---|
| Statistical charts and dashboards | `@antv/g2` | 5.4.9 | Grammar-of-graphics charts: bar, line, area, pie, scatter, heatmap, and more |
| Pivot tables and cross-tab analysis | `@antv/s2` | 2.7.2 | Spreadsheet-style renderer for multi-dimensional tabular analysis |
| Network and graph visualization | `@antv/g6` | 5.1.1 | Graph visualization with nodes, edges, layouts, states, and graph interactions |
| Diagram and graph editing | `@antv/x6` | 3.1.8 | SVG/HTML diagramming library for flowcharts, DAGs, ER diagrams, and editors |
| Geospatial visualization | `@antv/l7` | 3.0.0 | WebGL/WebGPU geospatial data visualization |
| Mobile charts | `@antv/f2` | 5.14.0 | Chart visualization for mobile contexts |

If the project already uses one of these products, stay in that product's docs instead of introducing a second AntV chart engine. Install only the package the task needs.

## G2: install and first chart

Install with `npm install @antv/g2`. Give the chart a sized container: the visual owner or product layout supplies the height through `--chart-height`. Use a real element rather than an element id when rendering inside a framework component, because ids can collide.

```html
<div id="orders-chart" class="chart-host"></div>
```

```css
.chart-host {
  width: 100%;
  height: var(--chart-height);
}
```

```js
import { Chart } from '@antv/g2';

const chart = new Chart({
  container: document.getElementById('orders-chart'),
  autoFit: true,
});

chart.options({
  type: 'interval',
  data: [
    { month: 'Jan', orders: 42 },
    { month: 'Feb', orders: 58 },
    { month: 'Mar', orders: 47 },
  ],
  encode: { x: 'month', y: 'orders' },
});

await chart.render();
```

`render()` returns a Promise in 5.4.9, so await it or catch its rejection. `autoFit: true` with no explicit width or height makes the chart use the container dimensions; without it, G2's configured width and height defaults apply. The runtime binds window resize in this mode. For a container whose size changes without a window resize, keep `autoFit: true` and await `chart.forceFit()`; do not use `chart.changeSize(width, height)` when the chart should keep following the container, because it sets fixed dimensions that override `autoFit` on later renders.

## G2 spec anatomy

G2 v5 is used through a declarative spec passed to `chart.options(spec)`. Prefer this Spec Mode; G2 v5 also ships an equivalent Functional API that chains operations such as `chart.interval().data(...).encode(...)`. Use one style consistently and do not copy G2 v4 grammar into a v5 project.

| Field | Role and practical rule |
|---|---|
| `type` | The mark, not the chart product name. Use `interval` for bars and columns, `line`, `area`, `point`, `cell`, and the other marks listed in the G2 docs. `type: 'bar'` is not a valid G2 mark. |
| `data` | An array of records, or a source object such as `{ type: 'fetch', value: url }`. Data-level transforms belong in that source object's `transform` array (for example `fold`). Keep records in long-form shape when series are encoded from one field. |
| `encode` | An object mapping visual channels to fields, such as `{ x: 'month', y: 'orders', color: 'region' }`. In a Spec, `encode` is an object; the separate v5 Functional API uses mark-level `.encode(channel, field)` calls. Array values such as `y: ['start', 'end']` express ranges on marks that support them. |
| `transform` | An ordered array of mark-level transforms, such as `stackY` for stacks, `dodgeX` for grouped bars, `normalizeY` for percentage stacks, `sortX` for sorted categories, or `binX` for histograms. Data transforms such as `fold` live under `data.transform`, not here. |
| `scale`, `coordinate`, `axis`, `legend`, `tooltip`, `labels` | Styling and scale controls for that mark or view. For example, `scale: { y: { nice: true } }` adjusts the value scale. Use the owning visual skill for the actual look and placement values. |
| `children` | Composition for multiple marks or views. Use `type: 'view'` with `children: [...]` to overlay a line on bars or share data across marks; changing the root `type` repeatedly does not create an overlay. |

Common data fixes:

- **Stacked bars or areas:** encode a series field to `color`, then add `transform: [{ type: 'stackY' }]`. For percentage stacks, pair it with `normalizeY`. For grouped bars, use `dodgeX`.
- **Wide columns:** `fold` is a data transform, not a mark `transform`. When the data has one column per series, put `fold` in the data source before encoding the new fields: `data: { type: 'inline', value: rows, transform: [{ type: 'fold', fields: ['q1', 'q2'], key: 'quarter', value: 'orders' }] }`, then `encode: { x: 'quarter', y: 'orders', color: 'quarter' }`.
- **Multiple marks:** put a `line`, `point`, or annotation mark in the `children` of a `view`; do not expect two separate top-level `options()` calls with different root types to combine marks.

```js
chart.options({
  type: 'interval',
  data: rows,
  encode: { x: 'month', y: 'value', color: 'category' },
  transform: [{ type: 'stackY' }],
});
```

`chart.options()` with no argument returns the normalized spec, including generated `children`. The official framework guide reads that spec, updates the relevant node, passes the spec back with `chart.options(spec)`, and calls `chart.render()` again. Follow that pattern for updates so a nested child or inherited setting is not lost.

## G2 events, interaction, and drilldown

- **Element click:** register a listener after creating the chart and before or after rendering, then call `chart.render()`. The official example uses `chart.on('interval:click', (e) => { console.log(e.data.data); })` and the generic `chart.on('element:click', ...)`. Keep a reference to the handler and pass it to `chart.off(event, handler)` if you remove a listener while keeping the chart.
- **Lifecycle events:** import `ChartEvent` from `@antv/g2` and listen for emitted render events such as `ChartEvent.AFTER_RENDER`. In 5.4.9, `BEFORE_CHANGE_DATA` and `AFTER_CHANGE_DATA` are declared but not emitted; `changeData()` goes through the normal render cycle. Await or catch its Promise, or use the render events, instead of relying on those constants.
- **Built-in interactions:** G2 ships interaction configurations such as tooltip, legend filtering, element highlight, brush filters, and slider or scrollbar filters. Configure them in the spec under `interaction`; read the official interaction pages for the exact names and options rather than inventing option names. A click handler for navigation or drilldown is application code: keep the path stack, breadcrumbs, Back action, and titles in sync; when the chart structure changes, submit a complete spec so old children or axes do not linger.
- **Re-render ownership:** if a framework component re-creates the chart, destroy the previous instance instead of attaching several charts to one node. Use the `HTMLElement` from a ref/template, not a document id shared by multiple component instances.

## G2 updates, resize, and lifecycle

- **Render again after changing the spec.** Use `chart.options()` and `chart.options(spec)` as above. For a top-level data-only change, `chart.changeData(data)` is the concise API for changing the data source and re-rendering. Block the interaction that caused the update until the returned Promise resolves if later actions depend on the new view.
- **Resize:** use `autoFit: true` with no explicit width or height when the chart should follow its container, and await `chart.forceFit()` for a container change that did not trigger a window resize. In 5.4.9, `forceFit()` does not turn an `autoFit: false` chart into a container-following one. `chart.changeSize(width, height)` sets explicit dimensions that override `autoFit` on later renders; both return Promises.
- **Clear versus destroy:** `chart.clear()` resets the current spec and removes its listeners as well as clearing the drawn content, while leaving the instance reusable; resubmit the spec and re-register handlers before using it again. `chart.destroy()` destroys the created canvas and listeners. It removes only a container that G2 created itself, so a caller-supplied `HTMLElement` remains in the DOM and is owned by the caller or framework. Call `destroy()` on unmount and null your reference.
- **Themes:** pass a built-in theme in the Chart config, for example `theme: 'classic'`, `'classicDark'`, or `'academy'`; custom themes are covered in the G2 theme docs. Check theme-specific colors against the owning visual layer rather than assuming a library theme is an approved product theme.
- **Bundle size:** the full `Chart` import is fine for small apps. When size matters, the docs' bundle guide shows how to build a smaller chart class with `corelib()`, `extend()`, and `Runtime` from `@antv/g2` and register only the needed marks, scales, and components. Do not add this complexity before measuring.

## G2 accessibility, SSR, and verification

- **Accessibility:** G2 renders to a canvas, and the official docs describe canvas content as opaque to screen readers. The `@antv/g-plugin-a11y` plugin can add a text-extraction layer so canvas text is browser-searchable; that is a text-accessibility aid, not a complete chart alternative. Always provide the underlying values in nearby text or an accessible table, use a clear title and units, and test the actual screen-reader path. `web-accessibility-and-themes` owns the acceptance criteria.
- **Server-side rendering:** `@antv/g2-ssr` exposes `createChart(spec)` for PNG/JPEG output without a browser; the G2 handbook also documents a node-canvas route and points to this package. Treat SSR output as a static image: no tooltip or click interaction. A Node SSR render is useful for checking that a spec parses, but it does not test browser events, layout, or screen-reader behavior.
- **Verify with a real browser:** confirm the container has non-zero size, the Promise from `chart.render()` resolves, a spec update changes the marks, container resize re-fits, and unmount calls `chart.destroy()`. Use `testing-strategy` and `ui-evidence-and-recheck` for the evidence trail.

| Symptom | Check first |
|---|---|
| Blank G2 chart | A real container exists and has non-zero width and height; `render()` was called and its Promise was handled; the spec uses valid mark types. |
| `type: 'bar'` or copied G2 v4 syntax fails | Use a valid v5 mark such as `interval` with a Spec Mode `encode` object. For chained code, consult the v5 Functional API instead of v4 examples. |
| Color grouping looks wrong or missing groups | Encode a series field with long-form records; for wide data, put `fold` in `data.transform` before encoding `color`. |
| Two marks do not overlay | Use one `type: 'view'` with a `children` array; repeated root-level `options()` calls do not combine marks. |
| Layout is stale after a container-only resize | Keep `autoFit: true` with no fixed width or height, then await `chart.forceFit()`. `chart.changeSize(w, h)` sets explicit dimensions that override `autoFit` for later renders. |
| Old canvas remains after navigation | Call `chart.destroy()` on unmount and create one chart per component mount using a DOM element. |

## AntV Chart MCP server

AntV maintains [antvis/mcp-server-chart](https://github.com/antvis/mcp-server-chart), published as `@antv/mcp-server-chart`. Version 0.9.10 was the `latest` npm tag on 2026-12-24 (MIT, Node 18 or newer). It is a chart-image generation server, not a replacement for the G2 browser runtime in an app.

- **Start it from an MCP client configuration** with `npx -y @antv/mcp-server-chart`. The official README uses `command: "npx"` with those args on macOS/Linux and `command: "cmd"`, args `["/c", "npx", "-y", "@antv/mcp-server-chart"]` on Windows. The default transport is stdio. For a local server, `--transport sse` or `streamable` uses port 1122 by default, with `/sse` or `/mcp`; the packaged CLI's `-H` help confirms these flags.
- **What it does:** 0.9.10 registers 27 tools for chart generation; its README lists 26 and omits `generate_waterfall_chart`, which is also registered. Examples include `generate_bar_chart`, `generate_line_chart`, `generate_pie_chart`, `generate_area_chart`, `generate_sankey_chart`, `generate_waterfall_chart`, map tools, and `generate_spreadsheet`. It returns a generated chart image or URL for analysis and presentation. Use the G2 rules above when the deliverable is interactive chart code inside an application.
- **Data leaves the machine by default.** The default chart service is `https://antv-studio.alipay.com/api/gpt-vis`; the generated chart is processed remotely. For private data, configure `VIS_REQUEST_SERVER` to your own GPT-Vis-SSR service, or do not send the data through this MCP server. The official README says private deployment does not cover its three geographic visualization tools, and the hosted geographic tools use AMap and only support China.
- **Optional controls:** `DISABLED_TOOLS` removes named tools from the server; `SERVICE_ID` is the optional map-generation record identifier described in the README's "My Map" section and is not passed to every chart tool. Treat it as account configuration and do not commit it. The default service and data-handling rules above are the important boundary to check before connecting it to a client.

AntV also publishes the MIT-licensed [antvis/chart-visualization-skills](https://github.com/antvis/chart-visualization-skills) collection, including its own G2, G6, X6, and chart-generation skills. Those are separate upstream packages, not bundled by this guide.

## Related skills

- `chartjs` and `echarts` for alternative chart libraries; keep each library's option shape and lifecycle separate.
- `tob-data-viz-and-density` and `toc-data-viz-and-density` for chart colors, marks, axes, labels, legends, density, and dimensions.
- `web-accessibility-and-themes` for accessible alternatives, keyboard paths, contrast, and themes; `web-responsive-and-input` for responsive layout and touch.
- `testing-strategy` and `ui-evidence-and-recheck` for browser evidence; `evidence-and-troubleshooting` when an installed version or API claim needs current-source verification.

## Sources

- Packages: [@antv/g2 5.4.9](https://www.npmjs.com/package/@antv/g2/v/5.4.9) at commit `ab3d8747eab9bea60cd746c845ed7565bc60a857`; checked npm versions also cover `@antv/s2` 2.7.2, `@antv/g6` 5.1.1, `@antv/x6` 3.1.8, `@antv/l7` 3.0.0, and `@antv/f2` 5.14.0.
- G2 official documentation: [Quick start](https://g2.antv.antgroup.com/zh/manual/quick-start/), [chart lifecycle](https://g2.antv.antgroup.com/zh/manual/core/chart/chart-lifecycle/), [Chart API](https://g2.antv.antgroup.com/zh/manual/api/), [configuration](https://g2.antv.antgroup.com/zh/manual/core/configuration/), [events](https://g2.antv.antgroup.com/zh/manual/core/event/), [framework usage](https://g2.antv.antgroup.com/zh/manual/introduction/use-in-framework/), [SSR](https://g2.antv.antgroup.com/zh/manual/extra-topics/ssr/), [accessibility plugin](https://g2.antv.antgroup.com/zh/manual/extra-topics/plugin/a11y/), and [bundle optimization](https://g2.antv.antgroup.com/zh/manual/extra-topics/bundle/).
- MCP server: [antvis/mcp-server-chart](https://github.com/antvis/mcp-server-chart) and `@antv/mcp-server-chart` 0.9.10 (npm; gitHead `2ed4a03b12e2fd82f6d2d0ece337f6ddb12966b9`). Its README documents the stdio configuration, transports, tools, default service, `VIS_REQUEST_SERVER`, `DISABLED_TOOLS`, and `SERVICE_ID`.
- Upstream companion skills: [antvis/chart-visualization-skills](https://github.com/antvis/chart-visualization-skills), MIT.
