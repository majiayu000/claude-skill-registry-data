---
name: estar
description: estar, an R package of ecological stability metrics. Use when measuring resistance, recovery or invariability of a disturbed time series, or resilience and reactivity from a community interaction matrix.
license: CC0-1.0
metadata:
  package: cran:estar
  version: "2.0-0"
  checked: "2026-12-23"
  example: ran
---

Recompute any `asympt_resil()` value made with 1.x. Those versions treated the interaction matrix as symmetric and gave a wrong eigenvalue for real food webs; 2.0-0 fixes it.

Install with `install.packages(c("estar", "hesim"))`. `max_amp()` needs hesim, which estar only suggests.

```r
library(estar)
B <- matrix(c(0.6, -0.3, 0.1,
              0.4,  0.5, 0.0,
              0.0,  0.2, 0.7), 3, byrow = TRUE)
asympt_resil(B)   # -log(modulus of the dominant eigenvalue)
reactivity(B)
init_resil(B)
stoch_var(B)
```

`B` is the discrete-time matrix from a MARSS model on log abundances; `extractB()` takes it from a fit. If its dominant eigenvalue has modulus 1 or more, `asympt_resil()` warns and returns `NA`, so check for missing values when mapping over many matrices.

The time-series functions, such as `resistance()` and `recovery_rate()`, work without a matrix. They need `type = "functional"` or `"compositional"` and a baseline, given by `b = "input"` or `b = "d"`.

Docs: https://github.com/ludmillafigueiredo/estar
