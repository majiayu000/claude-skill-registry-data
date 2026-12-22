---
name: overfitting-control
description: >-
  Says whether the best of many backtests is real and validates time-series models without
  leakage: Deflated Sharpe Ratio on per-period Sharpe and raw kurtosis, PBO by CSCV, MinTRL, an
  honest trial count, and purged, embargoed K-fold and combinatorial purged CV for overlapping
  labels. Use when someone tried several parameter sets, signals or models and asks if the winner
  is real, or cross-validates a model on financial time series.
license: MIT
compatibility: Python 3.11+ with numpy, pandas, scipy, scikit-learn; skfolio for CPCV
metadata:
  use-cases: improve-your-backtest find-new-alpha
  example-prompt: "I tried 200 parameter sets. Is the best one's Sharpe real?"
---

# Overfitting control

Two jobs: (a) test whether the best of N backtests survives selection bias (Deflated Sharpe Ratio,
PBO via CSCV, MinTRL), and (b) cross-validate time-series models with overlapping labels without
leaking future rows into training (purged, embargoed K-fold and CPCV).

## Data

- **Trials** (for DSR and PBO): a T x N table of per-period returns, one column per configuration
  tried, every column on the same dates; an optional `time` column. Returns, not equity curves:
  both scripts refuse columns that look like levels, row numbers or epoch times.
- **ML samples** (for CV): one row per sample in time order, feature columns, a label column, and
  where each label ends: a `t1` column (time or row number) or a fixed `--horizon` in rows.

Use your own data: pass `--input trials.parquet` (or `.csv`) to `dsr.py` and `pbo.py`, and
`--input samples.parquet --features f1,f2 --label y --horizon 20` to `purged_cv.py`. These scripts
run offline on your own data only (they share `qsio.py`, which other skills use for Aperiodic's
optional free sample).

## Procedure

**(a) Is the best of N real?**

1. **Count the trials honestly before computing anything.** Every configuration, lookback,
   threshold, asset, horizon and model variant that was run, including the ones thrown away,
   the ones that crashed, and earlier sessions. Ask the user; say the count in the answer. If
   the count is unknown, the script's "DSR if N had been" line shows how the answer moves.
2. **Deflated Sharpe.** With the trial matrix (best):

   ```bash
   python scripts/dsr.py --input trials.parquet --interval 1d --json dsr.json
   python scripts/dsr.py --input trials.parquet --interval 1d --n-trials 340   # 340 tried, file keeps 200
   ```

   With only the summary, name the units of the Sharpe; the script de-annualises:

   ```bash
   python scripts/dsr.py --sr 2.1 --sr-units annual --periods-per-year 365 --n-obs 1095 --n-trials 200
   ```

   Add `--sr-var` (variance of the trials' Sharpe ratios, `--var-units annual|period`), `--skew`
   and `--kurt` (RAW, normal = 3) or `--excess-kurt` when known. Without `--sr-var` the script
   assumes independent, skill-less trials (V = 1/(T-1) per period) and says so.
3. **PBO** on the same matrix (needs every trial, same dates):

   ```bash
   python scripts/pbo.py --input trials.parquet          # 16 blocks; --blocks 10 if it warns of < 20 rows a block
   ```

4. **MinTRL.** `dsr.py` prints how many observations the winner would need to beat SR0 at 95%.
   Compare it with the data available.
5. **Effective N.** `dsr.py` clusters the trials on correlation (López de Prado and Lewis 2019)
   and prints the DSR at the effective N as a sensitivity. The headline uses all N. Above 300
   trials it clusters the top 100 principal components of the distances, which takes seconds
   instead of minutes; `--no-effective-n` skips it.
6. For a p-value of the winner against a benchmark that controls for data snooping, use
   `arch.bootstrap.SPA` (Hansen 2005) on the trial matrix minus the benchmark.

**(b) Cross-validating a model on time series**

1. **Write down each label's span**: t0 = when the features are known, t1 = the last bar the
   label uses (a 20-bar forward return at bar t ends at t + 20).
2. **Run purged, embargoed K-fold and look at the leakage gap**:

   ```bash
   python scripts/purged_cv.py --input samples.parquet --features f1,f2,f3 --label y --horizon 20 --compare-shuffled
   ```

   In your own training loop use the splitter (scikit-learn API):

   ```python
   from purged_cv import PurgedKFold
   cv = PurgedKFold(n_splits=5, t1=t1, t0=t0, embargo=20)   # t1 per sample; rows sorted by t0
   cross_val_score(pipeline, X, y, cv=cv)
   ```

3. **Model selection and tuning: CPCV.** `--cpcv --folds 6 --test-folds 2` (skfolio's
   `CombinatorialPurgedCV`, purge set to the longest label span in rows) gives a distribution of
   path scores, not one number. Every hyperparameter setting compared is a trial for step (a).
4. **Put every fitted step inside the folds** (scaler, feature selection, PCA): use a scikit-learn
   `Pipeline`. Fitting them on all rows first leaks the test set into training.

## Gotchas

- **Annualised Sharpe in the per-period formula.** The paper's example gives DSR 0.9004 (SR0 =
  0.1132 per day, 1.79 annualised). Plugging the annualised Sharpe and SR0 into the same formula
  gives 0.99999994. Every input is per period: daily Sharpe for daily returns.
- **Excess kurtosis where raw is needed.** scipy and pandas return excess. The PSR paper's 0.913
  becomes 0.920. `dsr.py` refuses a kurtosis below 1 + skew^2, which can only be excess.
- **A t-test on the winner ignores selection bias.** A high single-strategy t-stat or undeflated
  PSR can still fail DSR at 95% once N is large, because SR0 rises with N.
- **DSR asks more than Bonferroni.** Bonferroni tests whether all N trials have zero Sharpe; DSR
  tests whether the winner's true Sharpe exceeds SR0, the expected maximum of N skill-less tries.
  State which question your number answers.
- **A CSV saved with pandas' default index has an `Unnamed: 0` column.** Read as a trial, a
  monotonic row index dominates every split and drives PBO to 0 and DSR to 1. Both scripts drop it
  with a note; write `to_csv(index=False)`.
- **Every trial counts.** Discarded, failed and earlier runs all enter N. Leaving losers out of the
  matrix inflates DSR and lowers PBO. All-zero configurations (never traded) stay in with Sharpe 0.
- **Effective N is a sensitivity, not a replacement for N.** Correlated trial families reduce
  effective N; report it beside N, not instead of it.
- **Shuffled K-fold leaks overlapping labels.** On a random walk with multi-bar forward labels,
  shuffled K-fold reports far above 50% accuracy while purged, embargoed contiguous K-fold stays
  near 50%. Never use `KFold(shuffle=True)` or `train_test_split(shuffle=True)` on overlapping labels.
- **`TimeSeriesSplit` is not purging.** Without `gap` set to the label span it trains on labels
  that end inside the test window, and it never embargoes.
- **skfolio's `purged_size` counts rows and applies on both sides of each test fold**; set it to
  the longest label span in rows. A time-based horizon must be converted first.
- **PBO needs all configurations on the same dates.** Trials run on different windows cannot be
  combined; neither can a matrix with the losing columns deleted.
- **PBO on pure noise sits near 0.5** (0.507 in the seeded test) and falls to 0.000 with one
  planted edge. A PBO near 0.5 says the selection process has no skill, whatever the winner's
  in-sample Sharpe.

## How to report

- The sentence the script prints: "Selected from N trials: deflated Sharpe ratio x ...". Then
  the best Sharpe (per period and annualised), SR0, the undeflated PSR for contrast, PBO with
  its block count, and MinTRL against the data available.
- What V[SR] was: measured across the trials, given, or the independent-noise assumption.
- The trial count and how it was established; the effective N as a sensitivity.
- Verdicts in plain words: "survives deflation at 95%" or "not distinguishable from the best of
  N skill-less tries". Never "it is real" or "it will work".
- For CV: the purged and embargoed score per fold and its mean, the label span and embargo, and
  the shuffled score only as the size of the leakage it would have reported.

## Then

- `performance-metrics`: the winner's Sharpe with the right annualisation and its interval.
- `backtest-audit`: costs, timing and funding before any of this matters.
- `lookahead-audit`: a leak in the features makes every trial look good.

## Sources

- Bailey and López de Prado (2014), The deflated Sharpe ratio:
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2460551
- Bailey and López de Prado (2012), The Sharpe ratio efficient frontier (PSR, MinTRL):
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=1821643
- Bailey, Borwein, López de Prado and Zhu (2017), The probability of backtest overfitting:
  https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2326253
- López de Prado (2018), Advances in Financial Machine Learning, Wiley, ch. 7 (purged K-fold) and
  ch. 12 (CPCV). ISBN 978-1-119-48208-6
- López de Prado and Lewis (2019), Detection of false investment strategies using unsupervised
  learning methods: https://doi.org/10.1080/14697688.2019.1622311
- Hansen (2005), A test for superior predictive ability: https://doi.org/10.1198/073500105000000063
