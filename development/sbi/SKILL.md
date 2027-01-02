---
name: sbi
description: sbi 0.28, simulation-based inference with neural networks in PyTorch. Use when you have a simulator and no likelihood and want NPE, NLE or NRE posteriors, or port sbi code that uses SNPE or density_estimator strings.
license: CC0-1.0
metadata:
  package: pypi:sbi
  version: "0.28.1"
  checked: "2026-12-23"
  example: ran
---

The classes are `NPE`, `NLE`, `NRE`, `FMPE`, `NPSE` and `Simformer`; the `SNPE`-style aliases were removed in 0.28.0. Choose a network with a config object from `sbi.neural_nets`, such as `MAFConfig` or `NSFConfig`. Strings like `"maf"` still work with a warning and go away in 0.30.

Defaults moved in 0.28.0 and again in 0.28.1, so results differ from older runs. Since 0.28.1 the zuko NSF has three transforms (`num_transforms=5` restores the old count), and variational inference trains an NSF (`q="maf"` restores the old flow). `simulate_from_theta` runs a simulator in parallel when you set `num_workers`; the default is one. Trainers and posteriors have `save()` and `load()`. Set `TQDM_DISABLE=1` to silence progress output. It needs Python 3.11 and torch 2.5 or newer.

```python
import torch
from sbi.inference import NPE, simulate_from_theta
from sbi.neural_nets import MAFConfig
from sbi.utils import BoxUniform
prior = BoxUniform(low=torch.zeros(2), high=torch.ones(2))
theta = prior.sample((1000,))
x = simulate_from_theta(lambda t: t + 0.1 * torch.randn_like(t), theta)
trainer = NPE(prior=prior, density_estimator=MAFConfig(num_transforms=3))
trainer.append_simulations(theta, x).train(max_num_epochs=20)
posterior = trainer.build_posterior()
draws = posterior.sample((500,), x=torch.tensor([[0.4, 0.6]]))
```

Install with `pip install sbi`.

Docs: https://sbi.readthedocs.io/en/stable/
