---
name: yug
description: Yug, Birla AI Labs' 272M-parameter zero-shot forecaster. Use when making probabilistic forecasts of evenly spaced series for non-commercial work, or when Yug forecasts look wrong for the sampling frequency.
license: CC0-1.0
metadata:
  package: pypi:yug
  version: "0.1.2"
  checked: "2026-12-23"
  example: read
---

Set `freq` on every call. It is an input to the model that selects a learned embedding, and it defaults to `"D"`, so hourly data left at the default gives a worse forecast. It takes pandas aliases such as `"h"`, `"15min"` or `"ME"`, one for all series or one per series.

Yug reads the latest 2048 points and returns quantiles 0.1 to 0.9 as `(series, quantiles, horizon)`. Quantiles are estimated from sampled trajectories; the default is 100, and about 30 is a fair trade on a CPU. For covariates, stack channels with the target first and pass that 2-D array inside a list; a bare 2-D array is read as separate series.

```python
# pip install yug
import numpy as np
from yug import YugPipeline

pipe = YugPipeline.from_pretrained("birlaailabs/yug", device_map="cpu")
flow = np.random.rand(1000).astype(np.float32)
fc = pipe.predict(flow, prediction_length=48, freq="h", num_samples=30, seed=0)
fc.median, fc.quantile(0.9)
```

The code is Apache-2.0. The weights, a 1.1 GB download, are CC-BY-NC-4.0.

Docs: https://github.com/birla-ai-labs/yug
