---
name: mind
description: MIND, a location encoder that turns latitude and longitude into an embedding. Use when a model needs a geographic prior and you have coordinates but no imagery, or need a strong location baseline.
license: CC0-1.0
metadata:
  package: github:taylor-geospatial/mind
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

MIND was distilled from AlphaEarth, Climplicit, GeoCLIP and SINR. The vector depends on place alone, so it cannot show change over time; pair it with weather or imagery for that. It also makes a useful check: if coordinates alone score as well as your model, the model has learned geography.

```python
# pip install torch numpy safetensors huggingface_hub
import torch
model = torch.hub.load("taylor-geospatial/mind", "mind", trust_repo=True)
coords = torch.tensor([[51.08, -4.12], [37.77, -122.42]])     # latitude, longitude
with torch.inference_mode():
    full = model(coords, return_features=True)                # (n, 3072)
features = full[:, :64]
```

Weights are 227 MB. Cut the vector at 64, 128, 256, 512, 1024 or 2048; early dimensions hold broad patterns and later ones finer detail. Split training and test points by spatial blocks, because nearby points get similar vectors and random splits flatter the score.

Cloning the repository (Python 3.13) adds `fit_ridge_cp`, a ridge regression that penalises the finer dimensions more.

Docs: https://github.com/taylor-geospatial/mind
