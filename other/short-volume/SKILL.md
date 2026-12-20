---
name: short-volume
description: Reads FINRA daily short sale volume files for a watchlist and compares today's short volume ratio with its 20-day average, plus the highest ratios market-wide.
---

# Short volume

## What it pulls

FINRA Reg SHO daily short sale volume files, one per trading day: `https://cdn.finra.org/equity/regsho/daily/CNMSshvolYYYYMMDD.txt` (see [FINRA short sale volume data](https://www.finra.org/finra-data/browse-catalog/short-sale-volume-data/daily-short-sale-volume-files)). Free, no key.

## Run

```bash
pip install -r bots/requirements.txt
python bots/short-volume/bot.py
python bots/short-volume/bot.py --tickers "GME,AMC,NVDA,SPY" --window 20
```

Writes `bots/out/short-volume_<date>.csv`.

## Read the report

- **ratio_today**: short volume divided by total volume for the latest day. **avg_ratio** is the same over the days before (volume weighted per day, then averaged).
- **diff_pts** and **zscore**: today minus the average, and how many standard deviations that is against the prior daily ratios.
- **vol_vs_avg**: today's total volume against the average daily volume.
- This is shares sold short that day, it is not short interest. Market makers sell short to fill buy orders, so ratios of 40 to 55 percent are normal. Read the change, not the level.
- The market-wide table is only names with at least 2M shares traded, ETFs often top it.

## Schedule

Daily, 23:30 UTC.

## How the desk uses it

`jane-street-gate` and `head-of-desk` look at a jump in the ratio next to the price move before they size a position.
