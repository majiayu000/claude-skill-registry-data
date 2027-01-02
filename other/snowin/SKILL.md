---
name: snowin
description: SnowIn, a Python package that turns repeat-pass radar phase into dry-snow water equivalent change. Use when estimating snow accumulation from NISAR or other InSAR pairs with xarray.
license: CC0-1.0
metadata:
  package: pypi:snowin
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install snowin` (Python 3.12 or newer), or `"snowin[all]"` to read NISAR GUNW files and compute terrain incidence angles.

```python
import math
import xarray as xr
from snowin import compute_leinss_dswe

phase = xr.DataArray([1.2, 0.4], dims="x",
    attrs={"units": "rad", "phase_difference_definition": "reference_minus_secondary"})
incidence = xr.DataArray([math.radians(35)] * 2, dims="x",
    attrs={"units": "rad", "incidence_angle_reference": "local"})
dswe = compute_leinss_dswe(phase, incidence, wavelength_m=0.2384)   # metres
```

The attributes are required: missing units or a missing phase definition raises an error. Phase is reference minus secondary, so a positive value means snow gain. If yours is secondary minus reference, flip the sign first, because the package refuses that definition.

Results are changes between two dates in dry snow only. Absolute snow water equivalent and wet snow are out of scope. Remove atmospheric delay with `apply_phase_corrections()` and tie the phase to a known point with `reference_phase()` first, and mask low coherence yourself. `add_gunw_incidence()` sets only layover, shadow and grazing pixels to NaN. `accumulate_dswe()` sums consecutive pairs.

Read NISAR files with `snowin.io.open_gunw()`. For incidence angles use the NISAR DEM, whose heights refer to the ellipsoid. Downloading NISAR data needs a free NASA Earthdata login.

Docs: https://github.com/snowin-org/snowin/tree/main/docs
