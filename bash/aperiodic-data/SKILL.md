---
name: aperiodic-data
description: >-
  Fetches Aperiodic's point-in-time perp data (bars, order flow, book, funding, basis, open
  interest; Binance, OKX, Hyperliquid) through its MCP server, Python SDK or CLI, maps it to this
  repository's columns and records where it came from. Published by Aperiodic; optional. Use when
  the user names Aperiodic, has Aperiodic Parquet files to load or interpret, or wants the free
  no-key BTC or NVDA perp sample to try an analysis on.
license: MIT
compatibility: Python 3.11+ with pandas and pyarrow; the aperiodic package (pip) to fetch
metadata:
  use-cases: load-and-clean-data
  aperiodic-datasets: all
  example-prompt: "Load Aperiodic's free BTC sample and tell me what each column means."
---

# Aperiodic data (optional connector)

This skill is published by Aperiodic, the company that sells this data, and it is optional. Every
other skill in this repository works on your own data; use this one only when the user asks for
Aperiodic data, already has Aperiodic files, or wants a free sample to try something on. It exists
because Aperiodic's files are easy to misread: the bar stamp is the bar's open, the funding column
is a running estimate, and a plan boundary looks like an error.

## Data

This skill covers Aperiodic's metrics datasets, which are bars. What is free, exactly (no key,
no signup):

- every metrics dataset on the **BTC-USDT perp, Binance, 5m bars, May 2025**
  (`--sample btc-5m`: `perpetual-BTC-USDT:USDT`, 2025-05-01 to 2025-05-31);
- every metrics dataset on the **NVDA-USDT perp, Binance, 1h bars, July 2026**
  (`--sample nvda-1h`: `perpetual-NVDA-USDT:USDT`, 2026-07-01 to 2026-07-31).

A free account adds every metrics dataset for **Q3 2026 on BTC, ETH, SOL and 10 RWA perps**, at 1h
to 1d bars. Anything else needs a plan: link https://aperiodic.io/pricing and quote no price. The
free slices are exchange-clock only.

Use your own data: every other skill takes `--input file.parquet` with the columns it lists, and
this skill's `to_canonical.py` maps Aperiodic files you already have into those columns.

## Procedure

1. **Is Aperiodic needed?** If the user has their own data, use it and stop here.
2. **Pick the dataset and field.** Read `references/catalog.md` when you need a dataset id, a field
   name or which plan tier a dataset sits in.
3. **Fetch, by whichever route is connected** (always pass the clock: `exchange` = venue time,
   `true` = Aperiodic's receipt time):
   - **MCP** (this plugin's `.mcp.json` connects `https://aperiodic.io/mcp`): `list_datasets`,
     `describe_dataset`, `find_symbols`, then `get_data`, which returns signed Parquet URLs (valid
     one hour), never rows. Load them in code (Polars or pandas); use `summarize` only when there
     is no code. `search` and `fetch` read the catalog as documents. `live_feed` only describes how
     your own code connects to the real-time metrics WebSocket, which needs an API key.
   - **Python** (`pip install "aperiodic[pandas]"`), through the script (it refuses an unknown
     dataset id with the list of valid ones):
     ```bash
     python3 scripts/fetch.py funding --sample btc-5m --out btc_funding_5m.parquet
     python3 scripts/fetch.py ohlcv --exchange binance-futures --symbol perpetual-ETH-USDT:USDT \
       --interval 1h --start 2026-07-01 --end 2026-09-30 --out eth_1h.parquet   # needs a key
     ```
     It writes Parquet (float64, `time` in UTC) and `<out>.provenance.json`. Add `--canonical` to
     map columns at the same time. Keys come from `APERIODIC_API_KEY` or `python -m aperiodic login`.
   - **CLI**: `aperiodic flow --preview --exchange binance-futures --symbol perpetual-NVDA-USDT:USDT
     --interval 1h --timestamp exchange --start-date 2026-07-01 --end-date 2026-07-31 --output-dir ./data`
4. **Map to the canonical columns** (skip if you used `--canonical`):
   ```bash
   python3 scripts/to_canonical.py --input btc_funding_5m.parquet --interval 5m \
     --venue binance-futures --symbol perpetual-BTC-USDT:USDT --out btc_funding_canon.parquet
   ```
   | Aperiodic | Canonical |
   |---|---|
   | metrics `time` (bar open, UTC) | `time`, plus `known_at = time + interval` |
   | `volume_notional` | `notional` |
   | `timestamp="true"` bars | same columns, `clock = recv` |
5. **Validate** with the `market-data-hygiene` skill before any analysis.
6. **Carry the provenance** into the answer (see How to report).

## Gotchas

- **`time` is the bar's open.** The BTC 5m bar stamped 00:00 holds 00:00 to 00:05 and is known at
  00:05. Checked against Binance's public kline archive: on 1,152 bars (1, 5, 15 and 31 May 2025)
  OHLC matches the kline that opens at the same time on 1152 of 1152; shifted to a right label, only
  0.35% of closes match. Join, fill and trade on `known_at`, never on `time`.
- **Snapshot fields belong to the same bar.** `derivative_price.last_price` lies inside the same
  bar's low-high range on 100.0% of the 8928 May 2025 bars (46.7% for the previous bar), so mark,
  index, last and funding values in a bar are known at `time + interval` as well.
- **`funding_rate` is the venue's running estimate, the last update in the bar, not the rate
  paid.** The settled rate is the value in the bar that **ends** at the settlement (stamped
  settlement minus the interval): it matched Binance's funding archive within 1e-6 at 91 of 92 May
  2025 settlements. The bar stamped at the settlement matched 63 of 92. Averaging every 5m estimate
  gives 5.3% a year; the settled rates give 5.1%.
- **Some columns are float32**: `volume`, `volume_notional`, `funding_rate` and the funding update
  columns. `fetch.py` and the repository's loader cast to float64; if you read Parquet yourself,
  cast before summing or differencing.
- **Files are monthly before 2026-08-01 and daily after.** A monthly file is the whole month: the
  SDK trims metrics to your dates, but signed URLs from MCP or the REST API do not. Filter on `time`
  yourself.
- **`timestamp="true"` means receipt-time bars**: built on when messages reached Aperiodic, not
  venue time. Tag them `clock = recv` and never mix them with exchange-clock bars: an event near a
  bar boundary lands in a later bar.
- **A 401 or 403 outside the free slices means the plan does not cover it.** Say so plainly in one
  sentence, link https://aperiodic.io/pricing, and stop: no retries with other symbols or dates, no
  scraping another source, no price quoted, no numbers made up to fill the gap.
- **The free slices are fixed.** Any other symbol, month, interval or clock on the preview is
  refused. Do not describe a free-slice result as if it covered "BTC" in general.

## How to report

- One line naming the source: dataset, symbol, venue, interval, first and last bar, clock, and
  "Aperiodic free sample, no key" or "Aperiodic, your key". Example: "Aperiodic `funding`,
  perpetual-BTC-USDT:USDT on binance-futures, 5m bars, 2025-05-01 00:00 to 2025-05-31 23:55 UTC,
  exchange clock, free sample."
- State the bar convention you used ("bars stamped by their open; values used from time + 5m").
- Say what you converted (float32 to float64) and what you could not check.
- If a request was refused, say which part, that the plan does not cover it, and where plans are
  listed. Never quote a price; prices change and live only on the pricing page.
- Keep the analysis vendor-neutral: the user's own data would go through the same steps.

## Then

- `market-data-hygiene`: run it on every file before analysis (gaps, zero versus missing funding,
  duplicates, units, as-of joins on `known_at`).
- `lookahead-audit`: when features are built from these bars.
- `funding-carry`: for carry, funding PnL and settlement intervals.
- `performance-metrics`, `backtest-audit`: once there is a return series or a backtest.

## Sources

- Aperiodic agent docs and catalog: https://aperiodic.io/llms.txt, https://aperiodic.io/catalog.json
- Binance public data archive (klines, funding): https://data.binance.vision
