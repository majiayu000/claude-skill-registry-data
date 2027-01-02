---
name: healda
description: HealDA, NVIDIA's neural data assimilation from raw weather observations to a global analysis. Use when making a 0.25 degree analysis without a numerical first guess, or training on NNJA observations.
license: CC0-1.0
metadata:
  package: github:NVlabs/HealDA
  version: "0.2.0"
  checked: "2026-12-23"
  example: read
---

HealDA v2 reads 48 hours of NNJA observations (PrepBUFR, GPS-RO, satellite winds, radiances) and returns a 721 x 1440 analysis. For a few analyses, call it through Earth2Studio, which downloads and decodes the observations. It needs CUDA, about 36 GB of GPU memory and 40 GB of host memory.

```python
# uv pip install "earth2studio[data,da-healda-v2] @ git+https://github.com/NVIDIA/earth2studio.git"
import numpy as np
from earth2studio.data import fetch_dataframes
from earth2studio.models.da import HealDAv2

package = HealDAv2.load_default_package()
model = HealDAv2.load_model(package, checkpoint_name="healda_v2_muon.checkpoint").to("cuda:0")
requests = list(zip(model.default_sources(), model.input_coords()))   # prepbufr, gpsro, satwnd, sensors
frames = fetch_dataframes(requests, np.array(["2026-01-15T00:00"], dtype="datetime64[ns]"))
analysis = model(*frames)        # xarray.DataArray
```

Install with `uv`, as plain `pip` cannot find `healda` or `earth2grid`, which are not on PyPI. Use `healda_v2_muon.checkpoint` from `nvidia/healda-v2`; `healda_v2.checkpoint` is the earlier, weaker training. Include the satellite radiances: for one analysis the project's example reports z500 error of 28.6 m²/s² with them and 68.4 without, for a 21 GB download against 2.25 GB.

For repeated runs `uv pip install "healda @ git+https://github.com/NVlabs/HealDA@0.2.0"`, build the archive with `scripts/etl/`, and run `healda-inference-local`. `sst` is NaN over land from 0.2.0. Code is Apache-2.0; the weights are OpenMDW-1.1.

Docs: https://nvlabs.github.io/HealDA/
