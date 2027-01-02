---
name: adelm
description: ADELM, a differentiable land surface model of water, energy and carbon in PyTorch. Use when learning ecohydrological parameters from flux or runoff data by gradient descent, at sites or on a grid.
license: CC0-1.0
metadata:
  package: github:hydroshub/adelm
  version: "1.0-rc.1"
  checked: "2026-12-23"
  example: read
---

ADELM is a repository of scripts and has no pip package. It is a release candidate and supplies no input data.

```bash
git clone https://github.com/hydroshub/adelm && cd adelm
conda env create -f gpu_environment.yml && conda activate adelm_gpu
cp config.yaml my_site.yaml        # annotated template: set data paths and mappings
python scripts/site_simulation.py --config my_site.yaml
python scripts/site_learning.py --config my_site.yaml
python scripts/grid_simulation.py --config my_site.yaml
```

The environment file installs PyTorch for CUDA 12.1. For a CPU machine install the CPU wheels and set `device_id: cpu` under `model`.

One YAML file controls everything. `data.mapping.drivers` links your NetCDF variables to ADELM names such as `ta_degC`, `pr_mmday`, `swdown_Wm2` and `vpd_kPa`, with an optional factor and offset, as in `[air_temperature, 1.0, -273.15]`. Precipitation is in mm/day.

Each parameter takes a `source`: `fixed`, `pft_based` (needs cover fractions), `nn_global` (one learned value) or `nn_feature_based` (learned from site attributes). The learned kinds need `bounds`. A file in `examples/` can `inherit:` a base file. Water potentials are negative throughout.

Docs: https://adelm.org/
