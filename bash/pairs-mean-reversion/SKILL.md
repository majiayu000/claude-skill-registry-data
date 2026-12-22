---
name: pairs-mean-reversion
description: >-
  Tests pairs and baskets for cointegration with the right critical values (Engle-Granger both
  ways with MacKinnon p-values, Johansen for baskets), estimates hedge ratios without look-ahead,
  corrects the small-sample bias in OU/AR(1) half-lives, controls for screening many pairs, and
  backtests the spread with next-bar fills and costs on both legs. Use when asked whether series are
  cointegrated, for a hedge ratio, a spread half-life, pair screening, or a pairs or stat-arb backtest.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy, statsmodels and arch; the aperiodic package only for the free sample
metadata:
  use-cases: find-new-alpha
  aperiodic-datasets: ohlcv derivative_price
  example-prompt: "Are these two perps cointegrated, and what is the spread's half-life?"
---

# Pairs and mean reversion

Tests pairs and baskets for cointegration with MacKinnon finite-sample critical values and
Phillips-Ouliaris Pz, estimates trailing hedge ratios without look-ahead, applies Kendall's
small-sample bias correction to OU/AR(1) half-lives, and backtests spreads with next-bar fills and
two-leg costs.

## Data

Prices of two or more instruments on common bars: `time` (or `--time-col`) and one price column per
instrument. Align on common bars with an inner join; never forward-fill missing prices into a
cointegration test.

Use your own data with `--input file.parquet` (or `.csv`) and `--a`/`--b` or `--cols`. Optionally,
try Aperiodic's free no-key BTC-USDT 5m sample (May 2025; this repository is published by
Aperiodic): `--source aperiodic --sample btc-5m --dataset derivative_price --a last_price --b
index_price` (positive control: perp last vs index must cointegrate). For multi-symbol `ohlcv` or
`derivative_price` series, use `aperiodic-data`.

## Procedure

1. **Split the sample.** Pick a formation window (estimation) and a later trading window before
   looking at results. Every estimate below uses the formation window only (`--formation-end`).
2. **Test on log prices, both directions, MacKinnon critical values.**
   ```bash
   python3 scripts/coint_test.py --input prices.parquet --a ETH --b BTC --formation-end 2026-09-01
   ```
   It runs statsmodels `coint` (Engle-Granger) as A on B and B on A and decides on MacKinnon's
   (2010) finite-sample critical values; the p-value `coint` returns is MacKinnon's (1994)
   asymptotic one. The pair is cointegrated when both directions reject, or when one does and the
   Phillips-Ouliaris Pz test, which gives the same answer either way round, rejects too; one
   direction alone is "fragile". Its naive ADF line is there to show the wrong answer, not to use.
   Under 100 bars it warns that the test rejects too often. Three to twelve series: `--cols A B C`
   runs Johansen (trace test) and Pz; the basket is cointegrated only if both reject.
3. **Screening many candidates is multiple testing.** Test them all at once and report N:
   ```bash
   python3 scripts/coint_test.py --input universe.parquet --screen
   ```
   Each pair's p_pair follows the single-pair rule (both directions, or one direction and Pz), and
   Benjamini-Hochberg runs across pairs. A 30-asset screen on a year of hourly bars runs in seconds:
   the script computes statsmodels' `coint` from one QR per test, with the same numbers.
   For a pair found elsewhere, pass `--n-tested N`: the verdict is then Bonferroni-adjusted.
   Hand the selection to `overfitting-control` before any backtest of "the best pair".
4. **Half-life with the bias corrected, in time units, with an interval.**
   ```bash
   python3 scripts/half_life.py --input prices.parquet --a ETH --b BTC --beta 0.82 \
     --bar-interval 1h --formation-end 2026-09-01
   ```
   It fits the AR(1) (the exactly discretized OU), applies Kendall's (1954) correction
   phi_c = phi + (1 + 3 phi) / n, and gives a 90% parametric-bootstrap interval. Report the
   corrected value in bars and in minutes, hours or days. Skip it for a pair that failed step 2.
5. **Backtest with a trailing hedge ratio and next-bar fills.**
   ```bash
   python3 scripts/spread_backtest.py --input prices.parquet --a ETH --b BTC --window 500 \
     --entry 2 --exit 0.5 --fee-bps 5 --oos-start 2026-09-01
   ```
   Hedge ratio and z-score come from the trailing window ending at each bar; a decision at a bar's
   close fills at the next bar's close; fees hit both legs. For perps add each leg's settled funding
   (`--fund-a`, `--fund-b`; build them with `funding-carry`). Sharpe is annualised on 365 days;
   pass `--calendar equity` for session-traded legs. `--hedge full-sample` exists only to show how
   much look-ahead flatters the result.
6. **Watch for a break.** Re-run step 2 on rolling windows of the trading period; a spread whose
   EG p-value rises or whose variance jumps has stopped being a pair.

## Gotchas

- **ADF critical values on Engle-Granger residuals.** On 1,000 pairs of independent random walks
  (n = 500) the ADF 5% value (-2.87) called 15.6% of them cointegrated; MacKinnon's (-3.35, what
  `coint` uses) 4.5%. `adfuller(resid)` p-values are wrong for residuals because the hedge ratio
  was fitted to make them look stationary.
- **Argument order.** `coint(y, x)` regresses y on x. On a noisy cointegrated pair it gave
  p = 0.000 one way and 0.34 the other; Pz, the same both ways, gave 0.000. Run both directions and
  report both. Requiring both to reject throws real pairs away: on cointegrated pairs with one noisy
  leg (500 bars, one lag) both directions rejected in 34.3% of cases, the rule with Pz in 100%. On
  independent walks the rule rejected 3.4% at 5% (both directions 1.4%, either one 7.4%).
- **The p-value `coint` returns is asymptotic.** In short samples it rejects too often: at 50 bars,
  with AIC choosing the lags, 9.7% of independent random-walk pairs had p < 0.05; the finite-sample
  critical value, 7.8%. The script decides on the critical value.
- **Johansen with statsmodels' constant assumes drifting prices.** `det_order=0` is an unrestricted
  constant, whose critical values assume a trend in the prices. On driftless random walks it called
  10.6% of independent pairs cointegrated at 5% at n = 500 and 11.0% at n = 5,000, so more data does
  not fix it; with a drift of 0.05 sd a bar, 5.0%. Use EG for pairs; for a basket require Pz too
  and confirm out of sample.
- **Full-sample hedge ratio, traded in sample.** On 40 pairs of independent random walks with no
  edge and no costs, fitting the hedge ratio and z-score on all bars produced a mean annual Sharpe
  of 3.2 (positive in 97.5% of pairs); the trailing version gave -0.25.
- **Half-life from OLS at face value.** With phi 0.95 (true half-life 13.5 bars) and 250 bars, the
  median OLS half-life was 10.6 bars; Kendall's correction gave 14.0.
- **The best of many pairs.** Among 30 independent random walks (435 pairs), 19 pairs had
  p_pair < 0.05 (8 with EG p < 0.05 in both directions); after Benjamini-Hochberg, 0. Always
  report N.
- **Correlation is not cointegration.** Two random walks can show a correlation of levels above
  0.8 and fail EG. Never cite correlation as evidence.
- **Prices instead of log prices**, and a half-life in bars reported as days. Say the unit.
- **Same-bar fills.** A z-score computed from a bar's close cannot be traded at that close.
- **Perp legs pay funding**, each on its own schedule; a pair of perps can earn the spread and
  lose it to funding.

## How to report

- For each test: the direction, t-statistic, the 5% critical value and the asymptotic p-value;
  both directions and the Pz p-value; the sample (bars, dates, formation window); log or levels;
  and the verdict at 5%.
- For a screen: N pairs tested, raw and Benjamini-Hochberg-adjusted counts, and the adjusted
  p-value of any pair kept.
- The hedge ratio and the window it came from. Say "descriptive only" for a full-sample one.
- Half-life: OLS and corrected, in bars and in time, with the interval; or say there is none
  because the pair is not cointegrated.
- A backtest: in-sample and out-of-sample separately, entries, fees and funding paid, fill delay,
  and that thresholds chosen on this data are a selection. Not a forecast, not a recommendation.
- On the positive control (BTC perp last vs index, May 2025): EG t = -9.8, hedge ratio 1.0007,
  half-life 3.2 minutes (under one 5m bar, so a check of the pipeline, not a measurement). If your
  pipeline does not reproduce these, fix the pipeline first.

## Then

- `overfitting-control` for the screen (N pairs, deflated Sharpe of the chosen pair).
- `backtest-audit` for the backtest; `lookahead-audit` if the hedge or z-score code is your own.
- `funding-carry` for each perp leg's settled funding.
- `performance-metrics` to annualise the spread's returns on a 24/7 calendar.

## Sources

- Engle and Granger (1987), Co-integration and error correction: https://doi.org/10.2307/1913236
- MacKinnon (1994), Approximate asymptotic distribution functions for unit-root and cointegration
  tests (the p-values): https://doi.org/10.1080/07350015.1994.10510005
- MacKinnon (2010), Critical values for cointegration tests, QED WP 1227:
  https://www.econ.queensu.ca/sites/econ.queensu.ca/files/wpaper/qed_wp_1227.pdf
- Phillips and Ouliaris (1990), Asymptotic properties of residual based tests for cointegration
  (the Pz test): https://doi.org/10.2307/2938339
- Johansen (1991), Estimation and hypothesis testing of cointegration vectors:
  https://doi.org/10.2307/2938278
- Kendall (1954), Note on bias in the estimation of autocorrelation:
  https://doi.org/10.1093/biomet/41.3-4.403
- Tang and Chen (2009), Parameter estimation and bias correction for diffusion processes:
  https://doi.org/10.1016/j.jeconom.2008.11.001
- Gatev, Goetzmann and Rouwenhorst (2006), Pairs trading: https://doi.org/10.1093/rfs/hhj020
- Benjamini and Hochberg (1995), Controlling the false discovery rate:
  https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
