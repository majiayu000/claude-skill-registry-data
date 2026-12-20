---
name: aqr-century-trend
description: AQR's blend of 1-, 3- and 12-month trend signals scaled to 10 percent portfolio volatility, on ETF stand-ins. Use when the user asks for a multi-speed trend following portfolio or a volatility-targeted trend book.
---

# aqr-century-trend

## Who runs it

AQR Capital Management. Brian Hurst, Yao Hua Ooi and Lasse Heje Pedersen.

## In their own words

> "we construct an equal-weighted combination of 1-month, 3-month, and 12-month time-series momentum strategies for the 67 markets"
> Hurst, Ooi, Pedersen, [A Century of Evidence on Trend-Following Investing](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)

## The rules

1. At each month end, take the sign of the past excess return over 1, 3 and 12 months. Long if positive, short if negative, always in a position.
2. Size every position to the same volatility (weight = sign / volatility), one strategy per look-back.
3. Average the three strategies with equal weight.
4. Scale the combined portfolio to a 10% annualised ex-ante volatility, using three years of daily returns for the covariance.
5. Rebalance monthly.

Substitutions: 16 ETFs stand in for the 67 markets, signs use total returns, only instruments with three full years of history are held, the scale factor is capped at 6x (`--max-lev`).

## Data

yfinance adjusted prices of the same 16 ETFs as aqr-tsmom.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/aqr-century-trend/strategy.py
```

## Read the output

Backtest table, then today's weights with the three signs per ETF. Where the 1, 3 and 12 month signs disagree the position is small.

## Source

Hurst, Ooi, Pedersen, "A Century of Evidence on Trend-Following Investing", Journal of Portfolio Management, Fall 2017. https://www.aqr.com/Insights/Research/Journal-Article/A-Century-of-Evidence-on-Trend-Following-Investing
