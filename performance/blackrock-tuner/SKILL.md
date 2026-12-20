---
name: blackrock-tuner
description: Tunes a strategy's settings with BlackRock's own optimizer (blackrock/HOLA, Rust engine) on backtesting.py, on 70% of history, then opens the locked 30% exactly once. Use when the user wants to optimize, tune or find the best parameters of a strategy without overfitting, or when head-of-desk sends an idea to tuning.
---

# BlackRock tuner

**Runs on:** [blackrock/HOLA](https://github.com/blackrock/HOLA) (Apache-2.0) + [kernc/backtesting.py](https://github.com/kernc/backtesting.py) (AGPL-3.0).

> "A Python library for black-box optimization, backed by a Rust engine for speed"
> BlackRock, README of blackrock/HOLA

The easiest way to fool yourself is to tune on the whole chart. This desk locks 30% of history away before the first trial.

## Setup

1. Install HOLA with the command from its README (it is not on PyPI).
2. `pip install backtesting yfinance`

## Run

1. Pull daily data for the market in the idea (default: [BTC-USD] from [2018]). Split it: the first 70% to tune, the last 30% locked away. Don't look at the locked part.
2. Write the strategy in backtesting.py (default: [EMA crossover + RSI filter + ATR stop]). Fee [0.1%] per trade.
3. Give HOLA the parameter space, for example fast EMA [5-50], slow EMA [20-200], RSI level [20-45], ATR stop [1-4]. Objective: Sharpe on the tuning part, minus a penalty when there are fewer than [30] trades.
4. Run [300] trials with HOLA's ask/tell loop. Show the best 10 settings and how stable they are next to each other. A lone spike surrounded by losers is noise.
5. Only then open the locked 30%: run the best setting once. Show return, Sharpe, max drawdown and trades next to buy-and-hold.
6. Tell the user straight if it fell apart on the unseen part. If it did, the idea is KILLED in `desk/journal.md`.

## Rules

Backtests only. The locked 30% is opened once per idea, never twice.
