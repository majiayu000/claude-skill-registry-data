---
name: echarts
description: "Use when implementing, updating, or debugging an Apache ECharts 6 chart in a web app, covering tree-shakable registration, option and data structure, events, resize and lifecycle, accessibility, renderer choice, SSR, performance, and the Apache-hosted ECharts MCP server."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Apache ECharts

Original USEAI guidance for Apache ECharts 6 in the browser, checked on 2026-12-24 against the published `echarts` 6.1.0 package and the official handbook. It owns the library mechanics and bundles no ECharts code or assets. Apache ECharts is an Apache-2.0-licensed project at [echarts.apache.org](https://echarts.apache.org/) and [github.com/apache/echarts](https://github.com/apache/echarts).

## Scope and version check

- **Confirm the installed release first.** Run `npm ls echarts` or read the lockfile. This guide is checked against 6.1.0. If the project pins v5 or earlier, read that version's handbook and migration notes; do not copy v6 defaults or options into an older major without checking them.
- **Own the mechanics, not the visual system.** Choose chart type, palette, axes, labels, legend, density, and dimensions with `tob-data-viz-and-density` for enterprise PC Web, `toc-data-viz-and-density` for consumer mobile and H5, or the product's named design system. ECharts defaults and themes are library defaults, not visual sign-off.
- **Include v6 changes in upgrades.** ECharts 6 changes the default theme and some default layout behavior (including the legend position and axis label handling). To keep the v5 look, import `echarts/theme/v5` and initialize with the `'v5'` theme; use the v6 upgrade guide for the remaining breaking changes.
- **Keep wrappers in their lane.** `vue-echarts`, `echarts-for-react`, `ngx-echarts`, and similar packages own their framework lifecycle and props. Follow the wrapper's installed docs; the ECharts option and instance rules below still apply.

## Install and register only what you use

Install with `npm install echarts`. The full import, `import * as echarts from 'echarts'`, registers every chart, component, and renderer and is the shortest path for a prototype.

For a smaller bundle, import from `echarts/core`, register only the needed pieces with `echarts.use([...])`, and include at least one renderer. The official handbook calls this the tree-shakable interface; the "Full Code" tab of its examples generates the matching imports.

| Need | Import from |
|---|---|
| Chart types | `echarts/charts`, for example `BarChart`, `LineChart`, `PieChart`, `ScatterChart` |
| Components | `echarts/components`, for example `GridComponent`, `TooltipComponent`, `LegendComponent`, `TitleComponent`, `DatasetComponent`, `TransformComponent`, `AriaComponent` |
| Optional features | `echarts/features`, for example `LabelLayout`, `UniversalTransition` |
| A renderer | `echarts/renderers`: `CanvasRenderer` or `SVGRenderer` |

```js
import * as echarts from 'echarts/core';
import { BarChart } from 'echarts/charts';
import {
  AriaComponent, GridComponent, LegendComponent, TitleComponent, TooltipComponent,
} from 'echarts/components';
import { CanvasRenderer } from 'echarts/renderers';

echarts.use([
  BarChart, AriaComponent, GridComponent, LegendComponent,
  TitleComponent, TooltipComponent, CanvasRenderer,
]);
```

Use only the pieces the page actually renders. In TypeScript, `ComposeOption` combines the option types from the imported chart and component types into a narrower option type instead of using the full `EChartsOption`.

## First working chart

ECharts draws into a DOM container whose size must exist before `echarts.init` runs. The owning visual layer or product layout supplies the height through `--chart-height`; do not hardcode a generic value.

```html
<div id="orders-chart" class="chart-host"></div>
```

```css
.chart-host {
  width: 100%;
  height: var(--chart-height);
}
```

With the registration above in scope:

```js
const el = document.getElementById('orders-chart');
const chart = echarts.init(el);

chart.setOption({
  aria: { enabled: true },
  title: { text: 'Orders by month' },
  tooltip: { trigger: 'axis' },
  legend: { data: ['Orders'] },
  xAxis: { type: 'category', data: ['Jan', 'Feb', 'Mar'] },
  yAxis: { type: 'value' },
  series: [{ name: 'Orders', type: 'bar', data: [42, 58, 47] }],
});

// In a component's unmount hook:
chart.dispose();
```

If the container is hidden when initialized, its size is zero and the chart is not visible when it is later revealed. Call `chart.resize()` after showing it, or initialize only after layout. Do not initialize a second instance on the same DOM node: `echarts.getInstanceByDom(el)` returns the existing instance if there is one.

## Options, data, and updates

- **Option shape:** the option object is the ECharts configuration: top-level keys include `title`, `tooltip`, `legend`, `grid`, `xAxis`/`yAxis`, `series`, `dataset`, `dataZoom`, `visualMap`, `toolbox`, and `aria`. A cartesian chart needs its axes and at least one `series`; each series declares its own `type`, such as `'bar'`, `'line'`, `'pie'`, or `'scatter'`.
- **Data shapes:** `series[].data` accepts primitive values or objects such as `{ name, value, itemStyle }`. For row-oriented records, put the records in `dataset.source` and set `series[].encode` to map fields to roles, instead of manually splitting every column. Use `null` for missing values rather than `0`.
- **Stacking and grouping:** series of the same type can share a stack with the same `stack` string. A pie series uses `radius` and `center`; horizontal cartesian charts swap which axis is `category` and which is `value`. Match the series type to the needed mapping instead of arranging unrelated series to look similar.
- **Default updates merge.** `chart.setOption(partialOption)` merges into the current option and never removes or reorders existing components by itself, so send only the series and component fields you want to change. Use stable series `id` values when a particular existing series must receive an update. To remove or reshape the series, pass the complete desired `series` array with `{ replaceMerge: ['series'] }`; to replace the whole chart shape, pass a complete option with `{ notMerge: true }`. With `notMerge`, omitted components are discarded, so include the title, tooltip, aria, axes, and all required parts. Pass `{ lazyUpdate: true }` when `setOption` is called frequently and a deferred update is acceptable.
- **Read what is active:** `chart.getOption()` returns the current option. If old series or axes remain, normal merge did not remove them; use `replaceMerge` with the complete desired array or a complete option with `notMerge` instead of adding more partial updates and hoping components disappear.
- **Asset and label callbacks:** keep label and tooltip formatters cheap; they run while rendering or interacting. Put expensive formatting in prepared data where possible, and escape any HTML that reaches a tooltip formatter.

## Events, actions, and drilldown

- **Click events:** `chart.on('click', (params) => { ... })` receives the clicked component and data. Check `params.componentType === 'series'` before reading `seriesType`, `seriesIndex`, `dataIndex`, `name`, `value`, or `data`. Pass a query as the second argument, such as `chart.on('click', 'series', handler)`, to narrow which component types trigger the handler.
- **Programmatic actions:** `chart.dispatchAction({ type: 'highlight', seriesIndex: 0, dataIndex: 2 })` and the corresponding `downplay`, `showTip`, `hideTip`, or legend actions let application controls drive chart state. Register the listener once and remove it if its lifetime is shorter than the chart's.
- **Blank-area clicks:** ECharts events fire on graphic elements; listen to `chart.getZr().on('click', (event) => { if (!event.target) ... })` when a click outside all marks should reset a selection or drilldown.
- **Drilldown is application state for ordinary series.** The handbook names drilldown as a click use case, but there is no general drilldown UI option for cartesian or pie charts. On click, keep a path stack, fetch the child data, update the option (using `replaceMerge` for the changed series, or a complete option with `notMerge` when axes or series shape change), and keep breadcrumbs, the Back control, the title, and the text alternative in sync. Ignore stale async responses after a newer click or a disposed chart. Some series have their own hierarchical behavior, such as treemap's `leafDepth` and `drillDownIcon` or tree expansion; check the series option before building your own.

## Resize, theme, and lifecycle

- **Resize when the container changes.** Use a `ResizeObserver` on the chart container and call `chart.resize()`. A `window` resize listener alone misses JS and CSS changes that do not resize the page, which the official size guide explicitly calls out. Pass an object form such as `chart.resize({ width: 800, height: 400 })` when an explicit size is needed.
- **Dispose on unmount and before replacing a removed node.** `chart.dispose()` releases the instance and its resources. `echarts.init` on a node that already has an instance warns and returns the existing instance, so call `chart.dispose()` first when you need a fresh instance with new init options. `chart.clear()` clears the rendered content while keeping the instance usable.
- **Theme changes:** register custom themes with `echarts.registerTheme(name, theme)` and pass the name to `echarts.init(el, name)`. ECharts 6 also supports runtime theme changes with `chart.setTheme(name)`. Built-in theme files are shipped under `echarts/theme` (for example `dark` and `v5`) and must be loaded before use, just as the v6 upgrade guide imports `echarts/theme/v5` before initializing with `'v5'`. The 6.1.0 API warns that `setTheme` does not preserve the history of merge-mode updates: keep one complete current option and use `{ notMerge: true }` for updates after theme switching, then verify the title, data, and ARIA survived. Coordinate the page's own color scheme rather than assuming the library changes the surrounding UI.

## Accessibility

ECharts supports generated descriptions through its ARIA component, but this is not enabled by default. Register `AriaComponent`, then set `aria: { enabled: true }` in the option. In 6.1.0, `aria.show` is a deprecated alias, so use `aria.enabled`. ECharts builds a description from the title, series, and data; set `aria.description` when dense data produces a generic or overlong summary. With ARIA enabled, `aria.decal.show: true` adds decal patterns as a secondary encoding to color.

The generated label complements, but does not replace, an accessible table or concise text summary of the same values. `AriaComponent` labels the chart container; it does not make the marks or click drilldowns keyboard-operable. Provide real HTML controls or an equivalent keyboard path for any interaction, and test the accessible name and keyboard route in the rendered page. `web-accessibility-and-themes` owns the full acceptance criteria.

## Renderer, performance, and SSR

- **Canvas or SVG:** Canvas is the default and is recommended for large numbers of elements; the handbook's rule of thumb recommends Canvas above roughly 1,000 data elements. SVG has a memory advantage on low-end devices and stays sharp when zoomed. Some effects remain Canvas-only. Choose the renderer in `echarts.init(el, theme, { renderer: 'svg' })` and register the matching renderer in a tree-shaken build.
- **Large or fast-updating data:** turn animation off with `animation: false` for long renders, batch changes into one `setOption` call, and use `lazyUpdate` when calls are frequent. Test with representative data in the target browser before claiming a speedup. Use Canvas for dense series unless measurements justify SVG.
- **Server-side rendering:** ECharts can return an SVG string with no browser container or DOM. The official pattern is:

```js
const chart = echarts.init(null, null, {
  renderer: 'svg', ssr: true, width: 640, height: 320,
});
chart.setOption({ animation: false /* the rest of the option */ });
const svg = chart.renderToSVGString();
chart.dispose();
```

SSR has no live tooltip or click interaction. For an interactive page, render on the client, or hydrate or lazy-load the client runtime with the same data. Tree-shaken SSR still needs its chart, component, and `SVGRenderer` registrations.

## ECharts MCP server

The Apache ECharts organization hosts an MCP implementation at [apache/echarts-mcp](https://github.com/apache/echarts-mcp) (Apache-2.0). It is separate from the `echarts` library package and exposes one `get-chart` tool: it accepts `title`, `type`, `seriesName`, `data`, and optional `xAxisName`/`yAxisName`, renders a PNG, and returns its path or URL as text. Supported series types in the checked revision are `bar`, `line`, `pie`, `scatter`, `funnel`, `tree`, `treemap`, and `sunburst`.

- **No official npm release was found on 2026-12-24.** The npm package named `echarts-mcp` belongs to a different repository, not Apache ECharts. Clone the Apache repository and follow its `package.json`: install with `npm install`, copy the checked sample `.env.exmaple` to `.env`, then run `npm run start:stdio` for an MCP client that launches stdio servers, or `npm run start` for Streamable HTTP on port 8081 with endpoint `/mcp` (`SERVER_PORT` changes the port). The checked HTTP server is unauthenticated and calls `app.listen(port)` without a host, so it binds all interfaces; do not expose it. Prefer stdio or restrict the listener to loopback in the source or at the OS level before using HTTP.
- **Qualify stdio with this revision.** `npm run start:stdio` starts and serves MCP, but the checked revision writes non protocol lines to stdout: a dotenv banner, the storage path log from `src/storage.js`, and a server-ready line from `src/index.js`. Some MCP clients report JSON parse errors on that stream even when tool calls work. Test your client/version or use a later fixed revision before relying on stdio.
- **Storage defaults are local in the checked source.** Commit `99563f39737fbb810489575132a1fc47b0866526` defaults `STORAGE_MODE` to `local` and writes PNGs below the repository's `tmp/` directory. Cloud storage is optional through the Baidu BOS variables in `.env.exmaple`; the README's cloud-account wording is older than the source. Prefer local mode unless you have configured a bucket and its credentials. Do not put real credentials or private data in the repository.
- **Scope:** this server generates a static image with a fixed theme; it does not return an ECharts option or edit the app's chart code. Use the library APIs in this guide for interactive in-app charts, and use the MCP server only for chart-image requests where that limitation is acceptable.

## Verification and common failures

- In a real browser, verify the container has non-zero size before init, a series actually renders, a `setOption` update replaces the intended data, container resize triggers `chart.resize()`, and unmount calls `chart.dispose()`. Use `testing-strategy` and `ui-evidence-and-recheck` for the verification path. The SVG SSR pattern above can validate rendering without a browser; PNG output requires a Node Canvas implementation, and `ssr: true` is supported only with the SVG renderer. Neither proves pointer, resize, layout, or screen-reader behavior.

| Symptom | Check first |
|---|---|
| A series type or component is missing in a tree-shaken build | Register the matching chart from `echarts/charts`, required components, and one renderer with `echarts.use`. |
| Chart is blank, zero-height, or stays blank after its tab is shown | Give the container width and height before `echarts.init`; call `chart.resize()` after the layout changes. |
| Old series or axes remain after an update | Normal merge never removes or reorders components and ids do not change that. Send the complete desired series array with `{ replaceMerge: ['series'] }`, or a complete option with `{ notMerge: true }`. |
| Resize does not follow CSS-only container changes | Observe the container with `ResizeObserver` and call `chart.resize()`; a window resize listener alone is insufficient. |
| Accessibility label is missing | Register `AriaComponent`, set `aria: { enabled: true }`, and confirm the generated description; add `aria.description` if needed. |
| Duplicate chart warnings or stale behavior after remount | Use `echarts.getInstanceByDom(el)` and call `chart.dispose()` before reusing or removing the node. |

## Related skills

- `chartjs` and `antv` for alternative chart libraries; do not mix their option shapes with ECharts.
- `tob-data-viz-and-density` and `toc-data-viz-and-density` for chart colors, marks, axes, labels, legends, density, and dimensions.
- `web-accessibility-and-themes` for accessible data alternatives, keyboard paths, contrast, and theme acceptance; `web-responsive-and-input` for layout and touch.
- `testing-strategy` and `ui-evidence-and-recheck` for browser evidence; `evidence-and-troubleshooting` when an installed version or API claim needs current-source verification.

## Sources

- Package: [echarts 6.1.0 on npm](https://www.npmjs.com/package/echarts/v/6.1.0), commit `c5a48f5f97d23e5379720870b8444cd05b50ffb4`; repository [apache/echarts](https://github.com/apache/echarts).
- Official handbook: [Get Started](https://echarts.apache.org/handbook/en/get-started/), [Import ECharts](https://echarts.apache.org/handbook/en/basics/import/), [Chart Container and Size](https://echarts.apache.org/handbook/en/concepts/chart-size/), [Event and Action](https://echarts.apache.org/handbook/en/concepts/event/), [Aria](https://echarts.apache.org/handbook/en/best-practices/aria/), [Canvas vs. SVG](https://echarts.apache.org/handbook/en/best-practices/canvas-vs-svg/), [Server-Side Rendering](https://echarts.apache.org/handbook/en/how-to/cross-platform/server/), [ECharts 6 Features](https://echarts.apache.org/handbook/en/basics/release-note/v6-feature/), and [Upgrade from v5 to v6](https://echarts.apache.org/handbook/en/basics/release-note/v6-upgrade-guide/).
- API: [Apache ECharts API](https://echarts.apache.org/en/api.html) and the installed 6.1.0 type declarations for `setOption`, `resize`, `getInstanceByDom`, `setTheme`, and `aria.enabled`.
- MCP server: [apache/echarts-mcp](https://github.com/apache/echarts-mcp), checked at commit `99563f39737fbb810489575132a1fc47b0866526`; its `README.md`, `package.json`, `.env.exmaple`, `src/index.js`, and `src/storage.js`.
