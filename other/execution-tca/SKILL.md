---
name: execution-tca
description: >-
  Measures what an execution cost: implementation shortfall per parent order with one sign
  convention for buys and sells, split into delay, execution (spread plus drift), opportunity cost
  and fees, against an arrival mid taken by as-of join, aggregated by notional, with VWAP and TWAP
  caveats and a square-root-law pre-trade estimate. Use when someone shares fills or asks about
  slippage, TCA, execution cost, arrival price, VWAP performance or market impact.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy
metadata:
  use-cases: execute-smarter
  aperiodic-datasets: l1_price vtwap slippage l1_liquidity impact
  example-prompt: "What did these fills cost against the arrival price, in basis points?"
---

# Execution TCA

For answering "what did this execution cost?" in a way that survives a desk review. The answer is
a notional-weighted implementation shortfall in bps, with its parts, computed by
`scripts/tca.py`. Do not hand-roll it: the signs, the as-of joins and the weighting are where
the errors live.

## Data

- **fills**: `ts_fill`, `order_id`, `qty`, `price`, `fee` (quote currency; positive paid, negative
  rebate), optional `side`.
- **parent_orders**: `order_id`, `side` (buy/sell), `target_qty`, `decision_ts`, `arrival_ts`,
  optional `end_ts` (default: the last fill; give it for any partly filled order, or the unfilled
  part is marked at the last fill and its opportunity cost understated).
- **market data** for mids: event-level L1 quotes (`ts`, `bid_px`, `ask_px`), or left-labelled
  bars (`time`, `mid` or `close`, optional `vwap` and `volume`) with `--interval`; optional market
  trades (`ts`, `price`, `size`) for an exact interval VWAP and participation.

Use your own data with `--fills fills.csv --orders orders.csv` and `--quotes quotes.parquet` (or
`--input bars.parquet --interval 1m`). Optionally, try Aperiodic's free no-key BTC-USDT 5m sample
(May 2025; this repository is published by Aperiodic): `python3 scripts/tca.py analyse --demo
--source aperiodic --sample btc-5m` (uses `l1_price`, `vwap` and `ohlcv`). For other perps,
`aperiodic-data` loads `l1_price`, `vtwap`, `slippage`, `l1_liquidity` and `impact`.

## Procedure

1. **Fix the sign once.** s = +1 buy, -1 sell; every cost is s x (paid - benchmark), so positive
   is a cost for both sides. Fees positive when paid. Convert fees charged in another coin (BNB,
   OKB) to the quote currency first.
2. **Take benchmark prices as mids by backward as-of join**: decision mid at `decision_ts`, arrival
   mid at `arrival_ts`, end mid at `end_ts`, and at each fill the prevailing mid strictly before
   it (a quote stamped with the fill's own time may already show the fill). With bars, a bar's
   value is known at its close (`time + interval`), so the arrival mid is the last bar that
   closed at or before arrival. Never the arrival bar's own close, the first fill, or the last trade print.
   A bar mid a whole bar or more older than the time it prices means the bar in between is
   missing; the script names those benchmarks as stale, and orders that end after the last quote.
3. **Run it:**
   ```bash
   python3 scripts/tca.py analyse --fills fills.csv --orders orders.csv --quotes quotes.parquet \
     --trades market_trades.parquet --json tca.json --per-order-out per_order.csv
   ```
   It stops on fills before arrival or after `end_ts`, fills on the wrong side, a decision after
   arrival and unsorted quotes. Fix the data rather than the check.
4. **Read the decomposition** (Perold 1988, with the delay term of Wagner and Glass 2001 that
   Kissell uses), in bps of target x decision mid, which sums exactly to the total:
   delay = s X (P_a - P_d); execution = s sum x_i (p_i - P_a), itself at-fill (spread and
   immediate impact against the mid at each fill) plus drift; opportunity = s (X - Q)(P_end - P_a)
   on the unfilled part; fees. Wagner and Glass, and Kissell after them, charge delay on the filled
   quantity only, s Q (P_a - P_d), and mark the unfilled part from the decision mid,
   s (X - Q)(P_end - P_d); here delay is on the whole target, so opportunity runs from arrival.
   The total is the same. The JSON carries their split too (`delay_on_filled`,
   `opportunity_from_decision`): quote it when the desk's TCA vendor uses it.
5. **Aggregate by notional**: sum of costs over sum of decision notional. Report buys and sells
   separately as well, and the per-order median and p90.
6. **Benchmarks other than arrival** are context: interval VWAP over the order's own window
   (never the whole day), TWAP of the mid, and the end mid. Above 10% of window volume the order's
   own prints are the VWAP; the script flags it.
7. **Pre-trade estimate** before an order, or to compare with what happened:
   ```bash
   python3 scripts/tca.py pretrade --qty 50 --adv 200000 --daily-vol 0.03 --spread-bps 0.2
   ```
   cost = half spread + Y x sigma_daily x (Q/ADV)^0.5 (Tóth et al. 2011). Y defaults to 1 and is a
   placeholder: fit it on your own orders with `tca.fit_impact` before trusting the number, and
   say it is uncalibrated until then. Almgren et al. (2005) is not a square-root law: on US
   equities they fit temporary impact as a 3/5 power of the trading rate (shares per unit time
   over daily volume), plus a separate permanent term linear in size; do not quote it for
   `--delta 0.5`.

## Gotchas

- **Sells signed like buys.** (price - arrival) / arrival on a sell that sold below arrival reads
  as a gain: on the mirror test the unsigned figure is -65.26 bps where the signed cost is +65.26.
  A buy and its mirrored sell must cost the same (they do, exactly).
- **Mean of bps instead of notional weighting.** Planted pair, a 100-unit order at 2 bps and a
  1-unit order at 50 bps: the desk paid 2.475 bps; the simple mean says 26.0.
- **Last trade or first fill as arrival.** The last print sits on the bid or the ask; the first
  fill already contains your impact. Use the mid prevailing at `arrival_ts`.
- **A bar labelled at arrival used for arrival.** Its close comes after the order started:
  look-ahead that hides the cost of the first minutes.
- **Unfilled quantity dropped.** An order that gave up while the price ran away looks cheap
  unless the unfilled part is marked to the end mid as opportunity cost.
- **VWAP at high participation.** An order that was 75% of window volume scores 0.00 bps against
  VWAP and 20.00 against arrival. VWAP rewards trading with the crowd, not trading cheaply.
- **Impact coefficients copied from equity studies.** The square-root shape is well documented
  for large metaorders (Tóth et al. 2011; Bouchaud et al. 2018); the coefficient is venue- and
  asset-specific. On simulated orders `fit_impact` recovers an exponent of 0.502 (true 0.5); fit
  your own before quoting a pre-trade number to anyone.

## How to report

- The headline: notional-weighted IS in bps and in currency, with the sign convention stated.
- Its parts (delay, execution split into at-fill and drift, opportunity, fees), which sum to it.
- Buys and sells separately, per-order median and p90, fill rate.
- Which mids were used (quotes or bars, and the bar size), and that the decision price is the mid
  at `decision_ts` (or that no decision time existed, so delay is zero by construction).
- Benchmarks other than arrival with their caveats (participation for VWAP).
- A pre-trade figure only with "uncalibrated" or with the fit it came from. No advice on how to
  trade.

## Then

- `market-data-hygiene`: clocks, duplicate fills, fee currencies and contract units before TCA.
- `performance-metrics` and `backtest-audit`: when realised costs feed a backtest's cost model.

## Sources

- Perold (1988), The implementation shortfall: paper versus reality. https://doi.org/10.3905/jpm.1988.409150
- Wagner and Glass (2001), What every plan sponsor needs to know about transaction costs. Trading
  2001(1). The expanded formula with delay on the filled quantity is written out as eq. 10 of
  Cesari, Marzo and Zagaglia (2012), Effective trade execution, https://arxiv.org/abs/1206.5324
- Kissell (2013), The Science of Algorithmic Trading and Portfolio Management. Academic Press.
- Almgren, Thum, Hauptmann and Li (2005), Direct estimation of equity market impact. Risk 18(7).
- Tóth et al. (2011), Anomalous price impact and the critical nature of liquidity. https://doi.org/10.1103/PhysRevX.1.021006
- Bouchaud, Bonart, Donier and Gould (2018), Trades, Quotes and Prices. https://doi.org/10.1017/9781316659335
- Frazzini, Israel and Moskowitz (2018), Trading costs. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3229719
