---
name: chartjs
description: "Use when implementing, updating, or debugging a Chart.js v4 chart in a web app, covering installation and tree-shakable registration, canvas setup, data parsing, scale and time-adapter configuration, updates and lifecycle, plugins, accessibility, and performance checks."
metadata:
  author: "devcui"
  version: "1.0.0"
---

# Chart.js

Original USEAI guidance for Chart.js v4 in the browser, checked on 2026-12-24 against the published `chart.js` 4.6.3 package and its official documentation updated 2026-12-06. It owns the library mechanics and bundles no Chart.js code or assets. Chart.js is an MIT-licensed open-source project at [chartjs.org](https://www.chartjs.org/) and [github.com/chartjs/Chart.js](https://github.com/chartjs/Chart.js).

## Scope and version check

- **Confirm the installed release first.** Run `npm ls chart.js` or read the lockfile and installed package metadata. The constructor, registration paths, and option names below are checked against 4.6.3. If the project pins another release, especially v2 or v3, use that release's documentation and migration guide instead of copying another major's option layout.
- **Own the chart mechanics, not the visual system.** Choose chart type, palette, axes, labels, legend, density, and chart dimensions with `tob-data-viz-and-density` for enterprise PC Web, `toc-data-viz-and-density` for consumer mobile and H5, or the product's named design system. Chart.js defaults are library defaults, not a visual sign-off.
- **Keep wrappers in their lane.** A framework wrapper such as `react-chartjs-2` or `vue-chartjs` owns component lifecycle and prop names; check its installed version and peer range against `chart.js`. Chart.js still needs a real canvas or a Canvas-compatible object, so create charts after the canvas exists when server rendering.

## Install and register only what you need

Install with `npm install chart.js` and keep one Chart.js major shared by the app, wrappers, and plugins.

- **Fast path:** `import Chart from 'chart.js/auto'` registers all controllers, elements, scales, and plugins. The official docs call this the quick start and note that it gives up tree-shaking.
- **Smaller bundle:** import named components from `chart.js` and call `Chart.register(...)`. Register at least the entries your chart type needs, then add the optional plugins you actually use.

| Chart to draw | Required registrations |
|---|---|
| Bar | `BarController`, `BarElement`, `CategoryScale`, `LinearScale` |
| Line | `LineController`, `LineElement`, `PointElement`, `CategoryScale`, `LinearScale` |
| Scatter | `ScatterController`, `PointElement`, `LinearScale` |
| Bubble | `BubbleController`, `PointElement`, `LinearScale` |
| Doughnut or pie | `DoughnutController` or `PieController`, `ArcElement` |
| Polar area | `PolarAreaController`, `ArcElement`, `RadialLinearScale` |
| Radar | `RadarController`, `LineElement`, `PointElement`, `RadialLinearScale` |

Common optional plugins are `Legend`, `Tooltip`, `Title`, `SubTitle`, `Filler` for area fills, and `Decimation`. The subtitle export is spelled `SubTitle` in 4.6.3. For a time axis with manual registration, also add `TimeScale` or `TimeSeriesScale` and use a date adapter as described below. Missing controllers, elements, and scales usually produce a console error; missing feature plugins leave that feature out.

## First working chart

Give each chart its own container. The container controls display size and supplies the positioning context that responsive resizing needs; the canvas carries the accessible name.

```html
<div class="chart-frame">
  <canvas
    id="orders-chart"
    role="img"
    aria-label="Orders per month: January 42, February 58, March 47"
  ></canvas>
</div>
```

```css
.chart-frame {
  position: relative;
  height: var(--chart-height); /* supplied by the visual owner or product layout */
  min-width: 0;
}
```

```js
import {
  BarController, BarElement, CategoryScale, Chart, Legend, LinearScale, Tooltip,
} from 'chart.js';

Chart.register(BarController, BarElement, CategoryScale, LinearScale, Tooltip, Legend);

const ordersChart = new Chart(document.getElementById('orders-chart'), {
  type: 'bar',
  data: {
    labels: ['January', 'February', 'March'],
    datasets: [{ label: 'Orders', data: [42, 58, 47] }],
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
  },
});
```

Keep the returned instance for later updates. The chart fills the container height because `maintainAspectRatio` is false; the owning visual layer or product layout supplies `--chart-height`. See the responsive rules below before changing either setting.

## Data shapes and parsing

`type`, `data.datasets`, and each dataset's `data` are the core of the configuration. `data.labels` supplies the index-axis labels for primitive values and must cover the longest dataset.

| Input | Shape and use |
|---|---|
| Indexed values | `labels: ['Jan', 'Feb']` with dataset `data: [12, 19]`; the label at the same index labels the value. |
| Explicit coordinates | Dataset `data: [{ x: 'Jan', y: 12 }, ...]`; use object points for time and numeric coordinates. Bubble points add `r`: `{ x, y, r }`. |
| Keyed object | Dataset `data: { Jan: 12, Feb: 19 }`; property names become index labels and values become the value scale. |
| Custom objects | Set `parsing: { xAxisKey: 'month', yAxisKey: 'total' }` on the chart options or dataset. Doughnut, pie, radar, and polar area use `parsing: { key: 'value' }`. |

- **Missing values:** use `null` for a skipped value; do not replace it with `0`, which would plot a real zero.
- **Parsing:** with parsing enabled, Chart.js reads raw labels and objects into the chart's internal values. Set `parsing: false` at chart or dataset level only when the data is already in the internal format the controller and scales expect. Use `parsing: false` with sorted, prepared points as a performance measure, not as a way to silence data-shape errors.
- **Time axes:** a time or timeseries axis requires both a date library and a matching adapter loaded before charts are created. For example, install `date-fns` and `chartjs-adapter-date-fns`, import `'chartjs-adapter-date-fns'` after `chart.js`, and set `options.scales.x.type` to `'time'`. The data can then use numeric epoch milliseconds in `{ x, y }` points, or date strings that the loaded adapter parses. Other adapters are listed in the Chart.js ecosystem; use only one.

## Configuration anchors

- **Namespaces matter.** Chart-wide behaviour is under `options`; dataset overrides are on the dataset object; axes are under `options.scales`; plugins are configured under `options.plugins` by plugin id. An option in the wrong namespace is ignored, so match the API page for the specific chart type.
- **Axes:** cartesian charts default to scale IDs `x` and `y`; radial charts default to `r`. Set `type` on a scale when the default is wrong, such as `x: { type: 'time' }` or a logarithmic value axis. Bind a dataset to another scale with `xAxisID`, `yAxisID`, or `rAxisID`, and give nonstandard scale IDs an explicit `type` and `position`.
- **Scope and limits:** `min` and `max` set hard scale ends and can hide out-of-range data. `suggestedMin` and `suggestedMax` only extend the automatic data range. Use the owning visual skill's zero-baseline and tick rules when choosing these values.
- **Stacking:** for a vertical stacked bar chart, set `stacked: true` on both `scales.x` and `scales.y`, as the official stacked sample does. A dataset's `stack` name creates separate stack groups; `stacked: 'single'` stacks positive and negative values together.
- **Mixed chart types:** put `type` on each dataset when mixing, for example bars plus a line. Chart-type defaults are resolved at dataset level in a mixed chart, so set the shared scales and options explicitly instead of assuming one type's defaults apply to every dataset.
- **Built-in plugins:** title, subtitle, legend, and tooltip are configured at `options.plugins.title`, `.subtitle`, `.legend`, and `.tooltip`. Disable one for a chart with its `display` or `enabled` option; any plugin can be disabled for one chart with `options.plugins[pluginId] = false`.
- **Per-value styling:** scriptable options accept a function receiving a context. Check `context.type === 'data'` before using `context.dataIndex`, `context.raw`, or `context.parsed`; chart, scale, tick, and tooltip contexts expose different fields. Canvas drawing uses concrete color values, so resolve a design token to its final color in JavaScript rather than passing a CSS variable string into a chart option.

## Updates and lifecycle

- **Reuse the instance.** Changing data and calling `chart.update()` is normal operation. Creating another `new Chart` for the same canvas while one exists is not; call `destroy()` on the existing instance before reusing that canvas. Keep one chart per canvas and clear it on unmount in framework code.
- **Update data, then update once.** Change the dataset data you own, or `chart.data.labels`, and call `chart.update()` once after the batch. For a dataset using object points on a time axis, append `{ x, y }` with the proper x value; pushing a label plus a number adds a point with no x and it will not draw. With decimation active, `dataset.data` is a getter returning the sampled copy while the array you supplied remains on `dataset._data` (see the decimation rules below). In that state, pushing to `dataset.data` does not change the source data: mutate the original array you retained (the example's `points`) or assign a complete replacement array to `dataset.data`, then call `chart.update()`.
- **Update options deliberately.** Mutating `chart.options` in place preserves the other options and values Chart.js computed. Assigning a new options object replaces the old options, as if the chart were created with that object; update nested fields when only one setting should change. Changing a scale's id or type replaces the scale instance, so re-read `chart.scales` afterward.
- **Skip or stop motion.** `chart.update('none')` performs one update without animation, which suits rapid refreshes. `chart.stop()` stops the current animation, and `chart.render()` only redraws existing elements; it does not process new data. `chart.resize(width?, height?)` handles a manual size change, and `chart.destroy()` removes Chart.js's references and event listeners.

## Responsive canvas and accessibility

- **Container, not canvas, controls size.** `responsive` defaults to `true`; Chart.js measures the parent container. Each canvas needs a dedicated, relatively positioned parent, and that parent should own the CSS width and height. Do not set viewport-relative canvas width/height attributes or inline canvas sizes, which distort the render size. In a flex or grid layout, give the chart container `min-width: 0`.
- **Choose the aspect rule.** `maintainAspectRatio` defaults to `true`. To fit a fixed-height container, as in the example above, set it to `false`. Otherwise `aspectRatio` controls width divided by height; radial charts default to 1 and other chart types to 2. `resizeDelay` debounces resize handling. For print or a manual container change, call `chart.resize()` after layout settles.
- **Canvas needs a text alternative.** Screen readers cannot read the canvas pixels. The official accessibility page makes the page author responsible for an accessible canvas: add `role="img"` and a specific `aria-label`, or place meaningful fallback content between the canvas tags. Put the same data in nearby text or an accessible table, and make every value reachable without hovering so the canvas-drawn tooltips are not the only path. `web-accessibility-and-themes` owns the complete acceptance criteria.
- **Honor reduced motion in app code.** Chart.js 4.6.3 animates by default and does not read the operating-system reduced-motion preference. For a persistent reduced-motion rule, set `options.animation = false` when creating the chart, or disable the relevant transitions. `chart.update('none')` skips animation only for that one update and does not disable hover or other transitions by itself. `interaction-motion` owns the motion policy.

## Plugins

- Use a plugin locally by adding it to the chart config's `plugins` array, or share it by registering it with `Chart.register(plugin)`. Inline plugins are not globally registered and cannot satisfy extensions that require registration; register shared or registration-dependent plugins instead.
- Every plugin needs a unique `id`, hooks such as `beforeDraw` or `afterDraw`, and optional defaults. Chart-level options for it live under `options.plugins[id]`. When drawing on `chart.ctx`, save and restore the context and use values such as `chart.chartArea` instead of hardcoded coordinates.
- Data labels are not built in. Add a separately maintained data-label plugin only when the visual owner requires them, and verify its compatibility with the installed Chart.js version. In tree-shaken builds, register `Filler` before using dataset `fill` for filled line or area charts.

## Performance for large datasets

- **Remove work before optimizing it.** Disable animation for large charts (`options.animation = false`) and omit point markers when the line carries the reading (`pointRadius: 0` or an elements default). When the x values are unique, sorted, and consistent across datasets, set `normalized: true`; supply prepared internal-format data with `parsing: false` to skip parsing. The performance page also covers `ticks.sampleSize`, fixed tick rotation, `spanGaps`, and `showLine`.
- **Decimation is for line charts.** The built-in decimation plugin requires a line dataset with `indexAxis: 'x'`, a linear or time x-axis, `parsing: false`, a dataset object that is extensible (not frozen, sealed, or made non-extensible), and more visible points in the current x-axis range than its `threshold` (default `4 * canvas width`). `lttb` suits trend shape with few samples; `min-max` preserves peaks in noisy signals. In 4.6.3 set `options.parsing = false` at chart level because that is the value the plugin checks. While active, the plugin stores the original array on `dataset._data` and replaces `dataset.data` with the sampled points.

```js
// points: sorted, unique {x, y} objects with numeric x for the linear axis
const denseChart = new Chart(document.getElementById('signal-chart'), {
  type: 'line',
  data: {
    datasets: [{
      label: 'Signal',
      data: points,
      indexAxis: 'x',
      pointRadius: 0,
    }],
  },
  options: {
    parsing: false,
    normalized: true,
    animation: false,
    plugins: { decimation: { enabled: true, algorithm: 'min-max' } },
    scales: { x: { type: 'linear' } },
  },
});
```

Measure a representative dataset in the target browser before claiming a performance gain. Decimation changes the rendered points, and the default tooltip reads the decimated data, so keep the original array outside Chart.js for tables and exports. If exact hover values are required, disable decimation or replace the default tooltip with callbacks or external-tooltip code that looks up the retained original data.

## Verification and common failures

- In a real browser, check that the canvas has non-zero size after layout, the expected labels and values render, one data update works, resizing works, and unmounting destroys the chart. `Chart.getChart(canvas)` returns the live instance or `undefined`; use it to confirm there is one instance per canvas after mount and none after destroy. A Node canvas smoke test can validate registration and configuration, but it does not prove browser layout, input, responsive, or screen-reader behavior. Use `testing-strategy` and `ui-evidence-and-recheck` for the verification path.

| Symptom | Check first |
|---|---|
| Console reports an unregistered controller, element, or scale | Register every part the chart uses, or import `chart.js/auto` for a prototype. |
| Canvas is blank or zero-height | The chart was created after the canvas existed; the parent is dedicated, positioned, and non-zero; `maintainAspectRatio: false` when only container height is fixed. |
| Time axis throws or has no ticks | `TimeScale` or `TimeSeriesScale` is registered; the date library and adapter are installed and the adapter is loaded before creating the chart. |
| Fill, tooltip, legend, or decimation is missing | The matching plugin is registered in a tree-shaken build and is not disabled or misconfigured under `options.plugins`. |
| Chart does not react to new data | Mutate the array you supplied to the dataset (or replace `dataset.data`) and call `chart.update()`, not the decimated view; object-point time datasets need an `x` value on every new point. |
| An old chart remains after a rerender | Reuse the stored instance; destroy it before reusing its canvas and clean it up on unmount. |

## Related skills

- `tob-data-viz-and-density` and `toc-data-viz-and-density` for chart colors, marks, axes, labels, legends, and density.
- `web-accessibility-and-themes` for the accessible alternative, keyboard path, contrast, and theme acceptance; `interaction-motion` for reduced-motion policy.
- `web-responsive-and-input` for responsive layout and touch behavior; `testing-strategy` and `ui-evidence-and-recheck` for browser evidence.
- `evidence-and-troubleshooting` when an installed version or an API claim needs current-source verification.

## Sources

- Package and release: [chart.js 4.6.3 on npm](https://www.npmjs.com/package/chart.js/v/4.6.3) and [v4.6.3 tag](https://github.com/chartjs/Chart.js/releases/tag/v4.6.3), commit `027cc91d6ef936d545bb4eb630aecf298240c02a`.
- Official docs, updated 2026-12-06: [installation](https://www.chartjs.org/docs/latest/getting-started/installation.html), [integration](https://www.chartjs.org/docs/latest/getting-started/integration.html), [data structures](https://www.chartjs.org/docs/latest/general/data-structures.html), [options](https://www.chartjs.org/docs/latest/general/options.html), [responsive charts](https://www.chartjs.org/docs/latest/configuration/responsive.html), [accessibility](https://www.chartjs.org/docs/latest/general/accessibility.html), [updating charts](https://www.chartjs.org/docs/latest/developers/updates.html), [API](https://www.chartjs.org/docs/latest/developers/api.html), [plugins](https://www.chartjs.org/docs/latest/developers/plugins.html), [animations](https://www.chartjs.org/docs/latest/configuration/animations.html), [time axis](https://www.chartjs.org/docs/latest/axes/cartesian/time.html), [axes](https://www.chartjs.org/docs/latest/axes/), [decimation](https://www.chartjs.org/docs/latest/configuration/decimation.html), [performance](https://www.chartjs.org/docs/latest/general/performance.html), [mixed charts](https://www.chartjs.org/docs/latest/charts/mixed.html), and [using from Node.js](https://www.chartjs.org/docs/latest/getting-started/using-from-node-js.html).
- Date adapter: [chartjs-adapter-date-fns 3.0.0 README](https://github.com/chartjs/chartjs-adapter-date-fns) (side-effect import and date-fns setup).
