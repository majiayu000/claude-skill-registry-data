---
name: aqr-momentum-rank
description: The momentum leg of AQR's Value and Momentum Everywhere on 65 large US stocks, rank-weighted long-short on the 2-12 month return. Use when the user asks for cross-sectional momentum or a ranked momentum portfolio.
---

# aqr-momentum-rank

## Who runs it

AQR Capital Management. Cliff Asness, Tobias Moskowitz and Lasse Heje Pedersen.

## In their own words

> "We find consistent value and momentum return premia across eight diverse markets and asset classes, and a strong common factor structure among their returns."
> Asness, Moskowitz, Pedersen, [Value and Momentum Everywhere](https://w4.stern.nyu.edu/facdir/lpederse/papers/ValMomEverywhere.pdf)

## The rules

1. Signal: past 12-month return skipping the most recent month (MOM 2-12).
2. Each month weight = c x (rank of the signal - mean rank), with c set so the long side is $1 and the short side is $1.
3. Rebalance monthly.

Not run here: the value leg (book-to-market needs book equity, which free data only has for about four years) and the 50/50 value + momentum combo.

## Data

yfinance adjusted prices; Ken French F-F_Momentum_Factor for a correlation check.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/aqr-momentum-rank/strategy.py
```

## Read the output

Backtest table, a line with the correlation to the Ken French UMD factor, then the top and bottom eight names today.

## Source

Asness, Moskowitz, Pedersen, "Value and Momentum Everywhere", Journal of Finance 68(3), 2013. https://www.aqr.com/Insights/Research/Journal-Article/Value-and-Momentum-Everywhere
