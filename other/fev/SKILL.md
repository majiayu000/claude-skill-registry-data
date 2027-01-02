---
name: fev
description: fev, forecast evaluation from the AutoGluon team. Use when scoring a time-series model on fixed rolling windows, comparing with the fev-bench or fev-text leaderboards, or reading scores made before 0.11.
license: CC0-1.0
metadata:
  package: pypi:fev
  version: "0.11.1"
  checked: "2026-12-23"
  example: ran
---

fev fixes the dataset, cutoffs, horizon and metric in a `Task`, so two people get the same number. Rerun scores made before 0.11.0 if you used `convert_input_data(..., as_univariate=True)` with a library that returns series sorted by id, such as StatsForecast, or passed a `datasets.Dataset` after `.sort()`, `.select()` or `.filter()`: both could pair forecasts with the wrong series. 0.11.0 needs Python 3.11 and prefixes univariate ids with the item position.

Predictions are one list per window, in the item order of `past_data`. Pass `quantile_levels` to the task for probabilistic metrics. `Task.scores_per_item` gives one row per item and window. Benchmark definitions are YAML files under `benchmarks/` in the repository, loaded with `fev.Benchmark.from_yaml`.

```python
# pip install fev
import fev

task = fev.Task(dataset_path="autogluon/chronos_datasets", dataset_config="m4_hourly",
                horizon=24, num_windows=2, eval_metric="MASE")
windows = [w.get_input_data() for w in task.iter_windows()]
preds = [[{"predictions": [y[-1]] * task.horizon} for y in past["target"]] for past, future in windows]
print(task.evaluation_summary(preds, model_name="naive")["test_error"])
print(task.scores_per_item(preds).head())
```

Docs: https://autogluon.github.io/fev/latest/
