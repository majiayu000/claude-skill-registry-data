---
name: lookahead-audit
description: >-
  Finds look-ahead bias in features, labels and backtests. Runs a truncation test (a feature
  recomputed on data cut at t must equal its full-sample value at t) and a static scan for
  full-sample normalisation, centred windows, shift(-k), backward fills, right-labelled resampling,
  forward as-of joins, same-bar fills and joins on bar open. Use when building, normalising or
  reviewing features, signals or a backtest, or whenever a result looks too good.
license: MIT
compatibility: Python 3.11+ with numpy and pandas
metadata:
  use-cases: improve-your-backtest find-new-alpha
  aperiodic-datasets: ohlcv flow
  example-prompt: "Check these features for look-ahead before I backtest them."
---

# Look-ahead audit

Look-ahead is the commonest reason a backtest is too good: a z-score that knows the whole
sample's mean, a smoothing window that reaches past t, a position that earns the return of the bar
that produced it. Reading the code finds some of it. Running it finds the rest: cut the data at t,
recompute, and anything at or before t that changes was using the future. This skill does both
and says which line to fix.

## Data

Inputs: the feature code (files or a folder; `.py` and `.ipynb`; pandas and polars), and for the
dynamic test the feature function plus a table it runs on, with a `time` column (bar OPEN, UTC) and
whatever columns the function reads. A panel (one row per time and asset) needs `--key asset`.

Use your own data with `--input file.parquet --feature features.py:make_features`. Optionally, try
Aperiodic's free no-key BTC-USDT 5m sample (this repository is published by Aperiodic):
`--source aperiodic --sample btc-5m --dataset flow`. Aperiodic metrics datasets are left-labelled
(`time` = bar open, known at `time + interval`); `aperiodic-data` loads them.

## Procedure

1. **Scan the code** for known patterns:
   ```bash
   python3 scripts/scan_lookahead.py research/ --json scan.json
   ```
   Fix every `leak`. Read every `check` line and fix or justify it. `label` rows (targets built
   with `shift(-k)`) are fine only if they never enter the features.
2. **Make the features a function**: `make_features(df) -> DataFrame`, one row per input row, same
   index (or `time` as the index), no `dropna` inside, deterministic (seed anything random), on
   data sorted by time. A polars function gets a polars DataFrame with `--polars`.
3. **Run the truncation test**:
   ```bash
   python3 scripts/truncation_test.py --feature features.py:make_features --input bars.parquet
   ```
   Every column marked LEAK must be fixed; the "what it looks like" column says whether the whole
   history moved (a full-sample statistic) or only the last rows (a centred window, a negative
   shift, a backward fill). Leaks that need a gap to show (`bfill`) only appear at cuts landing on
   a gap: on sparse data raise `--cuts 200`. Every column is compared, labels and strings too
   (a `pd.qcut` category leaks like its codes). On a panel pass `--key asset`: cuts then fall
   between timestamps, so a cross-sectional rank at one time is not read as a leak.
   Re-run until every column is `ok`.
4. **Normalise with the past only**: `z_t = (x_t - mean(x[t-w+1..t])) / std(x[t-w+1..t])` from
   `rolling(w)` or `expanding()`; fitted scalers, bins and PCA on the training window only.
5. **Check the clock of each input**: a bar stamped t is known at `t + interval`; tables of another
   frequency are joined on when they were known (`market-data-hygiene`, `asof_join.py`). The
   truncation test cannot see a leak that was joined in before the function ran.
6. **Check execution timing**: a position decided on bar t's data earns from bar t+1:
   `pnl = position.shift(1) * ret`. Then the delay test: shift positions one bar more. A Sharpe that
   falls from high to near zero says the edge was timing, not signal.
7. **Re-run the backtest** with the fixes and report before and after.

## Gotchas

- **Full-sample normalisation**: `(x - x.mean()) / x.std()`, `scipy.stats.zscore`,
  `StandardScaler().fit_transform(X)` on all rows, `pd.qcut`, min-max over the column, `fillna(x.mean())`.
  Each value at t then depends on every later value; the truncation test shows the whole history
  changing. Use rolling or expanding statistics.
- **Centred windows look like signal on pure noise.** On a random walk of 20,000 bars, close minus
  its centred 21-bar mean has a next-bar rank IC of -0.35; the trailing version has -0.00. Any
  `center=True`, `np.convolve(..., mode="same")`, `scipy.signal.savgol_filter`, `filtfilt`,
  `lowess` or the Hodrick-Prescott filter (`hpfilter`, two-sided) does the same. The static scan
  names these, not a centred filter you wrote yourself; the truncation test catches both.
- **`shift(-k)` belongs in labels only.** In a feature it is the next bar's value.
- **`bfill` and `interpolate` fill a gap with the value after it.** Use `ffill`, or leave it missing.
- **Same-bar execution**: `signal * ret` on the same row trades bar t's return with a signal
  computed from bar t. Shift the position, or use the next bar's return. The scan follows a
  position lagged on an earlier line (`pos = signal.shift(1)`), so `pos * ret` there is not flagged.
- **Bar labels**: a bar stamped 00:00 at 5m closes at 00:05. Using its close "at 00:00" is one bar
  of look-ahead, and joining an hourly bar on its stamp is up to an hour of it. Mixed sources are
  where it hides: bars you stamp at their close, merged on equal timestamps with bars stamped at
  their open (Aperiodic's), take the bar that starts at each close. Join on `known_at` instead.
- **Resampling with right labels** (`label="right"`, or pandas `"W"` and `"ME"`, which label on the
  right by default) stamps a bucket with its close; read as an open, every later join is early.
- **`merge_asof(direction="forward" | "nearest")`** attaches a later row. Backward only.
- **Shuffled splits** (`train_test_split` default, `KFold(shuffle=True)`) put the future in training,
  and overlapping labels leak across folds (López de Prado 2018, ch. 7): `overfitting-control`
  does purged, embargoed folds.
- **A pass is not proof.** Truncation covers what the function computes from its input. It does not
  see a leaky join made earlier (or inside the function, against a table it reads in full itself),
  execution timing, a universe picked from today's listings, or a parameter chosen on the test set.
- **Vendor fields**: some are already past-normalised (Aperiodic documents `flow_toxicity_score` as
  "past-normalized"); others are raw and need trailing normalisation. Read the field's definition.

## How to report

- Each finding: file and line, the rule, why it leaks, the fix. Then the truncation table with the
  first leaking timestamp per column.
- Before and after: the metric that moved (IC, Sharpe, hit rate) with the leak and without it, on
  the same data. A big drop is the finding, not a failure of the fix.
- What the audit did not cover (joins outside the function, execution, selection), and which skill
  covers it.
- The static scan and the truncation test both passing is "no look-ahead found by these tests",
  not "no look-ahead".

## Then

- `market-data-hygiene`: point-in-time joins (`asof_join.py`) and bar labels.
- `overfitting-control`: purged, embargoed cross-validation and selection bias.
- `backtest-audit`: execution timing, costs, funding and an independent PnL recomputation.
- `signal-evaluation`, `performance-metrics`: once the features are clean.

## Sources

- López de Prado (2018), *Advances in Financial Machine Learning*, ch. 7 (leakage in
  cross-validation). Wiley, ISBN 978-1-119-48208-6
- pandas `rolling(center=...)`: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rolling.html;
  numpy `convolve(mode="same")`: https://numpy.org/doc/stable/reference/generated/numpy.convolve.html
