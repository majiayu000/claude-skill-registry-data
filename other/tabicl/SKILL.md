---
name: tabicl
description: TabICL, an open pretrained model for tables with a scikit-learn interface. Use when you want TabPFN-style regression, classification or forecasting with BSD-licensed weights and no login.
license: CC0-1.0
metadata:
  package: pypi:tabicl
  version: "2.2.1"
  checked: "2026-12-23"
  example: ran
---

Since 2.0.0 there is a `TabICLRegressor` beside the classifier, and both load TabICLv2 weights (about 110 MB) without an account. Regression quantiles come from `output_type="quantiles"` with the levels in `alphas`, and return `(rows, levels)`.

Forecasting needs the `forecast` extra. `TabICLForecaster.predict_df` takes `timestamp`, `target`, optional `item_id`, and covariates; pass known future covariates in `future_df`, or just `prediction_length`. It returns the mean in the `target` column by default, with quantile columns named by floats such as `0.1`. In 2.2.1 `predict(output_type="variance")` was corrected, so recompute variances from earlier versions.

```python
# pip install "tabicl[forecast]"
import numpy as np, pandas as pd
from tabicl import TabICLRegressor
from tabicl.forecast import TabICLForecaster

X = np.random.rand(200, 4)
reg = TabICLRegressor().fit(X[:150], X[:150, 0] * 3)
q = reg.predict(X[150:], output_type="quantiles", alphas=[0.1, 0.5, 0.9])
df = pd.DataFrame({"timestamp": pd.date_range("2025-01-01", periods=200), "target": np.random.rand(200)})
fc = TabICLForecaster().predict_df(df, prediction_length=14, quantiles=[0.1, 0.5, 0.9])
```

Docs: https://tabicl.readthedocs.io/en/latest/
