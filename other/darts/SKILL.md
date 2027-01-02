---
name: darts
description: Darts, a Python forecasting library with local, neural and pretrained models. Use when installing Darts, loading saved Darts models, or fixing code written for u8darts or versions before 0.41.
license: CC0-1.0
metadata:
  package: pypi:darts
  version: "0.48.1"
  checked: "2026-12-23"
  example: ran
---

Since 0.41.0 the package is `darts`, and `u8darts` is its old name. Plain `darts` has no PyTorch: neural and pretrained models need `darts[torch]`, and Prophet, CatBoost, LightGBM, XGBoost and StatsForecast come with `darts[notorch]`. `darts[all]` has both. Code written for the earlier `darts` package needs `darts[torch]` to keep working.

Since 0.48.0 `load()` uses restricted deserialisation. Standard models load as before; a file with custom objects needs `trusted=True`, which can run code from that file. `weights_only` was removed from the neural models' load methods. Percentage metrics such as `mape` take a `zero_division` argument since 0.47.0 and no longer raise on zeros. Python 3.11 is the minimum.

```python
# pip install darts
import numpy as np, pandas as pd
from darts import TimeSeries
from darts.models import ExponentialSmoothing

s = TimeSeries.from_times_and_values(pd.date_range("2010-01-01", periods=120, freq="MS"),
                                     10 + np.sin(np.arange(120) / 12 * 6.28))
model = ExponentialSmoothing()
model.fit(s[:-12])
fc = model.predict(12, num_samples=100)   # fc.shape == (12, 1, 100)
model.save("es.pkl")
model = ExponentialSmoothing.load("es.pkl")
```

Docs: https://unit8co.github.io/darts/
