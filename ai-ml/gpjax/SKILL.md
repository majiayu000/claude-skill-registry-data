---
name: gpjax
description: GPJax, Gaussian processes in JAX. Use when writing GP regression, sparse or multi-output GPs in JAX, modelling gridded xarray data, or porting GPJax code written before 1.0.
license: CC0-1.0
metadata:
  package: pypi:gpjax
  version: "1.5.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install gpjax` on Python 3.12 or later. Since 1.0.0 a prior times a likelihood is a joint model. Fit that, condition it on data, then call the posterior.

```python
import jax; jax.config.update("jax_enable_x64", True)
import jax.numpy as jnp, jax.random as jr, gpjax as gpx

x = jnp.linspace(0, 5, 60)[:, None]
D = gpx.Dataset(X=x, y=jnp.sin(x) + 0.1 * jr.normal(jr.key(0), x.shape))
prior = gpx.gps.Prior(mean_function=gpx.mean_functions.Zero(), kernel=gpx.kernels.Matern32())
model = prior * gpx.likelihoods.Gaussian()
model, history = gpx.fit_scipy(
    model=model, objective=lambda m, d: -gpx.objectives.conjugate_mll(m, d), train_data=D)
latent = model.condition(D)(jnp.array([[2.5], [6.0]]))
predictive = model.likelihood(latent)
print(predictive.mean, predictive.variance)
```

Likelihoods no longer take `num_datapoints`. Models are Equinox modules; read a constrained parameter with `gpx.parameters.val(model.prior.kernel.lengthscale)`. `ConjugatePosterior` is now `ConjugateModel`, and variational families take `model=` where they took `posterior=`. Since 1.3.0 every multi-output prediction is ordered output by output, so reshape with `.reshape(P, N).T`.

`gpjax.xarray` (install `gpjax[xarray]`) turns a gridded dataset into training data and maps predictions back. Migration notes: https://gpjax.quantclimate.com/migration.html

Docs: https://gpjax.quantclimate.com/
