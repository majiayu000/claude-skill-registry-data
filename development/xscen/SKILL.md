---
name: xscen
description: xscen, a Python framework that builds climate scenarios from model ensembles with xclim, xsdba and intake-esm catalogues. Use when chaining extraction, regridding, bias adjustment, indicators and deltas.
license: CC0-1.0
metadata:
  package: conda-forge:xscen
  version: "0.16.0"
  checked: "2026-12-23"
  example: ran
---

Install from conda-forge, which the project recommends: the PyPI package lacks xESMF, so regridding is disabled there. In a `uv` environment `import xscen` fails with `No module named 'pip'` until you add `pip` to it. Version 0.16.0 needs xclim 1.0 or newer.

`compute_indicators` returns a dict keyed by output frequency, such as `"YS-JAN"`. Keep the `time` dimension (the default) in `climatological_op` when you will call `compute_deltas`, which needs it. Metadata travels in `cat:` attributes. In 0.15.3 `spatial.creep_fill` became `spatial.apply_weights`, and `spatial.creep_weights` takes `size`, the window width (`2 * n + 1`), in place of `n`. The old names still work with a warning.

```python
# conda install -c conda-forge xscen
import xclim
import xscen as xs

# ds: daily Dataset with tas (units K) and attributes "cat:type", "cat:xrfreq", ...
out = xs.compute_indicators(ds, indicators=[("tg_mean", xclim.atmos.tg_mean)])
clim = xs.climatological_op(out["YS-JAN"], op="mean", window=30,
                            periods=[["1981", "2010"], ["2041", "2070"]])
deltas = xs.compute_deltas(clim, reference_horizon="1981-2010", kind="+")
w = xs.spatial.creep_weights(mask, size=3, steps=1)      # mask: False where to fill
filled = xs.spatial.apply_weights(ds.tas, w)
```

Docs: https://xscen.readthedocs.io/en/latest/
