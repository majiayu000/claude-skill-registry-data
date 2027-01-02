---
name: u-cast
description: U-Cast, a probabilistic 1.5 degree global weather model with checkpoints and training code. Use when you need a cheap ensemble baseline to run or retrain on WeatherBench 2 data.
license: CC0-1.0
metadata:
  package: github:Rose-STL-Lab/u-cast
  version: "0.1.0"
  checked: "2026-12-23"
  example: read
---

U-Cast makes 15-day ensemble forecasts in 12-hour steps. Its resolution suits research and scoring against WeatherBench 2 better than local forecasting. Each checkpoint is 7 GB and inference uses about 12 GB of GPU memory.

```bash
git clone https://github.com/Rose-STL-Lab/u-cast && cd u-cast
pip install -e . gcsfs
python run_inference_standalone.py \
    --config-path configs/config_inference.yaml \
    --ckpt-path hf:salv47/u-cast/ucast.ckpt \
    --data-dir gs://weatherbench2/datasets/era5 \
    --ic-start-dates 2020-01-01 \
    --ensemble-size 5 --score --output-path forecasts.nc
```

Pass `--config-path` as shown: the script's default, `configs/config.yaml`, is missing from the repository, and it looks for the file only after downloading the checkpoint. Forecasts reach disk only with `--output-path`. Training data runs to 2019 and the authors recommend scoring on 2020, which was also their validation year.

To retrain, run `run.py --config-name config_det` for the deterministic stage, then `config_prob` starting from that checkpoint. Set `logger.wandb.mode=disabled` to keep logs local.

Docs: https://github.com/Rose-STL-Lab/u-cast
