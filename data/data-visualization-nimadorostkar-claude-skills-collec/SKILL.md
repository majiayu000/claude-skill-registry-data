---
name: data-visualization
description: Use when turning data into a chart, or deciding how to show it. Covers choosing the chart for the question, honest axes and scales, color that survives color blindness and grayscale, titles that state the finding, small multiples, and the matplotlib, seaborn, and plotly defaults that mislead. Trigger on "plot this data", "make a chart of these results", "which chart should i use", "this graph is confusing", "visualize the trend". Do not use for architecture or flow diagrams — see the diagrams skill; for charts inside an Excel workbook, see the spreadsheets skill.
metadata:
  category: data
  version: 1.0.0
  tags: [charts, visualization, matplotlib, plotting, color]
---

# Data Visualization

## Purpose

Make a chart that shows one finding, and shows it honestly. Most bad charts are not ugly. They are accurate plots of the wrong thing: a mean where the tail matters, a truncated axis that turns 16% into 300%, or a legend the reader has to decode before they can see anything.

## When to Use

- "Plot this", "chart these results", or "visualize the trend" about a dataset or a query result.
- Choosing between a bar, a line, a scatter, or a table.
- A chart that is confusing, cluttered, or that a reviewer said misleads.
- Producing figures for a report, a slide, a README, or an incident review.

## Capabilities

- Choosing the chart type from the question being answered.
- Axes, scales, and aggregation that do not distort.
- Color: categorical, sequential, and diverging palettes, and accessibility.
- Titles, labels, and annotation that make a chart readable without the surrounding text.
- Small multiples in place of overloaded single panels.
- The defaults in matplotlib, seaborn, and plotly that produce misleading or broken output.

## Inputs

- The data, its shape, and its units.
- The one sentence the reader should come away with, or the question being explored.
- Where the chart will be seen: a slide, a document, a notebook, a dashboard, a phone.

## Outputs

- A chart whose title states the finding and whose axes carry units.
- The code that produced it, saved to a file at the size it will be shown.
- A note of any aggregation or exclusion the chart hides, in its caption.

## Workflow

1. **Write the finding first** — One sentence: what should the reader conclude? "West converts best" calls for a sorted bar chart. "Latency degraded at 14:00" calls for a line over time with the moment marked. If you cannot write the sentence, you are still exploring: make quick, unpolished plots until you can.
2. **Choose the chart by the question** — The question decides the form, not the shape of the data.

   | Question | Chart |
   | --- | --- |
   | How do categories compare? | Bar, sorted by value; horizontal when labels are long |
   | How did it change over time? | Line; bars only for a few discrete periods |
   | How is it distributed? | Histogram, box plot, or ECDF; percentiles for latency |
   | How do two measures relate? | Scatter; hexbin when points overlap |
   | What share of the whole? | Sorted bar of shares; a pie only for two or three parts |
   | How do many series compare? | Small multiples with shared axes |

3. **Set the scales deliberately** — Bars start at zero, because their length is the value. Lines may start elsewhere, because position is the value. Use a log scale when the data spans orders of magnitude, and say so in the axis label. Panels that will be compared share their axes.
4. **Aggregate honestly** — Choose the statistic that matches the claim. Skewed data such as latency, revenue per customer, or file sizes needs percentiles or a distribution, not a mean.
5. **Point the color at the finding** — Grey for context and one accent for the thing the title is about. Label lines directly at their ends instead of using a legend when there are four or fewer.
6. **Label for a reader with no context** — The title states the finding. Axes have units ("ms", "$k per week", "% of sessions"). The caption gives the source, the time range, the time zone, and anything excluded.
7. **Check it the way it will be seen** — Render it at its real size, look at it in grayscale, and reread the title against the numbers.

## Best Practices

- A bar chart with a y-axis that does not start at zero lies by construction. "Zooming in" so the differences show is the most common way agents produce one.
- Never use two y-axes. The apparent correlation is set by two arbitrary scale choices; change either range and the lines cross somewhere else. Use two panels that share the x-axis, or index both series to 100 at the start.
- Sort categorical bars by value unless the categories have a natural order, such as months, age bands, or severity levels. Alphabetical order hides the ranking that is usually the point.
- A title like "Errors over time" restates the axes. "Checkout errors tripled after the 3.2 release" tells the reader what to look for.
- More than four or five lines in one panel is unreadable. Split them into small multiples with `sharey=True`. Without shared axes, every panel fills its own height and every series looks equally large.
- Never encode a difference by red against green alone. About one man in twelve has a red-green color vision deficiency. Use blue and orange, and add markers or direct labels so the chart also survives grayscale printing.
- Use a sequential colormap such as `viridis` for magnitude, and a diverging one such as `RdBu` only when the midpoint means something: zero, a target, or last year. Never use `jet` or a rainbow, which add bands that are not in the data.
- A bar on a log scale has no meaningful length, because zero cannot be drawn. On a log axis, use points.
- When points overlap, as in a scatter of 50,000 rows, the dense regions look the same as the sparse ones. Use transparency, `hexbin`, or a 2D histogram.

## Examples

**Bars that exaggerate, and the fix:**

```python
import matplotlib
matplotlib.use("Agg")                               # no display on a server or in CI
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator, PercentFormatter

regions = ["Central", "East", "North", "South", "West"]
conversion = [0.033, 0.029, 0.031, 0.034, 0.036]

# Wrong: the axis is "zoomed in", so West's bar is nearly three times North's
# for a 16% difference. Alphabetical order hides the ranking, and the title
# names the chart instead of the finding.
fig, ax = plt.subplots()
ax.bar(regions, conversion)
ax.set_ylim(0.028, 0.037)
ax.set_title("Conversion by region")
plt.close(fig)

# Right: zero baseline, sorted, labelled with values, one accent color, and a
# title that says what the chart shows.
values, labels = zip(*sorted(zip(conversion, regions)))   # ascending: the top bar is the largest
fig, ax = plt.subplots(figsize=(7, 3.5), layout="constrained")
bars = ax.barh(labels, values, color="#9aa5b1")
bars[-1].set_color("#1f5fbf")
ax.bar_label(bars, labels=[f"{v:.1%}" for v in values], padding=3)
ax.xaxis.set_major_locator(MultipleLocator(0.01))   # whole percents, so labels are not repeated
ax.xaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
ax.set_xlim(0, max(values) * 1.15)                  # room for the labels
ax.set_title("West converts best, at 3.6%. East is lowest, at 2.9%", loc="left")
ax.spines[["top", "right"]].set_visible(False)
fig.savefig("conversion_by_region.png", dpi=200)
plt.close(fig)                                      # every open figure holds its memory
```

**Latency: the mean hides the incident:**

```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import StrMethodFormatter

rng = np.random.default_rng(7)
ts = pd.date_range("2026-03-02 09:00", periods=36_000, freq="s", tz="UTC")
latency = rng.lognormal(mean=4.0, sigma=0.5, size=ts.size)     # skewed, as latency is
slow = (ts >= "2026-03-02 14:00") & (ts < "2026-03-02 14:30")
latency[slow & (rng.random(ts.size) < 0.03)] *= 20             # 3% of requests stall
requests = pd.DataFrame({"latency_ms": latency}, index=ts)

# Wrong: one line, the mean. 3% of requests got twenty times slower, and the
# mean rose by about 60%. The chart says "a little slower".
fig, ax = plt.subplots()
requests["latency_ms"].resample("5min").mean().plot(ax=ax)
plt.close(fig)

# Right: the percentiles an SLO is written in, labelled where the lines end, on
# a log scale because they span two orders of magnitude during the incident.
pct = requests["latency_ms"].resample("5min").quantile([0.5, 0.95, 0.99]).unstack()
fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
for q, name in [(0.5, "p50"), (0.95, "p95"), (0.99, "p99")]:
    (line,) = ax.plot(pct.index, pct[q])
    ax.annotate(name, (pct.index[-1], pct[q].iloc[-1]), xytext=(4, 0),
                textcoords="offset points", va="center", color=line.get_color())
ax.axvspan(pd.Timestamp("2026-03-02 14:00", tz="UTC"), pd.Timestamp("2026-03-02 14:30", tz="UTC"),
           color="#f2c94c", alpha=0.25, lw=0)
ax.set_yscale("log")
ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))   # 1,000 rather than 10^3
ax.set_ylabel("Latency (ms, log scale)")
locator = mdates.AutoDateLocator(tz="UTC")
ax.xaxis.set_major_locator(locator)
ax.xaxis.set_major_formatter(mdates.ConciseDateFormatter(locator, tz="UTC"))
ax.set_xlabel("Time (UTC)")
ax.set_title("p99 latency rose sevenfold from 14:00 to 14:30. The median barely moved", loc="left")
fig.savefig("latency_percentiles.png", dpi=200)
plt.close(fig)
```

## Notes

- seaborn's `barplot` and `pointplot` draw the mean with a bootstrapped 95% confidence interval by default. Readers take the error bars for the standard deviation or the range. Say which in the caption, or pass `errorbar="sd"` or `errorbar=None`. Before seaborn 0.12 the argument was `ci=`.
- matplotlib keeps every figure in memory until it is closed, and warns once more than 20 are open. A loop that saves a chart per customer needs `plt.close(fig)` after each `savefig`.
- Labels clipped at the edge of a saved PNG come from the default layout. Pass `layout="constrained"` to `plt.subplots` (matplotlib 3.5 and later), or `bbox_inches="tight"` to `savefig`.
- plotly's `write_html` embeds all of plotly.js, several megabytes, in every file. `include_plotlyjs="cdn"` makes the file small, but it then needs a network connection to open.
- `PercentFormatter(decimals=0)` rounds the tick values, not the tick positions. On an axis that matplotlib ticks every 0.5%, it prints "0%, 0%, 1%, 2%, 2%". Set a `MultipleLocator` that matches the precision you format to.
- A pandas `DataFrame.plot()` uses the index as the x-axis. A frame with a default integer index plots against row numbers, which looks plausible for time series that were never sorted.
- Readers judge length on a common baseline far more accurately than angle or area. That is why a sorted bar chart beats a pie, and a dot plot beats a bubble chart, whenever the values are close.
