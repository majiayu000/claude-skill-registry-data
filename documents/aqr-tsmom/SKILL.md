---
name: aqr-tsmom
description: AQR's time series momentum on ETF stand-ins for futures, long what rose over 12 months and short what fell, each sized to 40 percent volatility. Use when the user asks for trend following, managed-futures style momentum or vol-targeted signals.
---

# aqr-tsmom

## Who runs it

AQR Capital Management. Tobias Moskowitz, Yao Hua Ooi and Lasse Heje Pedersen.

## In their own words

> "We document significant 'time series momentum' in equity index, currency, commodity, and bond futures for each of the 58 liquid instruments we consider."
> Moskowitz, Ooi, Pedersen, [Time Series Momentum](https://w4.stern.nyu.edu/facdir/lpederse/papers/TimeSeriesMomentum.pdf)

## The rules

1. For each instrument, look at its return over the past 12 months.
2. Positive: go long. Negative: go short.
3. Size each position to 40% annualised volatility: weight = 40% / sigma, where sigma comes from exponentially weighted daily returns with a centre of mass of 60 days (annualised with 261 days).
4. Average over the instruments that exist at that date (each gets 1/S of capital).
5. Rebalance and hold one month.

Substitutions: 16 ETFs stand in for the 58 futures; returns are total returns rather than excess returns; leverage per instrument is capped at 10x (`--max-lev`).

## Data

yfinance adjusted prices of SPY, EFA, EEM, IWM, TLT, IEF, GLD, SLV, USO, UNG, DBA, FXE, FXY, FXB, FXA, FXC. No key needed.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/aqr-tsmom/strategy.py
```

## Read the output

A table (CAGR, volatility, Sharpe, max drawdown, turnover) against an equal-weight long-only basket, then today's weight per ETF. Negative weight means short. `strategies/out/aqr-tsmom_positions.csv` holds the same list.

## Source

Moskowitz, Ooi, Pedersen, "Time Series Momentum", Journal of Financial Economics 104 (2012) 228-250. https://www.aqr.com/library/journal-articles/time-series-momentum
