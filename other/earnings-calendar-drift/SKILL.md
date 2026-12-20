---
name: earnings-calendar-drift
description: Lists upcoming earnings dates for a watchlist with EPS estimates, the direction of the last surprise and the stock's drift after the last report, using yfinance.
---

# Earnings calendar and drift

## What it pulls

Earnings dates, EPS estimates, reported EPS and surprise percent from Yahoo Finance through [yfinance](https://github.com/ranaroussi/yfinance), plus daily prices for the drift. Free, no key.

## Run

```bash
pip install -r bots/requirements.txt
python bots/earnings-calendar-drift/bot.py
python bots/earnings-calendar-drift/bot.py --tickers "NVDA,AAPL,JPM"
```

Writes `bots/out/earnings-calendar-drift_<date>.csv`.

## Read the report

- **next_date / days_to / eps_est**: the next report, days away, and the consensus EPS estimate.
- **last_surprise_pct / surprise_dir**: reported EPS against the estimate for the last report, BEAT, MISS or INLINE. **beats_last4**: beats among the last four.
- **drift_1d_pct / drift_5d_pct**: close 1 and 5 trading days after the last report against the last close before the market could react (after-close reports use that day's close, pre-market reports use the day before). A dash means not enough days yet.
- Sorted by days to the next report. The last line lists names reporting within 7 days.

## Schedule

Weekly, Sunday 18:00 UTC.

## How the desk uses it

`head-of-desk` keeps new positions small or flat in names that report within the week.
