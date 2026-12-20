---
name: cftc-hedge-fund-positioning
description: Pulls the CFTC Traders in Financial Futures report and shows Leveraged Funds net positions in S&P 500, Nasdaq-100, 2Y and 10Y Treasury, EUR, JPY, VIX and CME Bitcoin futures with weekly change and 3-year percentile.
---

# CFTC hedge fund positioning

## What it pulls

The [Commitments of Traders, Traders in Financial Futures (futures only)](https://publicreporting.cftc.gov/) report through the CFTC Public Reporting Environment Socrata API, dataset `gpe5-46if` (`https://publicreporting.cftc.gov/resource/gpe5-46if.json`). Free, no key. The **Leveraged Funds** category is the hedge fund bucket.

Markets: E-mini S&P 500, E-mini Nasdaq-100, 10Y and 2Y Treasury notes, Euro FX, Japanese yen, VIX futures, CME Bitcoin.

## Run

```bash
pip install -r bots/requirements.txt
python bots/cftc-hedge-fund-positioning/bot.py
python bots/cftc-hedge-fund-positioning/bot.py --markets "E-mini S&P 500,VIX futures" --years 5
```

Writes `bots/out/cftc-hedge-fund-positioning_<date>.csv`.

## Read the report

- **long / short / net**: Leveraged Funds contracts, net = long minus short.
- **net_wk_chg**: change in net since the previous weekly report.
- **net_pct_oi**: net as a share of total open interest.
- **pctile_3y**: where today's net sits among the last three years of weekly nets. 0 is the most short, 100 the most long. The last line lists readings in the top or bottom decile.
- The report is as of Tuesday and comes out the following Friday.

## Schedule

Weekly, Friday 21:30 UTC.

## How the desk uses it

`head-of-desk` checks whether the funds are already crowded on the side of a planned index, rates or FX idea.
