---
name: mizer
description: mizer, an R package for size-spectrum models of fish communities. Use when building, calibrating or projecting a multispecies size-spectrum model, or when older mizer code breaks or gives new numbers.
license: CC0-1.0
metadata:
  package: cran:mizer
  version: "3.4.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("mizer")`.

```r
library(mizer)
params <- newMultispeciesParams(NS_species_params, NS_interaction)
params <- tuneSteadyState(params)
isSteady(params)
sim <- project(params, t_max = 5, effort = 0)
getBiomass(sim)
plotSpectra(sim)
```

Since 3.4 `MizerParams` and `MizerSim` are S3 lists. `params@w` still works; test the class with `inherits(params, "MizerParams")`, because `isS4()` is now `FALSE` and `slot()` and `validObject()` fail. Saved S4 models upgrade when read.

Since 3.3 the steady-state finders are `tuneSteadyState()` and `projectUntilSettled()`, which replace `steady()` and `projectToSteady()`. `setParams()` now stops on arguments it does not use, such as `kappa`; set those through `resource_params(params)`. Put `yield_observed` in `gear_params()`. Change species values with `species_params(params)$x <-`, since writing into the slot is undone at the next recalculation. Get size-range totals from `getBiomass()` or `getN()` instead of summing `n * w * dw` by hand.

The project ships fuller skills: https://github.com/sizespectrum/mizer/tree/HEAD/inst/skills

Docs: https://sizespectrum.org/mizer/
