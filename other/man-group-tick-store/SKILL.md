---
name: man-group-tick-store
description: Stores market data the way Man Group does, in ArcticDB (man-group/ArcticDB), keeping every version, and opens it in D-Tale (man-group/dtale), the data explorer built at Man Group's quant arm Man Numeric. Use when the user asks to download, store, update or explore price history, wants "the data as it was yesterday", or when head-of-desk needs the data desk.
---

# Man Group tick store

**Runs on:** [man-group/ArcticDB](https://github.com/man-group/ArcticDB) + [man-group/dtale](https://github.com/man-group/dtale) (LGPL-2.1).

> "D-Tale has been under active development at Man Numeric since 2019"
> Man Group, README of man-group/dtale

Every other desk reads its prices from here. One library, every version kept, so a backtest can always be rerun on the exact data it saw.

## Setup

```bash
pip install arcticdb dtale ccxt pandas
```

ArcticDB's license (BSL 1.1) covers local research like this; its README says production use needs a license from ArcticDB Limited.

## Run

1. Create a local library: `Arctic("lmdb://./desk/data")`, library [crypto_1m].
2. Pull 1-minute candles for the top [20] coins on [Binance] with ccxt for the last [90] days. Write one symbol per coin and show the row count per symbol.
3. Add an update job that appends only the new candles every [hour]. ArcticDB keeps every version: show the user how to read the data as it was yesterday.
4. Build one table from it: 1-hour returns, 24-hour volatility, correlation to BTC and a volume z-score for every coin.
5. Open that table in D-Tale in the browser. Show how to sort, filter and chart it, and which coins look unusual today.
6. Tell `head-of-desk` what was added and anything missing. A missing price kills an idea downstream.

## Rules

Data only. No orders, no keys.
