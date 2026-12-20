---
name: worldquant-101-alphas
description: Runs 86 of the 101 formulaic alphas WorldQuant published through Zura Kakushadze on about 65 large US stocks, with today's top and bottom names and each alpha's one-year information coefficient. Use when the user asks for WorldQuant alphas, price-volume factors or a cross-sectional signal scan.
---

# worldquant-101-alphas

## Who runs it

Formulas by Zura Kakushadze (Quantigic), published in the paper with the permission of WorldQuant, which says 80 of the 101 alphas are in production.

## In their own words

> "the 101 alphas we present here are not "toy" alphas but real-life trading alphas used in production"
> Kakushadze, [101 Formulaic Alphas](https://arxiv.org/pdf/1601.00991)

## The rules

1. The formulas are Appendix A.1 of the paper, kept as text in `_formulas.py` and parsed by `alphas.py` into the operators of Appendix A.2: rank, delay, delta, correlation, covariance, scale, signedpower, decay_linear, indneutralize, ts_min, ts_max, ts_argmax, ts_argmin, ts_rank, min, max, sum, product, stddev, adv{d}.
2. Choices where the paper leaves room: ts_rank returns rank / d in (0, 1]; ts_argmax and ts_argmin count 1 for the oldest day of the window to d for today; non-integer windows are floored (as the paper says); min and max with a number as second argument are ts_min and ts_max, otherwise element-wise; a correlation over a full window with zero variance is set to 0; adv{d} is average daily share volume (the paper says dollar volume, but alphas such as #7 then become constant; `--adv-dollars` gives the literal reading).
3. vwap is not in free daily data, so by default vwap = (high + low + close) / 3. Those alphas are marked with * in the output. `--exact-only` skips them.
4. IndNeutralize at the sector level (#58, #76, #79, #82) uses a ten-sector map of the built-in universe.
5. Skipped (15): #56 needs market cap. #48, #67, #90, #100 need GICS sub-industry. #59, #63, #69, #70, #80, #87, #89, #91, #93, #97 need GICS industry. None of these is available for free.
6. The formulas remain the property of their authors and WorldQuant as stated in the paper; the parser and runner are MIT.

## Data

yfinance adjusted OHLCV for the 65 stocks in `_lib/universes.py` (four years of history). No key needed.

## Run

```bash
pip install -r strategies/requirements.txt
python strategies/worldquant-101-alphas/run.py
```

## Read the output

One line per alpha: its one-year information coefficient (mean daily rank correlation of the alpha with the next day's return), the share of positive days, today's five highest and five lowest names, then the list of skipped alphas. `strategies/out/worldquant-101-alphas_positions.csv` has the latest alpha values per stock. Use `--only 1,6,101` for a few alphas.

## Source

Kakushadze, "101 Formulaic Alphas", arXiv:1601.00991. https://arxiv.org/abs/1601.00991
