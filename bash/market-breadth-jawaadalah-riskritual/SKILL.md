---
name: market-breadth
description: Measures what share of tickers in a combined local price CSV trade above their moving average, so market health is a number, not a feeling.
area: Market Regime
data_needs: csv
---

# Market Breadth

Measures what share of tickers in a combined local price CSV trade above their moving average, so market health is a number, not a feeling.

## How to run

```bash
python3 scripts/market-breadth.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
