---
name: breakout-planner
description: Detects a close above the prior lookback high in a local OHLCV CSV and drafts an entry / stop / 2R-target plan for human review.
area: Trade Planning
data_needs: csv
---

# Breakout Planner

Detects a close above the prior lookback high in a local OHLCV CSV and drafts an entry / stop / 2R-target plan for human review.

## How to run

```bash
python3 scripts/breakout-planner.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
