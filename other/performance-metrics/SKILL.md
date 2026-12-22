---
name: performance-metrics
description: >-
  Computes Sharpe, Sortino, volatility, CAGR, drawdowns, PSR and a quantstats tearsheet with the
  periods per year the market's calendar implies (105,120 five-minute bars for 24/7 crypto, never
  a silent 252), a Sharpe confidence interval, Lo's autocorrelation adjustment, and no CAGR from
  under a year. Use when anyone asks for a Sharpe ratio, annualised return or volatility, max
  drawdown, a tearsheet, or performance stats of any returns, equity curve or backtest.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy, statsmodels, arch; quantstats and empyrical for the tearsheet and cross-check
metadata:
  use-cases: improve-your-backtest
  aperiodic-datasets: ohlcv
  example-prompt: "Give me the Sharpe, the drawdown and a tearsheet for these 5-minute returns."
---

# Performance metrics

Computes Sharpe, Sortino, volatility, CAGR, drawdowns, PSR, MinTRL and optional tearsheets with
explicit annualisation, confidence intervals and autocorrelation adjustments.

## Data

Simple per-period returns as decimals (0.001, not 0.1%), or an equity curve, or a price for buy
and hold. `time` is the bar open in UTC (left-labelled); other names via `--time-col`.

Use your own data with `--input file.parquet` (or `.csv`) and columns `time` + `ret`, or
`--equity-col equity`, or `--price-col close`. Optionally, try Aperiodic's free no-key samples
(this repository is published by Aperiodic): `--source aperiodic --sample btc-5m` (Binance
BTC-USDT perp, 5m, May 2025, `ohlcv.close`) or `--sample nvda-1h` (NVDA-USDT perp, 1h, July 2026);
`aperiodic-data` loads `ohlcv` for other perps.

## Procedure

1. **Fix the calendar before any number.** Run the script and read its "Annualisation" line:

   ```bash
   python scripts/metrics.py --input returns.parquet --json perf.json
   ```

   It infers the bar interval from `time` and uses a 365-day year by default (crypto and perps
   trade 24/7): 105,120 periods for 5m, 8,760 for 1h, 365 for 1d; weekly and monthly bars are 52
   and 12 on either calendar. Equities: `--calendar equity` (252 days). Anything else: `--periods-per-year N`. No time column: `--interval 5m`. If the
   user said "daily" but the timestamps say otherwise, the script stops; ask which is true.
2. **Get the returns right.** Simple returns compound; pass `--log-returns` if the column is log.
   Dollar PnL is not a return: divide by the capital at risk first. Percent columns (5 = 5%) are
   flagged (a return over 100%, or annual volatility over 300%); divide by 100.
3. **Add what the user knows.** `--rf 0.04` is an ANNUAL rate (converted to per period inside).
   `--benchmark-sr 1.0` is the annual Sharpe to beat for PSR and MinTRL.
4. **Read the Sharpe with its interval.** The table gives the analytic 95% interval (Lo 2002 with
   the skew and raw-kurtosis terms of Opdyke 2007) and a stationary block-bootstrap interval. If
   the Ljung-Box line says the returns are autocorrelated, quote the "Sharpe, Lo-adjusted" row
   with the intervals on that row (Newey-West, Lo 2002's non-IID case, and the bootstrap scaled by
   the same eta), not sqrt(periods) scaling. PSR and MinTRL then show Newey-West values too: quote
   those.
5. **CAGR only for a year or more.** Under a year the script prints "not annualised"; give the
   total return over the window instead. `--min-years` changes the cut-off; do not lower it to
   get a number. When the rows do not fill the dates (missing bars), CAGR and the time under
   water take the years from the dates, and the CAGR note says so.
6. **Tearsheet** (quantstats, the recommended library): add `--tearsheet tearsheet.html`. The call
   it makes, if you need it in your own code:

   ```python
   qs.reports.html(returns, rf=0.0, periods_per_year=105120, output="tearsheet.html")
   ```

   Every quantstats stat takes `periods=` too: `qs.stats.sharpe(r, periods=105120)`. empyrical
   takes `annualization=` and a PER-PERIOD `risk_free`. The script cross-checks both against its
   own numbers (agreement to 1e-9 is tested); a disagreement means the call is wrong.
7. **Sessions.** For a tokenized stock or other RWA perp, add `--split-weekend`: the perp trades
   24/7, the underlying does not, so one annual volatility mixes two regimes.
8. **Trials.** If this strategy was picked from several configurations, its Sharpe is biased up.
   Hand it to `overfitting-control` with the count of everything tried.

## Gotchas

- **252 is an equity default.** quantstats (`sharpe`, `volatility`, `cagr`, `reports.html`),
  empyrical (`period='daily'`), skfolio and PyPortfolioOpt all assume 252. On 5m crypto bars that
  understates Sharpe 20.4x: BTC perp buy and hold in May 2025 is 0.17 at 252 and 3.48 at 105,120;
  volatility 1.8% instead of 37%. On daily crypto, 252 understates Sharpe by a factor of 1.20.
- **quantstats-lumi defaults to 365**, upstream quantstats to 252. Same call, different number:
  always pass the periods.
- **A one-month CAGR is not a statistic.** The same BTC month annualises to a CAGR of 241%. The
  quantstats tearsheet prints it anyway; say so when you share one.
- **CAGR in quantstats and empyrical counts observations** (years = n / periods). Wrong periods,
  or missing bars, give a wrong CAGR. The script takes the years from the dates when the rows do
  not fill them, warns, and prints what quantstats' `cagr()` would give. In your own code, reindex
  to the full calendar with 0 where the strategy was flat (quantstats' `count()` skips NaNs while
  empyrical's `len()` counts them).
- **empyrical's `risk_free` is per period**, while quantstats' `rf` is annual. Passing an annual
  rate directly to empyrical subtracts the full year's rate from every single bar.
- **Sortino uses the downside deviation over all periods**, sqrt(mean(min(r - MAR, 0)^2)). The
  standard deviation of the losing days only gave 2.07 instead of 1.78 on the same series.
- **sqrt-of-time assumes no autocorrelation.** Monthly returns with AR(1) rho = 0.2 scale to a
  year by Lo's eta(12) = 2.879, not sqrt(12) = 3.464: sqrt scaling overstates the annual Sharpe
  by 20%. Smoothed, illiquid or mark-to-model returns are the usual case. The interval needs the
  same scaling and a standard error that sees the autocorrelation: on 600 AR(1) 0.5 returns,
  the iid 95% interval covered the true Sharpe 75% of the time, the Newey-West one 90%.
- **A month of data says little.** The BTC month's Sharpe of 3.48 has a 95% interval of
  [-3.24, 10.21]; PSR 0.845; MinTRL 81 days. Report the interval with the point.
- **Kurtosis conventions.** scipy and pandas return excess kurtosis (normal = 0); PSR and DSR
  need raw kurtosis (normal = 3). The script prints both, labelled.
- **Max drawdown starts from the initial capital**, so a loss on the first bar counts.
- **RWA perps.** On the NVDA perp, July 2026, weekend volatility was 11% annualised against 47% on
  weekdays (ratio 0.23).
- **An equity series on a 24/7 calendar** (no weekend bars) is flagged: pass `--calendar equity`.

## How to report

- One line: periods per year used and why ("105,120: 5m bars, 24/7, 365-day year").
- Window (dates, number of returns) and whether returns are of a backtest or live.
- Sharpe with its 95% interval and the number of observations; the Lo-adjusted Sharpe when
  autocorrelation is significant. Never a bare Sharpe.
- CAGR only for a window of a year or more; otherwise total return and "not annualised".
- Volatility, Sortino, max drawdown with its peak and trough dates and the longest time under
  water (and whether it is still under water), skew and raw kurtosis, hit rate.
- PSR against 0 (and against the user's benchmark), and MinTRL against the data you have.
- If you made a tearsheet: its path, the `periods_per_year` it used, and that its CAGR is not to
  be quoted when the window is under a year.
- If the result was chosen among several runs: say so and run `overfitting-control`.

## Then

- `overfitting-control`: the best of several configurations, or "is this Sharpe real?".
- `backtest-audit`: returns that come from a backtest (timing, fees, funding, slippage).
- `lookahead-audit`: a Sharpe that looks too good.

## Sources

- Lo (2002), The statistics of Sharpe ratios: https://doi.org/10.2469/faj.v58.n4.2453
- Opdyke (2007), Comparing Sharpe ratios: https://doi.org/10.1057/palgrave.jam.2250084
- Sortino and Price (1994), Performance measurement in a downside risk framework:
  https://doi.org/10.3905/joi.3.3.59
- Bailey and López de Prado (2012), The Sharpe ratio efficient frontier (PSR, MinTRL):
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1821643
- Politis and Romano (1994), The stationary bootstrap: https://doi.org/10.1080/01621459.1994.10476870
- Newey and West (1987), A simple, positive semi-definite, heteroskedasticity and
  autocorrelation consistent covariance matrix: https://doi.org/10.2307/1913610
