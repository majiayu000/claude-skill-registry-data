---
name: portfolio-allocation
description: >-
  Sizes and allocates without look-ahead: volatility targeting from past-only estimates with a
  leverage cap, inverse volatility, equal risk contribution, and hierarchical risk parity with the
  variant named (library defaults are not the published algorithm), Ledoit-Wolf shrinkage, 365-day
  annualisation for 24/7 assets, and rebalancing costs. Use when asked for HRP, risk parity, ERC,
  vol targeting, position sizing, leverage to a volatility target, or portfolio weights.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy, scikit-learn; skfolio optional
metadata:
  use-cases: size-and-allocate
  aperiodic-datasets: ohlcv
  example-prompt: "Size these three strategies to a 15% volatility target, without look-ahead."
---

# Portfolio allocation

For turning a returns panel into weights, and a single return stream into a volatility-targeted
position, in a way a reviewer can reproduce. Two scripts: `scripts/allocate.py` (inverse vol,
inverse variance, ERC, HRP) and `scripts/vol_target.py`. Do not use PyPortfolioOpt: its HRP breaks on current
scipy (it reads a private scipy attribute that was removed).

## Data

- **returns panel**: wide (`time` plus one column of simple returns per asset) or long (`time`,
  `asset`, `ret`); `--prices` if the columns are prices. Rows must share timestamps: correlations
  from misaligned closes are wrong.
- **one return stream** for vol targeting: bars with `time` and `close`, or a `ret` column.

Use your own data with `--input returns.parquet` (`--time-col` if named differently). Optionally,
try vol targeting on Aperiodic's free no-key samples (this repository is published by Aperiodic):
`python3 scripts/vol_target.py --source aperiodic --sample btc-5m --target 0.20` (Binance BTC-USDT
5m, May 2025, `ohlcv`) or `--sample nvda-1h` (NVDA-USDT 1h, July 2026). Multi-asset allocation
reads your own panel (or multiple `ohlcv` series loaded via `aperiodic-data`).

## Procedure

1. **Annualise on the asset's calendar.** 24/7 assets: 365 days (`qsio.periods_per_year`, 105,120
   five-minute bars a year). Use `--calendar equity` only for session-traded assets. Mixing a
   session asset with 24/7 ones: align on common timestamps (the script drops other rows and says
   how many) or on the perp's 24/7 prices, and state which.
2. **Estimate from the past only.** Volatility for bar t uses returns up to t-1; covariance for a
   rebalance at t uses the `--lookback` bars before t. One-shot weights on the whole sample are
   in-sample: fine for a description, not for a backtest.
3. **Volatility targeting:**
   ```bash
   python3 scripts/vol_target.py --input bars.parquet --interval 1h --target 0.20 \
     --halflife 7d --max-leverage 2 --band 0.1 --cost-bps 5 --json vt.json
   ```
   w_t = min(target / sqrt(periods a year) / sigma_{t-1}, cap). The default estimator is an
   EWMA; when the user names another, use theirs, still ending at t-1 (a 30-bar rolling standard
   deviation: `--window 30`). `--interval` must match the bar spacing (the script checks). Check
   the realised vol against the target, the share of bars at the cap, the cost drag, and the
   worst bar at the cap against the liquidation distance of a perp at that leverage.
4. **Allocation weights**, with the HRP variant named:
   ```bash
   python3 scripts/allocate.py --input returns.parquet --interval 1h --compare-skfolio
   python3 scripts/allocate.py --input returns.parquet --interval 1h --lookback 720 \
     --rebalance 24 --cost-bps 5 --methods ivol,erc,hrp      # walk-forward, costs on turnover
   ```
   HRP defaults to `ldp2016`, the paper as published (read `references/hrp-variants.md` before
   reporting HRP or comparing with a library). `--hrp-variant direct` is what most libraries
   compute.
5. **Covariance.** Sample by default (it is what the HRP paper uses). With few rows per asset use
   `--cov ledoit-wolf` and report the shrinkage intensity the script prints. A rolling sample
   covariance needs at least twice as many bars as assets; ERC stops with a message when the
   covariance is singular (an asset that is a hedged mix of others), instead of returning noise.
6. **Costs.** Turnover times `--cost-bps`, where turnover includes trading the exposure back to
   target after the price moved it; a rebalance band (`vol_target.py --band`) leaves the exposure
   to drift inside it and trades less for a slightly looser fit to the target.
7. **Hand the return series on.** Sharpe, drawdowns and their uncertainty come from
   `performance-metrics`; choosing between methods on one path is a selection problem for
   `overfitting-control`.

## Gotchas

- **"HRP" from a library is not the paper's HRP.** López de Prado (2016) clusters on the
  Euclidean distance between columns of the correlation-distance matrix (his d-tilde; the paper's
  code passes the square matrix to `linkage`). `allocate.py` reproduces the paper's Exhibit 7 to
  0.0041 pp and its condition number 150.9324. On that same example skfolio's default HRP is up to
  7.45 pp away per asset, and skfolio with single linkage, Pearson distance, variance and
  `optimal_ordering=False` is 7.83 pp away: it equals the `direct` variant (clustering on d) to
  3e-17. Give skfolio the d-tilde distance and it matches the paper to 3e-17.
- **Unnamed variants.** On a 10-asset factor example, skfolio's default and the `direct` variant
  differ by up to 10.40 pp per asset, and `direct` and the paper by up to 11.77 pp. Always state
  linkage, distance (d or d-tilde), leaf ordering and risk measure.
- **Same-bar volatility.** Including bar t's return in its own weight scales crash bars down after
  the fact. Planted crashes: Sharpe 2.72 and worst bar -1.20% with the same-bar estimator, 0.93
  and -3.60% past-only.
- **252 on 24/7 data.** A 20% target sized with 252 periods delivers 24.35% a year on daily 24/7
  bars (sqrt(365/252) = 1.2035). It looks right only because the realised vol is annualised with
  the same wrong factor.
- **Realised vol drifts from target.** Past-only EWMA hits 20.31% on a GARCH(1,1) path with t(6)
  shocks and 20.19% through a threefold regime switch; on the free BTC 5m sample 20.86%, NVDA 1h
  22.20%. Report the realised figure, never the target as if it were achieved.
- **Turnover from target changes alone.** Between rebalances the price moves the exposure off
  target, and trading it back is turnover. On a simulated 5m path with a 7-day half-life and a 20%
  target the script counts 30.9x a year; changes of the target alone give 8.6x. A 0.1 band cut it
  to 1.1x, for 20.44% realised vol instead of 20.01%.
- **Leverage cap without the liquidation price.** A cap set from volatility alone ignores that one
  bar can move further than the margin at that leverage; the script warns when the worst bar at
  the cap would have lost more than half the equity.
- **Sanity identities.** With an exactly diagonal covariance HRP equals inverse variance (1e-16
  here); ERC risk contributions are equal (to 1.7e-16 here). A result that breaks them is a bug.

## How to report

- Method and variant in words (for HRP: linkage, distance, ordering, risk measure, and "as in
  López de Prado 2016" only for `ldp2016`), covariance estimator, lookback and rebalance schedule.
- Weights with risk contributions, not weights alone.
- For vol targeting: target, estimator and half-life, realised vol, mean and max leverage, share
  at the cap, turnover and cost drag.
- The annualisation (periods a year and calendar), the sample, and that in-sample weights are
  descriptive. No recommendation to hold any portfolio.

## Then

- `performance-metrics`: Sharpe, drawdowns and confidence intervals of the resulting series.
- `overfitting-control`: when several methods, lookbacks or targets were tried on one sample.
- `lookahead-audit`: truncate the data and check that past weights do not change.
- `backtest-audit`: for a full backtest that uses these weights.

## Sources

- López de Prado (2016), Building diversified portfolios that outperform out of sample. https://doi.org/10.3905/jpm.2016.42.4.059 (SSRN 2708678)
- Maillard, Roncalli and Teïletche (2010), The properties of equally weighted risk contribution portfolios. https://doi.org/10.3905/jpm.2010.36.4.060
- Ledoit and Wolf (2004), A well-conditioned estimator for large-dimensional covariance matrices. https://doi.org/10.1016/S0047-259X(03)00096-4
- Moreira and Muir (2017), Volatility-managed portfolios. https://doi.org/10.1111/jofi.12513
- Harvey et al. (2018), The impact of volatility targeting. https://doi.org/10.3905/jpm.2018.45.1.014
- J.P. Morgan and Reuters (1996), RiskMetrics Technical Document (EWMA volatility).
