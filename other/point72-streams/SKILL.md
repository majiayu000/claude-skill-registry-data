---
name: point72-streams
description: A live cross-exchange order book stream on csp, the streaming engine Point72's High Frequency Algo team built (Point72/csp), fed by ccxt from 5 exchanges, with alerts only when a gap survives fees on both sides. Use when the user asks for live prices across exchanges, arbitrage gaps, spreads between venues, or when head-of-desk needs the streams desk.
---

# Point72 streams

**Runs on:** [Point72/csp](https://github.com/Point72/csp) (Apache-2.0) + [ccxt/ccxt](https://github.com/ccxt/ccxt) (MIT).

> "csp was developed at Point72 by the High Frequency Algo team"
> Point72, README of Point72/csp

## Setup

```bash
pip install csp ccxt
```

If csp has no wheel for the user's system, set it up in WSL or Docker and say which.

## Run

1. Stream the top of the [BTC/USDT] order book from [binance, coinbase, kraken, okx, bybit] with ccxt's websocket methods. Print one line per exchange first: bid, ask, time.
2. Wire them into a csp graph: best bid and ask per exchange, the best bid and ask across all of them, and the gap between exchanges in basis points.
3. Add each exchange's taker fee. Raise an alert only when the gap is still above [5] bps after fees on both sides.
4. Record every tick and every alert to parquet in `desk/streams/`, one file a day.
5. After [24] hours show how many alerts fired, how long each lasted and the biggest gap. Hand the summary to `head-of-desk` and the recording to `market-maker`.

## Rules

Alerts only. This desk never sends an order and needs no keys.
