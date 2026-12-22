---
name: signal-evaluation
description: >-
  Tests whether a signal or feature predicts returns, and over what horizon: IC and rank IC from
  the moment the signal is known, overlap-robust (HAC) t-stats, decay and half-life, quantile
  spreads, turnover and break-even cost, kept apart from the same-bar correlation that only
  explains. Use when someone asks if a feature, factor, imbalance or indicator predicts returns,
  how strong a signal is, or which horizon it works at.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy (statsmodels for the cross-check tests)
metadata:
  use-cases: find-new-alpha
  aperiodic-datasets: flow l1_imbalance l2_imbalance flow_indices positioning ohlcv
  example-prompt: "Does this order-flow signal predict returns, and for how many bars?"
---

# Signal evaluation

Tests whether a signal predicts returns, how strongly, and over what horizon before building a
strategy on it. `ic_decay.py` separates contemporaneous same-bar correlation from forward predictive
IC and uses overlap-robust (HAC) standard errors across multi-bar horizons.

## Data

A bar series with a signal measured over each bar and a price (or the return over each bar).

Use your own data: pass `--input file.parquet` with columns `time` (bar open, UTC,
left-labelled; `--time-col` for another name), `close` (`--price-col`), and one or more signal
columns (`--signal name`, repeatable). If you have returns instead of prices, `--ret-col ret`
must hold the return OVER each bar (close of the previous bar to the close of this one). For a
panel, add `--asset-col asset`: the IC is cross-sectional per date (rank and Pearson), averaged over
dates with a HAC t-stat. `--ret-col` wins over a `close` column in the same file. On the default
24/7 calendar, missing bars are filled with NaN rows (the script says how many) so that "h bars
ahead" is always h bars of time; a missing (asset, date) row in a panel is a NaN too.
`--calendar equity` (chosen automatically when a file of two weeks or more has no weekend bar)
counts the file's own dates instead, so a Friday-to-Monday return is one bar. Or try it on Aperiodic's free
sample (no key, no signup; this repository is published by Aperiodic):
`--source aperiodic --sample btc-5m --dataset flow --signal volume_delta` (BTC-USDT perp,
Binance, 5m, May 2025; the close is fetched from `ohlcv`).

**With Aperiodic data (optional).** Candidate signals are in `flow` (taker volume delta and imbalance), `l1_imbalance`, `l2_imbalance`, `flow_indices` and `positioning`; forward returns from `ohlcv`. Aperiodic stamps every bar at its open: the row stamped T was measured over T to T + interval, so a return that starts at T from your own prices or snapshots (stamped when taken) is the same bar, not the next one. Start forward returns at T + interval. The `aperiodic-data` skill loads them (Python client, CLI or the MCP server) and says what each column means.

## Procedure

1. **Pin down when the signal is known.** A feature computed from bar t's trades, book or close
   is known at the END of bar t (time + interval). Forward returns must start there: from the
   close of bar t, plus `--latency` bars if the signal arrives late or the trade needs time. If
   the user's file has a `ret` or `fwd_ret` column, find out which bar it covers before using it:
   a return over bar t paired with a feature over bar t is contemporaneous.
2. **Fix the horizons before looking** and run every one of them:

   ```bash
   python scripts/ic_decay.py --input bars.parquet --signal ofi --interval 5m \
     --horizons 1,3,6,12,24,48 --json ic.json
   ```

3. **Read the contemporaneous line first.** A high same-bar IC with a forward IC near zero means
   the feature describes the bar it was measured over; it does not forecast the next one. Say
   this plainly, with both numbers.
4. **Quote the predictive IC with its HAC t-stat**, never the naive one. The default kernel is
   Hansen-Hodrick (uniform weights, h-1 lags), which holds its size on overlapping returns;
   `--kernel bartlett` gives Newey-West. The table prints the naive OLS t beside it so the
   inflation is visible, and a non-overlapping subsample (every h-th bar) as a cross-check. When
   the HAC and non-overlapping t disagree, report both: there are only n/h independent windows.
5. **Read the decay curve and half-life.** It is the IC against the one-bar return k bars ahead;
   the fitted half-life says how many bars the information lasts. If the half-life is shorter
   than the latency you can achieve, the signal is not tradable however good its IC.
6. **Check monotonicity and cost.** Quantile buckets use edges from a trailing window only. The
   turnover line gives the break-even cost per side of trading sign(signal) one bar at a time;
   compare it with real fees and spread, then hand any strategy to `backtest-audit`.
7. **Check stability.** The IC in each half of the sample should agree in sign; split by regime
   too if the user names one (weekends, high volatility, before and after a venue change).
8. **Count what was tried.** Every horizon, signal, lag and transformation tested is a trial. If
   the reported one was chosen after looking, hand the count to `overfitting-control`.

## Gotchas

- **Same-bar correlation sold as prediction.** BTC perp, 5m, May 2025: taker volume delta has a
  same-bar IC of 0.694 with the bar's return, and a forward IC of -0.0399 with the next bar's
  (HAC t -2.18). The first number is mechanical: buying pressure in a bar moves that bar's price.
  Order-flow imbalance (Cont, Kukanov and Stoikov 2014) is a contemporaneous price-impact
  relation; a predictive claim needs the forward table.
- **Overlapping horizons inflate naive t-stats by about sqrt(h).** Under the null, h = 12, with a
  persistent signal, naive OLS t-tests reject 57.3% of the time at the 5% level; the naive t is
  3.35 times the HAC t (sqrt(12) = 3.46). With an i.i.d. signal the ratio is 0.99: the inflation
  comes from persistence, which most real signals have.
- **Newey-West at h-1 lags is not enough for a persistent signal.** In the same simulation the
  Bartlett kernel with h-1 lags rejects 12.8%, the uniform (Hansen-Hodrick) kernel 6.2%. That is
  why the script defaults to uniform.
- **Heavy tails inflate even h = 1.** On the BTC sample the naive t at one bar is -3.77, the
  heteroskedasticity-robust t -2.18.
- **A closed market is not a gap.** On business-day bars a 24/7 grid drops every Friday-to-Monday
  return (99 of 499 one-day returns on 500 business days) and makes "5 bars" five calendar days.
  The script reads a file with no weekend bar as `--calendar equity`; say which calendar was used.
- **A panel row that is missing stretches a per-asset shift.** Shifting each asset's own rows by
  h makes a 1-day return span 2 days wherever a date is missing. The script lays the panel out as
  dates x assets first; with 30% of rows missing a planted rank IC stays at 0.667 (0.682 complete).
- **Few independent windows at long horizons.** At h = 48 the BTC sample's HAC t is -2.69 but the
  non-overlapping t is -1.04 on 185 windows. Report both and do not lean on the long horizon.
- **Full-sample normalisation leaks.** Z-scores, quantile edges or ranks computed over the whole
  sample use the future; buckets here come from a trailing window. Check the feature code itself
  with `lookahead-audit`.
- **Pearson IC is moved by a few large bars in crypto.** Report the rank IC beside it.
- **A negative break-even means the signal does not pay before costs** (BTC sample, sign of volume
  delta held one bar: -0.277 bp per side).
- **The best horizon picked after looking** is a selection; its t-stat is biased upward. The report
  prints the Bonferroni bar for the horizons tried: |t| > 2.64 for 6 at 5%. The BTC sample's best,
  h = 48 at -2.69, barely clears it, and its non-overlapping t is -1.04.

## How to report

- The contemporaneous IC and the predictive IC table, labelled as such, never merged.
- For each horizon: IC with its 95% interval, rank IC, HAC t (say which kernel and lags), and the
  non-overlapping t where it differs; the naive t only to show the inflation.
- The decay half-life in bars and in minutes or hours, the latency assumed, and turnover with the
  break-even cost per side.
- The sample (instrument, venue, dates, bar size) and the number of horizons and signals tried.
  An IC is a description of this sample, not a promise; no trade recommendation.

## Then

- `lookahead-audit`: the feature's own code (full-sample scalers, centred windows, `shift(-k)`).
- `overfitting-control`: when several signals, horizons or parameters were tried.
- `backtest-audit`: once a rule is built on the signal, with fees, spread and funding.
- `performance-metrics`: for the strategy's returns, annualised for 24/7 markets.

## Sources

- Hansen and Hodrick (1980), Forward exchange rates as optimal predictors of future spot rates.
  https://doi.org/10.1086/260910
- Newey and West (1987), A simple, positive semi-definite, heteroskedasticity and autocorrelation
  consistent covariance matrix. https://doi.org/10.2307/1913610
- Grinold (1989), The fundamental law of active management. https://doi.org/10.3905/jpm.1989.409211
- Cont, Kukanov and Stoikov (2014), The price impact of order book events.
  https://doi.org/10.1093/jjfinec/nbt003
