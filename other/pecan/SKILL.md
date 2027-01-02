---
name: pecan
description: PEcAn, an R workflow that runs ecosystem models such as SIPNET and ED2 with parameter and input ensembles. Use when you run those models from pecan.xml, analyse uncertainty or assimilate data.
license: CC0-1.0
metadata:
  package: github:PecanProject/pecan
  version: "1.10.0"
  checked: "2026-12-23"
  example: read
---

PEcAn is about fifty R packages driven by one settings file, `pecan.xml`. Install from R-universe with CRAN listed as well; the PEcAn repository alone lacks most of the CRAN dependencies. `PEcAn.all` brings no model packages, so add the one for your model, such as `PEcAn.SIPNET` or `PEcAn.ED2`; the model binary is a separate download. R-universe serves the development build (1.10.0.9000 on this date), so check out tag `v1.10.0` or use the Docker image `pecan/base:1.10.0` for the release. Some packages, such as `PEcAn.data.land`, carry the NCSA licence in place of BSD-3-Clause.

Set `settings$database <- NULL` to run without the BETYdb database. Since 1.10.0 the `met2model.*` functions write no `.nc.var` lists; take variable names from the netCDF file, or call `PEcAn.utils::nc_write_varfiles(nc_dir)`. The 1.10.0 changelog names this function `nc_write_vars()`, which the package does not export. `download.ERA5_cds` now goes through the R package ecmwfr.

```r
options(repos = c(pecanproject = "https://pecanproject.r-universe.dev",
                  CRAN = "https://cloud.r-project.org"))
install.packages(c("PEcAn.all", "PEcAn.SIPNET"))
library(PEcAn.all)
settings <- PEcAn.settings::read.settings("pecan.xml")
settings <- PEcAn.settings::prepare.settings(settings)
dir.create(settings$outdir, recursive = TRUE, showWarnings = FALSE)
settings$database <- NULL
settings <- PEcAn.workflow::runModule.run.write.configs(settings)
PEcAn.workflow::runModule_start_model_runs(settings)
```

A worked `pecan.xml` is in `documentation/tutorials/Demo_1_Basic_Run` of the repository.

Docs: https://pecanproject.github.io/pecan-documentation/develop/r-universe.html
