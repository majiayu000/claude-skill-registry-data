---
name: sktime
description: sktime, a common Python interface for time-series models. Use when calling update() on a forecaster, pretraining a global model, or fixing sktime code written before 1.0 or 1.3.
license: CC0-1.0
metadata:
  package: pypi:sktime
  version: "1.3.0"
  checked: "2026-12-23"
  example: ran
---

From 1.3.0 `update()` no longer refits forecasters that lack their own update. The call still succeeds and moves the cutoff, but the parameters stay as first fitted. Check `forecaster.get_tag("capability:update")`, and wrap the forecaster in `UpdateRefitsEvery` to refit on all data as before. A related config, `remember_data`, is now `False`.

Global forecasting changed in 1.0.0: call `pretrain` on the panel, then `fit` on the series to forecast. Find such models with the tag `capability:pretrain`; the tag `capability:global_forecasting` and passing `y` to `predict` are gone. The `all_extras` install was cut back in 1.0.0, so install what an estimator's error message asks for. Python 3.11 is the minimum.

```python
# pip install sktime
from sktime.datasets import load_airline
from sktime.forecasting.stream import UpdateRefitsEvery
from sktime.forecasting.trend import PolynomialTrendForecaster

y = load_airline()
f = UpdateRefitsEvery(PolynomialTrendForecaster(degree=1))
f.fit(y[:-24], fh=[1, 2, 3])
f.update(y[-24:-12])
f.predict()   # refitted on all data seen
```

Docs: https://www.sktime.net/en/stable/changelog.html
