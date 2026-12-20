---
name: vix-term-structure
description: Reads Cboe's VIX9D, VIX, VIX3M, VIX6M and VVIX history and reports contango or backwardation, term ratios and 3-year percentiles.
---

# VIX term structure

## What it pulls

Cboe index history files, `https://cdn.cboe.com/api/global/us_indices/daily_prices/<INDEX>_History.csv` for VIX9D, VIX, VIX3M, VIX6M and VVIX (see [Cboe VIX data](https://www.cboe.com/tradable_products/vix/vix_historical_data/)). Free, no key.

## Run

```bash
pip install -r bots/requirements.txt
python bots/vix-term-structure/bot.py
python bots/vix-term-structure/bot.py --years 5 --days 10
```

Writes `bots/out/vix-term-structure_<date>.csv` (last 250 sessions).

## Read the report

- **9D/VIX**, **VIX/3M**, **3M/6M**: ratios of neighbouring points on the curve. Above 1.00 is backwardation (near-term vol above later vol), below 1.00 is contango.
- **pctile**: where today sits among the last years of readings.
- **VVIX**: the volatility of VIX itself.
- The shape line says full contango, backwardation (VIX above VIX3M) or mixed.

## Schedule

Daily, 21:30 UTC, after the US close.

## How the desk uses it

`market-maker` widens its quotes and `head-of-desk` cuts size when the shape flips to backwardation.
