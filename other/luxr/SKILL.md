---
name: luxr
description: luxR, underwater light spectra and animal colour vision in R. Use when estimating light, PAR or lux at depth for a water type, or testing whether a fish can tell two colours apart underwater.
license: CC0-1.0
metadata:
  package: cran:luxR
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Carry spectra as `lux_spectrum` objects, which keep their wavelengths and units. This takes surface light down through Jerlov type II water.

```r
library(luxR)
surface <- convert_unit(from_naples("0m"), "W/m2/nm")[350, 700]
Kd <- jerlov_Kd("II", surface$lambda)
depths <- propagate_spectrum(surface, Kd, from = 0, to = c(0, 5, 10, 20))
sapply(depths, par_irradiance)       # 456, 261, 172, 85 umol photons per m2 per s
irradiance2lux(depths[["10"]])
```

Crop to 350 to 700 nm first, since the bundled Jerlov table stops there. The result is a list named by depth. `jerlov_types` lists the water types. With your own light readings at two depths, `fit_Kd(x0, 0, x10, 10)` estimates attenuation.

`colour_jnd()` compares two colours for a named species in just-noticeable differences; pass `band = c(350, 700)`. In `par_irradiance()`, bare numbers with `photonic = TRUE` are taken as raw photons, a factor of about 6e17 from micromoles. `irradiance2lux()` does the same unless you pass `molar_unit = "umol"`.

The light model is Beer-Lambert attenuation and leaves out scattering. The authors mark the distance and contrast functions as unvalidated. Version 0.2.0 removed `ft2m` and `n2W_spec_irradiance`.

Docs: https://johnkirwan.github.io/luxR/
