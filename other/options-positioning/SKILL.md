---
name: options-positioning
description: Reads SPY and QQQ option chains from Yahoo Finance and reports put/call open interest and volume ratios, the strikes with the most open interest and an approximate 25-delta skew.
---

# Options positioning

## What it pulls

Option chains for SPY and QQQ from Yahoo Finance through [yfinance](https://github.com/ranaroussi/yfinance) (`https://finance.yahoo.com/quote/SPY/options`). Free, no key, delayed data. Scans the nearest expiries plus the ones closest to 30 and 45 days.

## Run

```bash
pip install -r bots/requirements.txt
python bots/options-positioning/bot.py
python bots/options-positioning/bot.py --tickers "SPY,QQQ,IWM" --max-days 60
```

Writes `bots/out/options-positioning_<date>.csv`.

## Read the report

- **pc_oi / pc_vol**: put open interest (or volume) divided by call. Above 1.00 means more puts than calls. **pc_oi_nearest** is the same for the nearest expiry only.
- **Skew**: on the expiry closest to 30 days, the bot gets each contract's Black-Scholes delta from its quoted implied volatility (zero rates and dividends), picks the put nearest -0.25 delta and the call nearest +0.25, and prints put IV minus call IV in volatility points. Positive means downside puts cost more.
- **Top strikes**: the strikes within 15 percent of spot with the most combined open interest across the scanned expiries.
- Open interest is updated once per day, volume is the day so far.

## Schedule

Daily, 22:00 UTC, Monday to Friday.

## How the desk uses it

`market-maker` and `head-of-desk` read the big open-interest strikes as levels where hedging flow can pin or accelerate price.
