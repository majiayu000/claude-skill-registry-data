---
name: sits
description: sits, an R package that classifies satellite image time series on data cubes. Use when mapping land cover or land use from Sentinel, Landsat or MODIS series, or porting sits 1.x code.
license: CC0-1.0
metadata:
  package: cran:sits
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

2.0.0 removed `sits_filters()`, the Whittaker and Savitzky-Golay filters, and `sits_impute()`. The imputation functions `impute_linear()`, `impute_mean()`, `impute_median()` and `impute_mean_window()` remain. Sentinel-1 on Copernicus Data Space is now collection `SENTINEL-1-GRD` under source `CDSE`; the `CDSE-OS` source is gone. `sits_merge()` now needs regular cubes, so run `sits_regularize()` first; two HLS cubes are the one exception. `sits_smooth()` uses `torch` when it can and falls back to C++, and the environment variable `SITS_FORCE_CPU=TRUE` keeps every step off the GPU. Brazil Data Cube access needs `BDC_ACCESS_KEY` from 4 January 2027.

New in 2.0.0: `sits_pre_train()` and `sits_encode()` for embeddings, and AlphaEarth as a source. The chain below runs without `torch`; deep models such as `sits_tempcnn()` need it.

```r
library(sits)
model <- sits_train(samples_modis_ndvi, sits_rfor())
cube  <- sits_cube(source = "BDC", collection = "MOD13Q1-6.1",
                   data_dir = system.file("extdata/raster/mod13q1", package = "sits"))
out    <- tempdir()
probs  <- sits_classify(cube, model, output_dir = out, memsize = 4, multicores = 1)
smooth <- sits_smooth(probs, output_dir = out, memsize = 4, multicores = 1)
map    <- sits_label_classification(smooth, output_dir = out, memsize = 4, multicores = 1)
plot(map)
```

Docs: https://e-sensing.github.io/sitsbook/
