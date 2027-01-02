---
name: geossm
description: geossm, a Python package for geostatistical state-space models on GeoDataFrames. Use when modelling daily air quality or similar station data over space and time with a low-rank SPDE field and Kalman filtering in JAX.
license: CC0-1.0
metadata:
  package: pypi:geossm
  version: "3.0.2"
  checked: "2026-12-23"
  example: read
---

Install with `pip install geossm` on Linux x86-64 with Python 3.10 or later. The project does not support macOS or Windows, and Linux arm64 fails because gmsh has no wheel there. Minimal Debian images also need `libglu1-mesa libxcursor1 libxft2 libxinerama1`.

```python
import geossm.datasets as ds
from geossm.stmodel import LRStateSpaceModel
from geossm.covmodel import SPDEApproxCov, buildMesh2d

agri, shape = ds.load_dataset("agrimonia")
domain = [list(shape.geometry[0].geoms)[0].buffer(0.3)]
model = LRStateSpaceModel(agri, ["AQ_pm10 ~ 1 + WE_temp_2m"], domain=domain)
mesh, poly = buildMesh2d(model.points[0], lowrank=0.5, domain=domain)
model = model.setup(cov_fun=[SPDEApproxCov(latlon=True).setup(mesh, domain=domain)])
results = model.fit()
print(results.summary())
```

Your GeoDataFrame needs `geometry` and `time` columns, and there is one formula per response. Mesh sizes are in the units of the data CRS, so project longitude and latitude for metric distances.

`setup()` returns the configured model; keep its return value. Standard errors appear after `results.compute_cov_params()`. Use `results.get_prediction(new_gdf)` for new locations. Set `JAX_PLATFORMS` and `jax_enable_x64` before importing geossm.

Docs: https://jacopoRodeschini.github.io/geossm/
