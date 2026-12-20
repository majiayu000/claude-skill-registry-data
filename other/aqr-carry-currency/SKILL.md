---
name: aqr-carry-currency
description: The currency block of the Carry paper, long high-yielding and short low-yielding currencies against the dollar, rank-weighted, using free FRED interest rates. Use when the user asks for an FX carry trade or a rates-differential signal.
---

# aqr-carry-currency

## Who runs it

AQR Capital Management and academic co-authors. Ralph Koijen, Tobias Moskowitz, Lasse Heje Pedersen and Evert Vrugt.

## In their own words

> "A security's expected return can be decomposed into its "carry" and its expected price appreciation"
> Koijen, Moskowitz, Pedersen, Vrugt, [Carry](https://w4.stern.nyu.edu/facdir/lpederse/papers/Carry.pdf)

## The rules

1. Carry of a currency = its 3-month interest rate minus the US 3-month rate (the interest rate differential).
2. Each month end, weight = z x (rank of carry - (N+1)/2), with z scaling the portfolio to $1 long and $1 short.
3. Rebalance monthly. Return = spot move + interest differential earned.

Only currency carry is run: commodity and bond carry need futures term structure, which free data does not have. The paper version used is marked preliminary.

## Data

yfinance spot rates for nine currencies against USD; FRED 3-month interbank rates (IR3TIB01xxM156N). Some FRED series lag by months; the script prints the last observation per currency and carries it forward.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/aqr-carry-currency/strategy.py
```

## Read the output

Backtest table against an equal-weight long-foreign-currency basket, the last FRED observation date per currency, and today's weight and carry per currency.

## Source

Koijen, Moskowitz, Pedersen, Vrugt, "Carry". https://w4.stern.nyu.edu/facdir/lpederse/papers/Carry.pdf
