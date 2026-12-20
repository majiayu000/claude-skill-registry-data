---
name: macro-regime
description: Pulls yield curve, high-yield spread, financial conditions, Sahm rule, CPI and fed funds from FRED and prints a simple red-flag regime table.
---

# Macro regime

## What it pulls

Seven series from the [FRED](https://fred.stlouisfed.org/) public CSV endpoint `https://fred.stlouisfed.org/graph/fredgraph.csv?id=<SERIES>`. Free, no key.

`T10Y2Y` (10Y minus 2Y), `T10Y3M` (10Y minus 3M), `BAMLH0A0HYM2` (ICE BofA US high-yield option-adjusted spread), `NFCI` (Chicago Fed National Financial Conditions Index), `SAHMREALTIME` (Sahm rule recession indicator), `CPIAUCSL` (CPI, year over year is computed), `FEDFUNDS`.

## Run

```bash
pip install -r bots/requirements.txt
python bots/macro-regime/bot.py
```

Writes `bots/out/macro-regime_<date>.csv`.

## Read the report

- First table: latest value, change over one month, and the 5-year percentile of each series.
- Regime table, one rule per row, flag RED when the rule is hit:

| Signal | RED when |
|---|---|
| Curve 10Y-2Y, 10Y-3M | below 0 |
| High-yield OAS | 5.0 or higher |
| NFCI | above 0 |
| Sahm rule | 0.50 or higher |
| CPI year over year | above 3.0% |
| Real fed funds (fed funds minus CPI yoy) | above 2.0 |

- Regime = count of RED rows. 0 to 1 risk-on, 2 to 3 late-cycle caution, 4 or more risk-off. These are the bot's own simple thresholds, edit them at the top of `rules()` in `bot.py`.

## Schedule

Daily, 13:00 UTC.

## How the desk uses it

`head-of-desk` reads the regime line first and cuts size when it moves a step toward risk-off.
