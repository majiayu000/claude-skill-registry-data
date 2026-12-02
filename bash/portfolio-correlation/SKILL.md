---
name: portfolio-correlation
description: Correlation of daily returns between two tickers in a combined local price CSV, with a concentration warning above 0.8. Two 'different' stocks that move as one are one risk.
area: Portfolio
data_needs: csv
---

# Portfolio Correlation

Correlation of daily returns between two tickers in a combined local price CSV, with a concentration warning above 0.8. Two 'different' stocks that move as one are one risk.

## How to run

```bash
python3 scripts/portfolio-correlation.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
