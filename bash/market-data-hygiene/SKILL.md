---
name: market-data-hygiene
description: >-
  Validates market data before analysis and makes it point-in-time: schema, UTC timestamps, sort
  order and duplicates, gaps versus zeros, bar labels and resampling, as-of joins on when values
  were known, contract units, float32, exchange versus receipt time. Use when loading, cleaning,
  resampling or joining bars, trades, quotes or funding from any source, before research on a new
  dataset, or when joining tables of different frequencies.
license: MIT
compatibility: Python 3.11+ with numpy and pandas
metadata:
  use-cases: load-and-clean-data
  aperiodic-datasets: ohlcv funding
  example-prompt: "Check this Parquet file before I use it: gaps, duplicates, units and timestamps."
---

# Market data hygiene

Validates raw market data before analysis and enforces point-in-time resampling and joins: catches
right-labelled bars read as opens, coarser bars joined early, contract-vs-base unit mismatches, and
missing funding prints treated as zero. Flags issues with counts and examples rather than silently
patching them.

## Data

Inputs, in the canonical schema (extra columns are kept):

| Kind | Columns |
|---|---|
| bars | `time` (bar OPEN, UTC), `open`, `high`, `low`, `close`, `volume`; optional `notional` |
| funding | `time` or `ts_event`, `funding_rate`; optional an update count per bar |
| trades | `ts_event`, `trade_id`, `price`, `size` (base units), `side` (taker: buy, sell, unknown); optional `ts_recv` |
| quotes | `ts_event`, `bid_px`, `bid_sz`, `ask_px`, `ask_sz`; optional `ts_recv` |

Use your own data with `--input file.parquet` (or `.csv`, `--time-col` for another time column).
Optionally, try Aperiodic's free no-key samples (this repository is published by Aperiodic):
`--source aperiodic --sample btc-5m --dataset ohlcv` or `--sample nvda-1h --dataset funding`.
Aperiodic conventions: left-labelled bars, float32 volume/funding, and
`funding_rate_update_frequency = 0` when unchanged; `aperiodic-data` loads them.

## Procedure

1. **Check the file** before anything else:
   ```bash
   python3 scripts/check_data.py --input bars.parquet --kind bars --interval 5m --json qa.json
   python3 scripts/check_data.py --input trades.parquet --kind trades --venue okx-perps
   ```
   Exit code 1 means a FAIL row: fix it first. Decide each WARN and write the decision down.
2. **Pin down what each timestamp means.** Bars: is `time` the open (left label) or the close?
   Check one bar against the venue (`--reference ref.csv` with the venue's `time` = open and
   `close`). Events: is it the venue's time (`ts_event`) or your receipt time (`ts_recv`)?
3. **Types**: timestamps tz-aware UTC; floats float64 (cast float32 before any sum or difference).
4. **Duplicates**: bars by `time` (decide which copy is right); trades by `trade_id`, never by
   timestamp.
5. **Gaps versus zeros**: a missing bar stays missing (NaN), never forward-filled volume. A
   snapshot (funding, mark) with no update in its bar repeats its last value: unchanged, not
   missing. Only the venue's settled history tells a real zero from a capture gap. Report coverage.
6. **Units**: sizes in base units (OKX: contracts x contract value); notional in quote currency;
   watch 1000x names (`1000PEPE`) and inverse contracts.
7. **Resample** only with the bar rules (López de Prado 2018, ch. 2), and keep left labels:
   ```bash
   python3 scripts/resample_bars.py --input bars_5m.parquet --from 5m --to 1h --out bars_1h.parquet
   ```
   Snapshot columns (mark, index, funding, open interest) need `--last col`; unknown columns are
   refused until you say how to aggregate them. Incomplete buckets (a NaN placeholder row counts as
   missing) are dropped and counted; `--to 1mo` is calendar months. Off-grid or duplicated source
   times are refused.
8. **Join point-in-time**: every table is joined on when its values were known, backward only:
   ```bash
   python3 scripts/asof_join.py --left bars_5m.parquet --left-interval 5m \
     --right funding_1h.parquet --right-interval 1h --latency 0s --out bars_funding.parquet
   ```
   Bars are known at `time + interval`; event tables at `ts_recv` if present, else `ts_event`. A
   table whose clock is `time` needs its `--*-interval` (or `--*-time time` if it is an event time). Set
   `--latency` to your real delay between seeing a value and acting on it; `--tolerance` drops
   stale matches. In code: `from asof_join import asof_join, known_at`. A value in force at an
   instant T (a funding settlement, a fill) is the bar that ENDS at T, stamped T - interval. A
   monthly bar (`1mo`) is known at the first instant of the next month, not a fixed step later.
9. **Re-run `check_data.py` on the output** and keep both reports with the result.

## Gotchas

- **Joining a coarser bar table on its `time` leaks the future.** The 1h bar stamped 01:00 holds
  01:00 to 02:00 and is known at 02:00, yet `merge_asof(bars_5m, funding_1h, on="time")` attaches it
  to the 5m bar stamped 01:30. The point-in-time value there is the 1e-05 of the 00:00 hour, not the
  2e-05 of the 01:00 hour; on a synthetic day the naive join differs on 264 of 288 bars. Join
  `known_at` to `known_at` (step 8).
- **`merge_asof(direction="nearest")` or `"forward"` reads the future.** Only `"backward"`, and
  only on known-at times.
- **pandas `resample("W")` and `("ME")` label on the right.** On hourly data from Thursday 1 May
  2025, the first weekly bucket is stamped Sun 2025-05-04 00:00 yet holds 96 hours, all of Sunday
  included; `"ME"` stamps 2025-05-31. Read as left labels, they are a day to a month early. Intraday
  rules (`"5min"`, `"1h"`, `"1D"`) default to left, which is right for left-labelled bars only.
- **A source stamped at the close** (some vendors, many CSV exports) must be shifted:
  `time = time - interval` before any join, or every join leaks one bar.
- **No update is not missing.** Aperiodic's `funding_rate_update_frequency` = 0 means the estimate
  did not change in that bar; the bar repeats the last value. On the free NVDA-USDT perp slice
  (1h, July 2026) `funding_rate == 0` in 75% of 744 hours and 66% had no update, and Binance's
  archive paid exactly 0 at every settlement whose last hour had no update (60 of 60): those
  zeros are real, and dropping them as missing overstates the carry. `check_data.py` counts them
  under `zero_vs_missing`: decide them with the venue's history, never by dropping or zero-filling
  silently.
- **Numbers in a time column.** `pd.to_datetime` reads every number as nanoseconds, so Binance's
  millisecond times land in January 1970, and 20250501 is a date, not an epoch. The scripts read
  the unit from the magnitude and refuse a column that mixes units (Binance spot archives switched
  from ms to us on 2025-01-01), holds 0 placeholders, or numbers too small to be times.
- **Never dedupe trades on timestamp.** Distinct trades share a timestamp all the time; dedupe on
  `trade_id`.
- **`side = "unknown"` is not noise to drop.** Keep those trades in volume, leave them out of
  buy/sell imbalance, and say how many there were.
- **OKX sizes are contracts** (BTC-USDT-SWAP 0.01 BTC each). Summed as BTC they overstate volume 100x.
- **Forward-fill hides gaps.** Never forward-fill volume or counts; forward-fill a price only across
  a gap you have reported, never across a delisting.
- **Two clocks.** Receipt time minus exchange time is your latency; negative values are clock skew.
  Sort and join on the clock the question needs: a backtest decides on receipt time.
- **float32 loses precision** on long sums and small differences (notional, funding). Cast to
  float64 first.
- **The bar rules are checkable.** Aperiodic's BTC 5m bars resampled with these rules equal
  Binance's own 1h klines on 24 of 24 hours of 1 May 2025 (OHLC exact).

## How to report

- The check table (pass, warn, fail with counts), the source and the time range.
- Each decision taken on a WARN, in one line: what, how many rows, why.
- The conventions used: bar label, clock, latency, how each table was joined (`known_at`).
- Coverage after cleaning (share of bars present, share of funding hours with an update), and
  what was left missing rather than filled.
- Caveats: anything that could not be checked (no reference bar, one clock only, unknown venue).

## Then

- `lookahead-audit`: once features are built on the cleaned data.
- `aperiodic-data`: what Aperiodic's columns mean, if the data came from there.
- `funding-carry`, `signal-evaluation`, `backtest-audit`: the analysis itself.

## Sources

- López de Prado (2018), *Advances in Financial Machine Learning*, ch. 2 (bars). Wiley,
  ISBN 978-1-119-48208-6
- pandas `resample` and `merge_asof` defaults: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.resample.html,
  https://pandas.pydata.org/docs/reference/api/pandas.merge_asof.html
- Binance public data archive: https://data.binance.vision; OKX instruments:
  https://www.okx.com/api/v5/public/instruments?instType=SWAP
