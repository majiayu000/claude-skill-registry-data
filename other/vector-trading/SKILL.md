---
name: vector-trading
description: Write, check, backtest and optimize trading alphas with the vth command of Vector Trading Harness. Use when asked to create a strategy, test an idea on historical bars, sweep parameters, or inspect stored runs.
---

# Alpha research with vth

`vth` is the one interface. Run it from the project folder: it uses `data/`, `alphas/`,
`profiles/` and the run store of its home (`--home`, else `VT_HOME`, else the current folder).
This skill covers research on stored bars; nothing in it places an order or uses an account.

Read the default text output. Add `--json` only when a program must parse it: one envelope,
`{"ok": true, "schema": "vt.backtest.v1", "data": {...}}` or
`{"ok": false, "schema": "vt.error.v1", "error": {"code": ..., "message": ...}}`.

## Workflow

1. Inspect the data. `setup.sh` wrote the synthetic sample panel `sample_panel` (fictional
   prices); `vth data sample` writes it again.

```bash
vth data list
```

```bash
vth data show sample_panel
```

   Real history: `vth sources list` shows the sources and markets; then
   `vth data download --id ID --source SOURCE --market MARKET --symbols A,B` and later
   `vth data refresh ID`. These two use the network; run them only when the user asks.
2. Write the alpha as `alphas/<name>.py` (start from a pattern below) and lint it by name
   (`vth alphas lint` takes a path only on a person's own terminal; elsewhere use `-` with the
   file on standard input).

```bash
vth alphas validate top_trend
```

3. Run the look-ahead check. It exits 3 unless the report is ok.

```bash
vth check -a top_trend -d sample_panel
```

4. Backtest. It repeats a short look-ahead pre-check first. Set parameters with `-P name=value`
   (repeat), the profile with `-p`, the period with `--from` and `--to`; `vth backtest --help`
   lists the risk flags. `vth compare` runs the alpha raw, with its risk controls and next to a
   benchmark.

```bash
vth backtest -a top_trend -d sample_panel -P top_n=1
```

5. Optimize on a train/test split (the last part of the bars is the test period, `--test-frac`).
   A grid is `name=[1,2,3]` or `name=8..16:2`; `--preview` only counts the combinations.

```bash
vth optimize -a top_trend -d sample_panel -g "lookback=[10,20,40]" -g "top_n=[1,2]" --min-trades 10
```

6. Read the stored runs. `RUN_ID` is the `run` line of a backtest or the `Run` column here;
   `vth runs steps RUN_ID` lists every step of an optimization.

```bash
vth runs list -a top_trend
```

```bash
vth runs show RUN_ID
```

More: `vth alphas list`, `vth alphas show NAME`, `vth profiles show ID`, `vth metrics list`
(what each metric means) and `vth ta list` (every operator with its parameters).

## Alpha rules

- One alpha per file: `alphas/<name>.py` holds the alpha `<name>` (lower case, digits, `_`).
- Import only `from vector_trading import DataFrame, Series, register_alpha, ta` (and `math` or
  `typing` when needed). `pandas`, `numpy`, `os`, `sys`, `subprocess`, `socket`, `requests`,
  `httpx`, `urllib`, `pathlib` and `shutil` are refused; `vth alphas lint` also flags `open`,
  `exec` and `eval`.
- Signature `def name(df: DataFrame, window: int = 20, ...) -> Series`: every parameter after
  `df` has a type (`int`, `float`, `bool`, `str`) and a default. Parameters live only there; the
  decorator takes the name, `description`, and optionally `lookback` and `tags`.
- Return one `Series` built from `df`: `True` means hold, a number is a raw weight.
- No whole-column statistics: `Series.sum`, `mean`, `std`, `min`, `max`, `median` and `quantile`
  raise `BANNED_METHOD`. Use `x.rolling(n)` and `ta.ts_*` over past bars, `ta.cs_*` across symbols.
- No loops and no indexing: iterating a Series, `s[0]`, `.iloc`, `.apply` and `.map` are refused.
- Pure: no files, no network, no printing, no global state.

## Semantics in three lines

Time-axis methods (`shift`, `pct_change`, `rolling`, `ta.ts_*`) run per symbol over its own bars.
`ta.cs_*` operators run across all symbols at each bar time.
The output is a raw weight per symbol and bar; the platform scales it into positions.

## Patterns

Selection with `ta.cs_top_n`, filtered with `where` (a null is never selected):

```python
# alphas/top_trend.py
from vector_trading import DataFrame, Series, register_alpha, ta


@register_alpha("top_trend", description="Top N symbols by return, above their EMA")
def top_trend(df: DataFrame, lookback: int = 20, ema_span: int = 50, top_n: int = 2) -> Series:
    trend_ok = df["close"] > ta.ts_ema(df["close"], span=ema_span)
    score = df["close"].pct_change(lookback).where(trend_ok)
    return ta.cs_top_n(score, n=top_n)
```

Entry and exit with `ta.ts_latch` (true from entry until exit; exit wins on the same bar):

```python
# alphas/dip_hold.py
from vector_trading import DataFrame, Series, register_alpha, ta


@register_alpha("dip_hold", description="Buy below the lower band, hold until the mean")
def dip_hold(df: DataFrame, window: int = 30, k: float = 2.0) -> Series:
    close = df["close"]
    mean = close.rolling(window).mean()
    lower = mean - k * close.rolling(window).std()
    return ta.ts_latch(close < lower.shift(1), close >= mean)
```

Long/short, dollar neutral, with `ta.cs_demean` and `ta.cs_scale` (equal long and short value,
not market neutral). It needs a profile that allows shorts:

```python
# alphas/reversal_ls.py
from vector_trading import DataFrame, Series, register_alpha, ta


@register_alpha("reversal_ls", description="Long recent losers, short recent winners")
def reversal_ls(df: DataFrame, window: int = 10) -> Series:
    score = -df["close"].pct_change(window)
    return ta.cs_scale(ta.cs_demean(score), target_gross=1.0)
```

```bash
vth backtest -a reversal_ls -d sample_panel -p binance_perp --position-mode LONG_SHORT_BALANCED
```

A benchmark symbol of the same panel with `ta.ref`:

```python
# alphas/beat_benchmark.py
from vector_trading import DataFrame, Series, register_alpha, ta


@register_alpha("beat_benchmark", description="Hold symbols whose return beats the benchmark")
def beat_benchmark(df: DataFrame, benchmark: str = "BTCUSDT", window: int = 60) -> Series:
    ret = df["close"].pct_change(window)
    excess = ret - ta.ref(ret, symbol=benchmark)
    return (excess > 0) & (df["symbol"] != benchmark)
```

## Mistakes to avoid

| Pattern | Problem | Fix |
|---|---|---|
| `x / x.sum()` | No whole-column sum exists; it would use the future | `ta.cs_scale(x)` |
| Min-max scaling over the whole series | Uses future extremes | `x.rolling(n).rank()` or `ta.cs_rank(x)` |
| `ta.ts_obv(...) > 0` | The cumulative level depends on the first bar | `ta.ts_obv(...).diff(20) > 0` |
| A long `ta.ts_ema` span | Old bars keep weight for thousands of bars | Let `vth check` measure the lookback, or shorten the span |
| Entry/exit with `ffill` on a clipped Series | No nulls, so nothing is filled | `ta.ts_latch(entry, exit)` |
| `shift(-1)`, `bfill()` | Read later bars; they raise `LOOKAHEAD` | `shift(1)`, `ffill()` |

## Choosing a profile

Pick it with `-p` (default `binance_spot`); `vth profiles show ID` prints every field.

- `binance_spot`: crypto spot in USDT, no leverage, long only.
- `binance_perp`: USDT-margined perpetuals, leverage up to 3, shorts allowed; no funding.
- `vn_futures_vn30`: VN30 index futures in VND per contract, leverage up to 5, shorts allowed.
- `vn_stock_hose`: HOSE stocks and ETFs in VND, board lot 100, no leverage, long only.
- `vn_stock_hnx`: HNX stocks in VND, board lot 100, no leverage, long only.
- `vn_stock_upcom`: UPCOM stocks in VND, board lot 100, no leverage, long only.

The Vietnam stock profiles do not model T+2 settlement, the sales tax or the price bands. A
custom profile is a YAML file in `profiles/`; `vth profiles validate FILE` lists its problems.

## Reading results

- `vth backtest` (`vt.backtest.v1`): `metrics` (`vth metrics list` explains each key), `trades`
  among them, `assumptions` (the lines under "Assumptions"), `diagnostics.rule_counts` (why
  weights were cut), `events` (stop exits, breakers), `period` and `run_id`.
- `vth optimize` (`vt.optimize.v1`): `best_params`; `steps` with `rank`, `params`, `train` and
  `test` (the objective in each period), `train_metrics`, `test_metrics`, `trades` and
  `eligible` (enough trades); `summary.rank_correlation` (does the train ranking hold in the test
  period), `summary.in_sample_only` and `summary.warning`, printed as a `Warning:` line.
- `vth compare` (`vt.compare.v1`): the `raw`, `managed` and `benchmark` variants side by side.
- Always report the test value next to the train value of a parameter set, and quote the
  overfitting warning word for word when it is printed.

## Error handling

Exit codes: 0 ok, 1 change the input, 2 a bug or an unknown command or option, 3 a failed check,
4 cancelled. Text output prints `Error [CODE]: message`; `--json` puts it in `error.code`.

| Code | What to do |
|---|---|
| `CONFIG_ERROR` | A flag or value is wrong; the message says which. Fix it and rerun. |
| `DATA_ERROR` | Unknown dataset or run, or a bad panel: `vth data list`, `vth data validate ID`. |
| `PROFILE_INVALID` | Fix the fields `vth profiles validate FILE` lists. |
| `ALPHA_NOT_FOUND` | `vth alphas list`: a file that fails to import shows `ERROR` and why. |
| `ALPHA_DUPLICATE` | Two files register one name; rename one. |
| `ALPHA_IMPORT` | A refused import or an error while importing a file: `vth alphas validate NAME`. |
| `ALPHA_OUTPUT` | Return one Series built from `df`. |
| `BANNED_METHOD` | Replace the loop, index or whole-column call with a rolling or `ta` operator. |
| `LOOKAHEAD` | The alpha reads the future (exit 3). Fix the alpha and rerun `vth check`; never skip the check. |
| `STORE_ERROR` | The run store failed; report the message. |
| `CANCELLED` | Stopped by the user (exit 4); rerun only if asked. |
| `INTERNAL` | A bug (exit 2); report the message, do not work around it. |

A `vth check` that is not ok exits 3 without a code: `ok` is false and the report names the
mismatching bars. Fix the alpha the same way.

## Honesty rules

- Never present in-sample (train) results as expected performance; give the test period next
  to them, and say when a result exists only in sample.
- State the assumptions block of every result you report, and that the sample panel is synthetic.
- Say when a result rests on few trades; read `trades` and use `--min-trades` when optimizing.
- A backtest is not a forecast: name what the profile leaves out (settlement, taxes, funding).
- Quote numbers only as the CLI printed them; never round them up or invent one.
