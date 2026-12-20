---
name: citadel-fastfill
description: FastFill and SmartProvide, the two algorithmic strategies of Citadel Securities that the SEC described in its $22.6M order (Release 33-10280), rebuilt rule by rule from the SEC's text and run on live BTC/USD order books from Coinbase, Kraken, Bitstamp and Gemini. Use when the user asks about stale quotes, latency gaps, internalization, "where the slow price lags", or wants the execution check before a quote goes to paper.
---

# Citadel FastFill

**Runs on:** [Carm1ne6/citadel-fastfill](https://github.com/Carm1ne6/citadel-fastfill) (MIT).

> **The SEC, Release 33-10280 (January 13, 2017):** Citadel Execution Services used "algorithmic strategies" to handle marketable orders (paras 8-9). One of them, FastFill, executed about 2.7 million retail orders at the public SIP price while the direct feeds it read already showed a better one (paras 10-11, 28-30).

Two views of the same market: the fast direct feeds and the slow public quote. Whoever reads both sees the price move first. This desk measures how often that gap opens on today's market, and whether our own paper quotes would have been filled at a stale price.

## Setup

```bash
git clone https://github.com/Carm1ne6/citadel-fastfill && cd citadel-fastfill
pip install -e .
```

Read its `CLAUDE.md` first: every rule in the code points to the SEC paragraph it comes from, and every assumption is marked OURS.

## Run

1. `citadel-fastfill live`: every FastFill and SmartProvide trigger on BTC/USD as it happens, after a 60 s warm-up.
2. `citadel-fastfill record --minutes [20] --out desk/citadel/<date>`: save the order books from 4 exchanges.
3. `citadel-fastfill replay --data desk/citadel/<date>`: the report, next to the SEC's numbers.
4. `citadel-fastfill sensitivity`: the full grid of public-quote delay (0.5 to 1,000 ms), round lot and feeds.
5. For `head-of-desk`, one line per market: how often the slow quote was stale, the median gap in basis points, and how many of our paper quotes sat at a stale price.

## Rules

- Public market data only. No keys, no orders.
- Call it what it is: a rebuild from the SEC's own text. The code of these algorithms was never published.
