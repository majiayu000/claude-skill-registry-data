---
name: google-forecast
description: Forecasts the next 30 days of any chart with TimesFM, the forecasting model Google Research built (google-research/timesfm), and grades it against a naive forecast before anyone trusts it. Use when the user asks for a forecast, price bands, "where is this going", volatility ahead, or when head-of-desk needs the forecast desk.
---

# Google forecast

**Runs on:** [google-research/timesfm](https://github.com/google-research/timesfm) (Apache-2.0) + [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) (Apache-2.0).

> "a pretrained time-series foundation model developed by Google Research for time-series forecasting"
> Google Research, README of google-research/timesfm

## Setup

In a Python venv install timesfm as its README says, plus `yfinance`. Tell the user first if their machine needs a different Python or torch.

## Run

1. Pull [2] years of daily closes for the watchlist (default: [BTC-USD SPY NVDA GLD]).
2. Ask TimesFM for the next [30] days of each: the median and the 10% and 90% bands. Chart them on top of the last 6 months in `desk/forecast/<date>/`.
3. Grade it honestly: rolling 30-day forecasts over the last [12] months against a naive last-price forecast. Show the error of both and how often the real price stayed inside the bands.
4. Keep only the tickers where TimesFM beat naive. For those, one line a day: the direction of the median and how far it is from today in %.
5. Hand the band width to `goldman-risk-report` and `head-of-desk`: when tomorrow's forecast volatility lands in the top 20% of the year, the size is cut in half.

## Rules

Signals only. This desk never places a trade. A forecast that loses to naive is never used.
