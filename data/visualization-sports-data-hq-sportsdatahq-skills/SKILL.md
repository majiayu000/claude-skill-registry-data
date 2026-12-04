---
name: visualization
description: "Use when the user wants a chart, plot, graph, map or shareable image of any sports numbers, for any sport, in plain wording: 'chart this', 'make this look good for a post', 'bar chart of the leaders', 'graph Elo over time', 'shot map picture', 'heatmap of where he shoots', 'draw the win probability curve', 'image I can share', 'terminal chart'. Use this whenever the answer should be a picture rather than a table, including a chart of a model against the market and right after another skill's analysis. Load this skill first, before calling any data tool; it says which tools to call. Produces a clean chart card: one headline that states the finding, one accent colour, direct labels instead of a legend, and a source line with sample size, as runnable matplotlib code or a terminal chart. Not for analysis with no picture wanted (run the relevant skill or call the tools directly)."
metadata:
  version: 3.0.0
  author: SportsDataHQ
---

# Visualization: shareable chart cards

Turn numbers from a tool call or another skill into one chart that makes one point and can be posted as is. Visualization costs no credits on its own: it renders data already pulled. If the data is not in the conversation yet, pull it first with your sport's SportsDataHQ MCP tools (hockey `get_shot_map`, basketball `get_shot_chart`, football `get_plays`, baseball `get_pitches`, soccer `get_events`, tennis `get_match`, golf `get_leaderboard`, UFC `get_fight`, cricket `get_deliveries`, any sport `get_team_stats` or `get_leaders`).

## Rules for numbers

- Plot only numbers produced by a tool call or a skill run in this session; never invent or recall values from memory.
- Put the source (tool and arguments), sample size and season convention in the footer.
- If the data is too thin to plot honestly, say "not enough data" instead of drawing a trend.
- The headline may only claim what the plotted numbers show. "Doubled" needs a number that doubled.

## Pick the form first

| The point | Chart |
|---|---|
| Something changed over seasons or games | Line, the series that matters in the accent colour and the rest in grey |
| Ranking (leaders, teams, books) | Horizontal bars, sorted, value printed at the bar end |
| Two numbers, before and after | Hero number card: the old number in grey, the new one big in the accent |
| Where on the ice, court, pitch or field | Shot map or heatmap on the surface outline |
| Model against the market | Dots per game, model on one axis and the no-margin market on the other, with the diagonal |
| Calibration | Predicted bucket against actual rate, with the diagonal and bucket counts |

One chart, one point. If the user wants several points, make several cards.

## The card

- **Canvas:** square 1080x1080 (posts) or 1080x1350 (4:5 feeds). Warm off-white background `#F7F5F0`, ink `#141414`, muted text `#6B6860`, gridlines `#E2DED5`, secondary series `#C9C4B9`.
- **One accent colour** for the series that carries the point. Use the sport's brand accent when known (basketball `#E39A12`, football `#F07A2C`, hockey `#1FA9D6`), otherwise any single strong colour. Text in the accent uses a darker shade for contrast.
- **Headline** at the top: the finding in 8 words or fewer, bold condensed capitals ("THE LONG TWO IS ALMOST DEAD"), not the chart's topic ("Shot zones by season"). A one-line subtitle under it says what is measured.
- **Direct labels** at the line ends or bar ends. No legend box. Label the first and last values that matter.
- **Phone-sized type:** nothing under about 4% of the canvas height. Few gridlines, no chart border, no 3D, no gradients.
- **Axis honesty:** bar charts start at zero; a line chart that does not start at zero has no solid baseline at the bottom. Times in m:ss, rates as %.
- **Footer:** a thin rule, then `Source: <tool>, <seasons>, n = <count>` on the left. The user may add their own handle or site on the right; ask instead of adding one.

## Template (matplotlib)

```python
import matplotlib.pyplot as plt

BG, INK, MUTED, GRID, LO = "#F7F5F0", "#141414", "#6B6860", "#E2DED5", "#C9C4B9"
ACCENT = "#E39A12"            # the sport's accent
HEAD = {"family": "sans-serif", "weight": "black", "stretch": "condensed"}

def card(x, series, focus, headline, subtitle, source, fmt="{:.0f}%", out="card.png"):
    """series: {label: [y values]} ; focus: the label drawn in the accent colour."""
    fig = plt.figure(figsize=(6, 6), dpi=180, facecolor=BG)
    fig.add_artist(plt.Rectangle((0, 0.99), 1, 0.01, transform=fig.transFigure, color=ACCENT, lw=0))
    fig.text(0.07, 0.93, headline.upper(), color=INK, fontsize=26, va="top", **HEAD)
    fig.text(0.07, 0.84, subtitle, color=MUTED, fontsize=11, va="top")
    ax = fig.add_axes([0.07, 0.16, 0.74, 0.62], facecolor=BG)
    for label, ys in series.items():
        main = label == focus
        ax.plot(x, ys, color=ACCENT if main else LO, lw=3.2 if main else 2, zorder=3 if main else 2)
        ax.text(x[-1], ys[-1], f"  {label} {fmt.format(ys[-1])}" if main else f"  {label}",
                color=ACCENT if main else MUTED, fontsize=11, weight="bold" if main else "normal", va="center")
    ax.grid(axis="y", color=GRID, lw=0.8); ax.set_axisbelow(True)
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=10, length=0)
    fig.add_artist(plt.Line2D([0.07, 0.93], [0.09, 0.09], color=GRID, lw=1, transform=fig.transFigure))
    fig.text(0.07, 0.05, source, color=MUTED, fontsize=9, va="center")
    fig.savefig(out, facecolor=BG)
```

Call it with the pulled values, for example `card(seasons, {"Long twos": long2, "Threes": threes}, "Long twos", "The long two is almost dead", "Share of NBA shots by zone, regular season", "Source: get_shot_chart, 2005-2026, n = 4,470,166 shots")`. Adapt the same frame for bars, hero numbers or a surface map; keep the background, headline, accent and footer.

If the user has the fonts installed, a condensed display face for the headline and a plain grotesque for the rest look better than the default; say which line to change.

## Terminal chart

When the user wants it in the terminal, or cannot run Python:

```
LONG TWOS, SHARE OF NBA SHOTS
2004-05  ██████████████████████████████ 30.1%
2014-15  ████████████████████ 20.4%
2025-26  ████████ 7.9%
Source: get_shot_chart, regular season
```

Scale bars to the terminal width and print the value at each bar end.

## Before you hand it over

1. Does the headline say the finding, and do the plotted numbers support every word?
2. Is the accent on the one series that matters and everything else grey?
3. Is every line or bar labelled directly, with no legend needed?
4. Is the source line there with the tool, seasons and sample size?

## Anti-patterns

| Rationalization | Why it is wrong | Do this instead |
|---|---|---|
| "Visualize first, get the data later" | Charts without the numbers are decoration | Pull or run the source skill first |
| "A legend is fine" | Readers on a phone will not match colours to a key | Label each series at its end |
| "Every series in its own colour" | Nothing stands out, so there is no point | One accent, the rest grey |
| "Title it by topic" | "Shot zones by season" says nothing | State the finding |
| "Compute the metric inside the plotting script" | Creates a second source of truth | Pass computed values in from the analysis |
| "Show everything on one dashboard" | A chart that shows everything says nothing | One card per point |

## What to do next

| Finding | Next skill |
|---|---|
| Need the analysis before the chart | the sport's preview or research skill, `backtesting`, `prediction-tracker` |
| Calibration chart looks off | `probability-calibration` |
| Model against the market chart wanted | `market-vs-model` for the numbers first |

## Credits

- Sequences (last 5, recent form, a run of results) are quoted in the order the tool returns them, with dates; never retell them from memory. Lists in the answer must match the tool rows.
- Out of credits: if a call is refused for credits, pass on the API's message as it comes (it says when free credits refill and how to add more), and stop; don't retry or switch tools to get around it.
- No key, or the server is not connected: say so once and give the free key (no card): https://app.sportsdatahq.com/signup?utm_source=skills&utm_medium=sports-analytics-core&utm_campaign=visualization
