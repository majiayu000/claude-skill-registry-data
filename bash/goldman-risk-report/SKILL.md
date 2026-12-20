---
name: goldman-risk-report
description: A daily risk report built on Goldman Sachs' own quant toolkit (goldmansachs/gs-quant), which Goldman says its quants created and maintain, run on free market data with no Goldman login. Use when the user asks for risk, volatility, drawdown, correlation, RSI or Bollinger flags on their tickers, or when head-of-desk needs the risk check before paper.
---

# Goldman risk report

**Runs on:** [goldmansachs/gs-quant](https://github.com/goldmansachs/gs-quant) (Apache-2.0) + [ranaroussi/yfinance](https://github.com/ranaroussi/yfinance) (Apache-2.0).

> "It is created and maintained by quantitative developers (quants) at Goldman Sachs"
> Goldman Sachs, README of goldmansachs/gs-quant

## Setup

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install gs-quant yfinance plotly
```

No `GsSession` and no Goldman login: use only the `gs_quant.timeseries` functions that take a pandas Series.

## Run

1. Pull [2] years of daily closes with yfinance for the user's watchlist (default: [SPY QQQ NVDA TSLA BTC-USD]). Print the last close of each.
2. For each ticker compute with `gs_quant.timeseries`: returns, volatility over [22] days, max drawdown, correlation and beta to SPY over [60] days, z-scores, RSI, Bollinger bands, MACD.
3. Build one HTML page in `desk/risk/<date>/`: a card per ticker with price and Bollinger bands, RSI, 22-day volatility and drawdown, plus a correlation table.
4. Flag every ticker where volatility is more than [2] z-scores above its own year, RSI is over [70] or under [30], or the correlation to SPY flipped sign this month. One line per flag, in plain words.
5. Hand the flags to `head-of-desk`. A flagged ticker gets half size or no new position, the stricter one if the user's limits say so.

## Rules

Signals only. This desk never places a trade.
