---
name: xsdba
description: xsdba, a Python library for bias adjustment and statistical downscaling of climate series on xarray. Use when quantile-mapping model output to observations, or porting code that used `xclim.sdba`.
license: CC0-1.0
metadata:
  package: pypi:xsdba
  version: "0.9.0"
  checked: "2026-12-23"
  example: ran
---

This package replaces `xclim.sdba`, which xclim no longer contains. Adjustment classes sit at the top level and follow train then adjust. Give `ref` and `hist` the same period and calendar; `noleap` keeps day-of-year groups even. Use `kind="+"` for temperature and `kind="*"` for precipitation.

The diagnostics in `xsdba.properties` and `xsdba.measures` need xclim. Install `xsdba[xclim]` and import them explicitly, or the import fails. Version 0.9.0 split the `extras` option into `dotc`, `optimization` and `xclim`; `xsdba[all]` adds `sbck` to those three, which needs the Eigen 3 system library. In 0.8.0 many `op` arguments in `xsdba.properties` became `statistic` or `condition`, following xclim 1.0. The 0.7.0 release changed the `ExtremeValues` defaults to `frac=0.7` and `power=3`.

```python
# pip install "xsdba[xclim]"
import xsdba
from xsdba import measures, properties

# ref, hist, sim: daily DataArrays with a units attribute, noleap calendar
group = xsdba.Grouper("time.dayofyear", window=31)
QDM = xsdba.QuantileDeltaMapping.train(ref, hist, nquantiles=50, kind="+", group=group)
scen = QDM.adjust(sim, interp="linear")
print(measures.bias(properties.mean(hist), properties.mean(ref)))   # sim, ref
```

Docs: https://xsdba.readthedocs.io/en/stable/
