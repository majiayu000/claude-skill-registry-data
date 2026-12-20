---
name: market-maker
description: Quotes like a market maker on hftbacktest's GLFT model (nkaz001/hftbacktest) and widens the spread with the volatility features of the model that placed 7th in Optiver's $100K Realized Volatility Prediction contest (michaelpoluektov/orvp). Replays every quote tick by tick with queue position, latency and fees. Use when the user asks for market making, quoting a bid and an ask, spread capture, inventory risk, or when head-of-desk needs the market making desk.
---

# Market maker

**Runs on:** [nkaz001/hftbacktest](https://github.com/nkaz001/hftbacktest) (MIT) + [michaelpoluektov/orvp](https://github.com/michaelpoluektov/orvp).

> "7th place submission for Optiver Realized Volatility Prediction competition on Kaggle"
> README of michaelpoluektov/orvp

Market making is the core business of firms like Optiver and Jane Street: one bid, one ask, and the spread in between, as long as the inventory doesn't kill you first. This desk only quotes what a tick-by-tick replay can defend.

## Setup

```bash
pip install hftbacktest
```

Follow its docs to get [BTCUSDT] futures order book data for [3] days, or use the recording from `point72-streams`.

## Run

1. Read the orvp repo and explain in plain words how it predicts the next 10 minutes of volatility from the order book: the weighted mid price, realized volatility and the features it uses.
2. Build the same kind of features on the order book data and fit a small model that predicts the next [10] minutes of realized volatility.
3. Start from hftbacktest's GLFT market making model: one bid and one ask around fair value, skewed by inventory. Then lean both quotes on order book imbalance, as in its Market Making with Alpha example.
4. Write two versions: (a) a fixed spread of [2] ticks, (b) a spread that widens with the predicted volatility. Same size, same max position [0.05 BTC], real queue position, latency and fees.
5. Replay both tick by tick. Show P&L after fees, fills, inventory and the worst drawdown next to each other, and one line on which survived the volatile hours better and why.
6. Pass the survivor to `citadel-fastfill` for the execution check, then to `head-of-desk`. It quotes on paper only what the replay defended.

## Rules

Backtests and paper quotes only. Stop quoting before scheduled big news, and widen when the spread jumps.
