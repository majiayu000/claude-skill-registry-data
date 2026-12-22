---
name: backtest-audit
description: >-
  Audits a backtest before anyone believes it: a 12-point checklist (fill timing, look-ahead,
  survivorship, fees and spread, perp funding with its sign, liquidation on the bar's high/low,
  capacity, PnL accounting, metrics, selection, out of sample, data), an independent PnL
  recomputation, the break-even cost per trade and a verdict. Use when someone shares or asks for
  a backtest, a strategy PnL, an equity curve or a Sharpe, or asks whether a trading idea works.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy
metadata:
  use-cases: improve-your-backtest
  aperiodic-datasets: ohlcv funding derivative_price l1_liquidity slippage
  example-prompt: "Audit this backtest before I trust it: fill timing, fees, funding and liquidations."
---

# Backtest audit

Run every strategy result through here before reporting it. The scripts recompute PnL independently
from target positions, reconcile against the backtest's own output bar by bar, and flag which of
twelve checks fail: fill timing (earning the signal bar's return), fees on PnL instead of traded
notional, missing or sign-flipped funding, intrabar liquidations hidden by the close, and
survivorship. Analysis only: nothing here places an order or recommends a trade.

## Data

Provide bars, the **target position decided at the end of each bar** (before any `.shift(1)`), and
ideally the backtest's own per-bar output for reconciliation.

| Input | Columns | Notes |
|---|---|---|
| bars (`--input`) | `time`, `open`, `high`, `low`, `close` | `time` = bar open, UTC (left-labelled; ISO text or epoch s/ms/us/ns); optional `volume_notional` or `volume` (capacity), a spread column in bp (`--spread-col`) |
| targets (`--positions` or a column of `--input`) | `time`, the target (`--pos-col`) | units or contracts (`--sizing units`), or a weight of capital (`fixed-notional`, `compound`) |
| backtest output (`--results`) | `time`, `pnl` | optional `gross`, `fee` (a positive cost), `funding` (signed: + received) |
| settled funding (`--funding`) | `settle_ts`, `rate` | optional `mark`; or `--funding-bars` with running estimates (the last estimate, in the bar that ENDS at the settlement, is close to but not always equal to the settled rate) |
| universe (`--universe`) | `symbol`, `listed`, `delisted` | for survivorship |

Use your own data with `--input bars.parquet --positions targets.csv --results backtest.csv`.
Optionally, try Aperiodic's free no-key BTC-USDT 5m sample (May 2025; this repository is published
by Aperiodic): `python scripts/audit_backtest.py --demo` (uses `ohlcv`, `flow`, `l1_liquidity`,
`funding`, `derivative_price`), or `--source aperiodic --sample btc-5m`. For other symbols,
`aperiodic-data` loads `ohlcv`, `funding`, `derivative_price` (mark price), `l1_liquidity` and
`slippage`.

## Procedure

1. **Get the targets, not the held positions.** In the user's code, take the position series
   computed from bar t's data before it is shifted. If only held positions exist, pass
   `--positions-are held`; the timing check then cannot be done from data and check 2 carries it.
   Get the backtest's per-bar PnL (and fee and funding columns if it has them) for `--results`.
2. **Ask for, or state, the cost and funding assumptions.** Fee per fill in bp (taker unless the
   strategy rests orders), half spread (`--half-spread-bps` or `--spread-col`), slippage, the
   settled funding series for a perp, the capital and the venue's maintenance margin rate.
   If the user gives no fee, label the one you use as an assumption and lead with the break-even
   cost instead, which needs no fee.
3. **Run the audit:**

   ```bash
   python scripts/audit_backtest.py --input bars.parquet --positions targets.csv --pos-col target \
     --interval 5m --sizing fixed-notional --capital 100000 --fee-bps 5 --spread-col spread_bps \
     --funding settled.csv --results backtest.csv --mmr 0.005 --trials 1 --json audit.json
   ```

   Add what you know: `--universe` (survivorship), `--lot`, `--min-notional`, `--oos-start`
   (the out-of-sample date fixed before testing), `--user-sharpe` (the Sharpe the backtest
   reported), `--lookahead-audited` once check 2 is done, `--instrument spot|dated` for non-perps,
   `--inverse --contract-value 100` for coin-margined contracts, `--symbol` when files hold several.
4. **Read every FAIL first.** A FAIL means the number as stated is wrong; the evidence column says
   by how much (check 8 splits the gap into timing, costs and funding). Fix the cause in the
   user's code, or report the recomputed number instead of theirs.
5. **Close the WARNs by hand-off,** not by argument: check 2 with `lookahead-audit` on the signal
   code, check 9 with `performance-metrics` (intervals, drawdowns), check 10 with
   `overfitting-control` (deflated Sharpe from the number of trials), check 12 with
   `market-data-hygiene`, check 7's impact estimate with `execution-tca`. Rerun with the flags
   that record each result.
6. **Read the cost curve.** `cost_sensitivity.py` (also inside the audit report) gives net PnL and
   Sharpe at each all-in cost per side and the break-even:
   c* = (gross PnL + funding) / traded notional, in bp per side; a round trip costs 2 c*.
   Under compound sizing that formula is only a first estimate (sizes shrink as costs eat the
   equity); the script re-runs the ledger and reports the cost at which the compounded return is
   zero. Compare c* with the user's real fee tier plus half spread plus slippage. A negative c*
   means the strategy loses before costs.
7. **Liquidation needs the bar's extremes.** `liquidation_check.py --capital C --mmr m` tests
   each bar's low (longs) or high (shorts) against the liquidation price. Its default mmr of 0
   finds only wipe-outs; pass the venue's rate for the size traded. Venues trigger on the mark
   price, which wicks less than trades: pass the mark's bar high and low with
   `--mark-high-col/--mark-low-col` when you have them; on traded extremes the check is
   conservative and says so.
8. **Writing a backtest from scratch?** Use `recompute_pnl.py` as the engine rather than
   `pos * ret`: it fills at the next bar's open by default (`--same-bar` fills at the signal
   bar's close, only when the user asks for zero latency), charges costs on traded notional and
   books funding at each settlement. Then audit it like any other backtest.

## Gotchas

- **Same-bar execution is the commonest fake edge.** `signal = f(bar t); pnl = signal * ret[t]`
  lets the position earn the move that produced its signal. Demo, "long for a bar after a bar
  with positive taker volume delta", BTC 5m May 2025: gross Sharpe 131.2 same-bar, -2.63 with
  next-bar fills. Check 1 recognises it by matching the backtest's PnL against each timing.
- **Fees go on traded notional at every fill, both directions.** In the demo, 4098 fills at 5 bp
  plus half the quoted spread turn a zero-cost total return of -6.12% (Sharpe -2.72) into
  -87.94% (Sharpe -91.29). Fees computed as a share of PnL are tiny and track |PnL|; check 4
  catches the pattern.
- **Funding: positive rate means longs pay shorts.** Payment = quantity x mark price x rate, at
  each settlement, for the position held in the bar that ENDS at the settlement. On left-labelled
  bars that bar is stamped one interval before the settlement, and a fill at its close happens AT
  the settlement: a position opened there misses it, one closed there collects it. Funding booked
  for a position that was not held through the settlement is money never paid (check 5 fails it);
  the right amount booked on the bar stamped at the settlement is only a bar late (check 5 passes
  it). A short receives when the rate is positive; `-abs(position) * rate` charges it instead
  (check 5 flags this).
  Intervals differ by venue and change over time: use the venue's settled history, not a
  constant. Identity the tests hold to 1e-9 on real data: a constant 1x long on BTC in May 2025
  returned the price return 10.9931% minus funding paid 0.4823% of capital at 92 settlements.
- **The close is not the worst price of the bar.** A 10x long from 100.00 whose bar wicks to 88.00
  and closes at 100.00 is liquidated at 90.46 (mmr 0.005, after a 1 bp entry fee); a close-only
  check never sees it, and every bar after it is fiction. Venues liquidate on the mark price: a
  wick in trades that the mark did not follow liquidates no one.
- **A gross Sharpe on 5m bars means little without the break-even.** The demo's break-even is
  -0.15 bp per side: no fee level makes it pay. Lead with that number.
- **Fixed notional vs compounding.** Fixed notional is right for the cost curve and for reading
  edge per trade; compounding is right for an equity curve. With costs larger than capital,
  fixed notional "loses" more than the account holds; the audit then reports the equity as used
  up instead of continuing.
- **Inverse contracts:** PnL is quantity x contract value x (1/entry - 1/exit) in coin, fees and
  funding in coin too; pass `--inverse`. Linear PnL on an inverse contract is wrong in sign of
  convexity and in currency.
- **Survivorship needs the universe as it was.** Symbols that were listed at the start and
  delisted before the end must be eligible; a backtest over today's listings fails check 3.
- **A Sharpe annualised with 252 on 24/7 bars**, or with 252 x 288 on 5m bars, is caught by
  check 9 when `--user-sharpe` is given (it infers the periods per year the number implies).

## How to report

- The verdict in one line first: "valid as stated", "valid with caveats", or "invalid", and the
  checks that decided it.
- The table of twelve checks with status and evidence (paste the script's table).
- The independent recomputation: gross, fees, spread, slippage, funding and net, the fill
  convention (next bar's open), the sizing, and every cost and funding assumption with its
  source; where an assumption is yours, say so.
- The break-even cost per side and per round trip, next to the user's fee tier.
- What was not checked and which skill will check it. Never call a strategy profitable from gross
  numbers, and never recommend trading it.

## Then

- `lookahead-audit`: the signal and label code (check 2).
- `performance-metrics`: Sharpe intervals, drawdowns, the right periods per year (check 9).
- `overfitting-control`: deflated Sharpe and PBO when more than one configuration was tried (check 10).
- `market-data-hygiene`: gaps, units, bar labels (check 12).
- `signal-evaluation`: whether the signal predicts at all before costs.
- `funding-carry`: settlement intervals and settled vs estimated funding; `execution-tca`: impact.

Check-by-check decision rules: `references/checklist.md` (read it when a status needs explaining).

## Sources

- Arnott, Harvey and Markowitz (2019), A backtesting protocol in the era of machine learning.
  https://doi.org/10.3905/jfds.2019.1.064
- Bailey, Borwein, López de Prado and Zhu (2014), Pseudo-mathematics and financial charlatanism.
  https://doi.org/10.1090/noti1105
- Harvey and Liu (2015), Backtesting. https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2345489
- López de Prado (2018), Advances in Financial Machine Learning, Wiley, chapters 11-12.
- Binance, Introduction to Binance Futures Funding Rates (sign, payment = mark x size x rate).
  https://www.binance.com/en/support/faq/introduction-to-binance-futures-funding-rates-360033525031
