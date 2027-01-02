---
name: fme
description: fme, Ai2's package for the ACE climate emulators. Use when training, evaluating or running ACE, Samudra, SamudrACE or FloeNet checkpoints, or updating a 2025 YAML configuration.
license: CC0-1.0
metadata:
  package: pypi:fme
  version: "2026.12.0"
  checked: "2026-12-23"
  example: ran
---

Pin torch below 2.16. A plain install picks 2.16, and `import fme` then fails with `module 'torch.jit' has no attribute 'script'`. Everything runs from a YAML file, so validate it first:

```bash
pip install fme "torch<2.16"
python -m fme.ace.validate_config run.yaml --config_type inference   # or train, evaluator
python -m fme.ace.inference run.yaml
torchrun --nproc_per_node 4 -m fme.ace.inference run.yaml            # splits initial conditions
```

Training files from 2025 need these edits:

- `inference:` is a list, and `validation:` replaces `validation_loader` and `validation_aggregator`.
- Set the rollout length with `stepper_training.n_forward_steps`.
- Metrics are named entries with `enabled` and `strict`, in place of boolean flags.
- `engine: netcdf4`; `h5netcdf` is gone.

In `data_writer`, list outputs under `files:` and set `save_prediction_files` and `save_monthly_files` to false, since both now warn. Inference uses averaged (EMA) weights when `ckpt.tar` holds them; `use_ema_if_available: false` restores the old result. Checkpoints with `conserve_dry_air=True` give different rollouts from 2026.8.1 on. Set `seed` for repeatable ensembles.

Docs: https://ai2-climate-emulator.readthedocs.io/en/latest/
