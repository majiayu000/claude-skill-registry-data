---
name: aqr-betting-against-beta
description: AQR's betting against beta on a list of 65 large US stocks, long low-beta and short high-beta with each side scaled to beta 1. Use when the user asks for a low-beta anomaly, BAB factor or beta-neutral long-short ranking.
---

# aqr-betting-against-beta

## Who runs it

AQR Capital Management. Andrea Frazzini and Lasse Heje Pedersen.

## In their own words

> "A betting-against-beta (BAB) factor, which is long leveraged low-beta assets and short high-beta assets"
> Frazzini, Pedersen, [Betting Against Beta](https://w4.stern.nyu.edu/facdir/lpederse/papers/BettingAgainstBeta.pdf)

## The rules

1. Volatility: one-year rolling standard deviation of daily log returns (at least 120 days). Correlation with the market: five years of overlapping 3-day log returns (at least 750 days).
2. Beta = correlation x stock volatility / market volatility.
3. Shrink: beta = 0.6 x beta + 0.4 x 1.
4. At each month end rank stocks by beta. With z = rank and zbar = mean rank, the high-beta weights are k(z - zbar)+ and the low-beta weights k(z - zbar)-, k making each side sum to 1.
5. Scale each side to beta 1: BAB = (1/beta_L)(r_L - rf) - (1/beta_H)(r_H - rf).
6. Rebalance every month.

Substitutions: 65 large caps (today's survivors) instead of all CRSP stocks, SPY as the market.

## Data

yfinance adjusted prices for the stocks and SPY; Ken French daily RF as the risk-free rate.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/aqr-betting-against-beta/strategy.py
```

## Read the output

Table of the long-short factor against SPY excess return, the average beta of each leg, then today's heaviest longs (low beta) and shorts (high beta).

## Source

Frazzini, Pedersen, "Betting Against Beta", Journal of Financial Economics 2014. https://www.aqr.com/Insights/Research/Journal-Article/Betting-Against-Beta
