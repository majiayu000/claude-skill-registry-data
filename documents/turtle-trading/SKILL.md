---
name: turtle-trading
description: The original Turtle trading rules, System 1 and System 2 breakouts with N-based sizing, pyramiding and 2N stops, run on ETF stand-ins. Use when the user asks for the Turtle system, Donchian breakouts or ATR-based position sizing.
---

# turtle-trading

## Who runs it

Richard Dennis and William Eckhardt trained the Turtles. The rules are published by one of the original Turtles on the Trading Blox site.

## In their own words

The source PDF is a scan with no text layer, so no exact quote is given. In short, it defines N as the 20-day exponentially smoothed true range and sizes every position from it.
> [Original Turtle Trading Rules](https://www.tradingblox.com/originalturtles/originalturtlerules.pdf)

## The rules

1. True range = max(H - L, H - previous close, previous close - L). N = (19 x previous N + TR) / 20, seeded with the 20-day simple average of TR.
2. Unit = 1% of the account / (N x dollars per point), truncated to whole shares here.
3. System 1 entry: price passes the prior 20-day high (long) or low (short). Skip it if the previous System 1 breakout would have been a winner (a losing breakout is one that moved 2N against the position before the 10-day exit); a skipped signal is still taken at the 55-day breakout.
4. System 2 entry: the 55-day breakout, always taken.
5. Add one unit every 1/2 N after the previous fill, up to 4 units per market.
6. Stop: 2N from the entry of the latest unit.
7. Exit: System 1 on the 10-day opposite extreme, System 2 on the 20-day opposite extreme.
8. Limits: 4 units per market, 6 per closely correlated group, 12 in one direction. (The loosely correlated limit of 10 is not used.)
9. Cut the notional account by 20% for each 10% loss. Our reading: the loss is measured from the equity at the start of each calendar year.
10. ETF substitutions: 15 ETFs for futures, dollars per point = 1 per share, total gross exposure capped at 2x equity (`--max-gross`), no financing or interest.

## Data

yfinance adjusted open, high, low and close for SPY, QQQ, IWM, EFA, EEM, TLT, IEF, GLD, SLV, USO, UNG, DBA, UUP, FXE, FXY.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/turtle-trading/strategy.py
```

## Read the output

A table for System 1, System 2 and a half-and-half blend, then each open unit group with direction, average entry, stop, N, and the breakout levels for tomorrow.

## Source

"Original Turtle Trading Rules", hosted by Trading Blox. https://www.tradingblox.com/originalturtles/originalturtlerules.pdf
