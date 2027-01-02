---
name: occumb
description: occumb, an R package for site occupancy models of eDNA metabarcoding read counts. Use when estimating species detection and occupancy from replicated sequence reads, or when occumb is slow and NIMBLE could replace JAGS.
license: CC0-1.0
metadata:
  package: cran:occumb
  version: "1.3.0"
  checked: "2026-12-23"
  example: ran
---

Input is a species x sites x replicates array of sequence read counts. Covariates go in as separate lists for species, sites and replicates. The `_shared` formulas hold effects common to all species, and species covariates belong only there.

Since 1.3.0 `occumb(engine = "NIMBLE")` is available and its authors recommend it for speed; they report better sampling per hour and note it may need a longer burn-in. Install `nimble` yourself. JAGS stays the default engine and must be installed on the system either way, because the package depends on jagsUI.

A full fit with default settings can take about an hour, so test with short chains. Read results with `get_post_summary()` or `get_post_samples()`.

```r
install.packages("occumb")            # after installing JAGS
library(occumb)
d <- occumbData(y = array(sample.int(200, 24), dim = c(2, 4, 3)),
                spec_cov = list(mismatch = rnorm(2)),
                site_cov = list(riverbank = factor(c("a", "b", "a", "b"))))
fit <- occumb(formula_psi = ~ riverbank, formula_phi_shared = ~ mismatch, data = d,
              n.chains = 2, n.burnin = 200, n.thin = 1, n.iter = 400)
get_post_summary(fit, "psi")
```

Docs: https://fukayak.github.io/occumb/
