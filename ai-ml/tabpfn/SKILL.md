---
name: tabpfn
description: TabPFN, a pretrained model for tabular classification and regression. Use when fitting small or mid-sized tables without tuning, or when TabPFN asks for a licence, a token or a refit after an upgrade.
license: CC0-1.0
metadata:
  package: pypi:tabpfn
  version: "10.5.0"
  checked: "2026-12-23"
  example: read
---

`TabPFNClassifier()` and `TabPFNRegressor()` load TabPFN-3.5 since 9.0.0. The code is Apache-2.0, but every default weight since 2.5 is non-commercial. The first `fit` checks that the user has accepted the licence. Accepting is the user's decision: ask them to do it at https://ux.priorlabs.ai and to set `TABPFN_TOKEN`. TabPFN-2 weights allow commercial use with attribution, through `create_default_for_version(ModelVersion.V2)`.

Pass raw columns, including text and missing values, and declare categories with `categorical_features_indices` in place of integer codes. Regressors saved before 10.0.0 must be fitted again. `sample_weight` raises for every released model since 10.1.0, which also breaks `BaggingRegressor` around it. On a CPU, 3.x models refuse tables above 5,000 rows and older ones above 1,000, unless you pass `ignore_pretraining_limits=True`.

```python
# pip install tabpfn
import numpy as np
from tabpfn import TabPFNRegressor

X = np.random.rand(200, 4)
y = 3 * X[:, 0] + X[:, 1] ** 2
model = TabPFNRegressor().fit(X[:150], y[:150])
q10, q50, q90 = model.predict(X[150:], output_type="quantiles", quantiles=[0.1, 0.5, 0.9])
```

The project ships a fuller skill: https://github.com/PriorLabs/TabPFN/blob/main/SKILL.md

Docs: https://docs.priorlabs.ai/models
