---
name: factor-monitor
description: Shows 1-month, 3-month, year-to-date and 1-year returns of the Fama-French factors, momentum, and AQR's Quality Minus Junk and Betting Against Beta from public data libraries.
---

# Factor monitor

## What it pulls

- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html): daily Fama-French 5 factors (2x3) and the daily momentum factor.
- [AQR data sets](https://www.aqr.com/Insights/Datasets): Quality Minus Junk and Betting Against Beta, USA column, daily (`.xlsx`, about 30 MB each, no login).

Free, no key.

## Run

```bash
pip install -r bots/requirements.txt
python bots/factor-monitor/bot.py
python bots/factor-monitor/bot.py --no-aqr
```

Writes `bots/out/factor-monitor_<date>.csv`.

## Read the report

- **ret_1m, ret_3m, ret_ytd, ret_1y**: compounded daily factor returns in percent, measured back from each factor's own `last_date`.
- **vol_1y**: annualised volatility of the daily factor return over the last year.
- Factors are long-short portfolios, not tradable funds. The libraries are updated with a lag, so `last_date` can be weeks old and differs between sources.

## Schedule

Weekly, Monday 12:00 UTC.

## How the desk uses it

`microsoft-alpha-factory` checks a new signal against these factors to see whether it is just momentum or value in disguise.
