---
name: dividend-screener
description: Screens a local dividend CSV by yield, payout-ratio safety and years of dividend growth. A huge yield with an unsafe payout ratio is rejected, not celebrated.
area: Dividend
data_needs: csv
---

# Dividend Screener

Screens a local dividend CSV by yield, payout-ratio safety and years of dividend growth. A huge yield with an unsafe payout ratio is rejected, not celebrated.

## How to run

```bash
python3 scripts/dividend-screener.py <input> [options]
```

Input is a local file (CSV or JSON) — no network, no API key. Output is
JSON on stdout and always carries the disclaimer field. This skill never
places orders and never talks to a broker; it only analyses local files
to support a human decision process.

## Safety

Educational only - not financial advice. Past patterns in local example
data say nothing about future results.
