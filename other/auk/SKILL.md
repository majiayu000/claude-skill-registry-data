---
name: auk
description: auk, the R package that filters the eBird Basic Dataset text files. Use when extracting species, dates or regions from an eBird download, or building presence-absence data from complete checklists.
license: CC0-1.0
metadata:
  package: cran:auk
  version: "0.10.0"
  checked: "2026-12-23"
  example: ran
---

auk works on eBird Basic Dataset files you have already requested from eBird and downloaded. For recent sightings through the API use `rebird`. `auk_filter()` runs AWK, so Windows needs Cygwin.

Version 0.10.0 uses the 2026 eBird taxonomy. Species filters check names against it, so pair it with a dataset downloaded after 27 November 2026, or pass `taxonomy_version` to `auk_species()` for an older file.

`auk_unique()` merges shared checklists and now adds an `effort_disagreement` column, which is `TRUE` where group members reported different duration, distance or completeness. Protocol differences go unflagged in current files, because the default looks for a `protocol_type` column that eBird now calls `protocol_name`. To check them, read with `read_ebd(unique = FALSE)` and name the columns in `effort_cols`. `auk_rollup()` in this version drops domestic forms such as feral pigeons. To build absences, filter the sampling file alongside the observations and keep `auk_complete()`.

```r
install.packages("auk")
library(auk)
obs <- system.file("extdata/zerofill-ex_ebd.txt", package = "auk")
smp <- system.file("extdata/zerofill-ex_sampling.txt", package = "auk")
f <- auk_ebd(obs, file_sampling = smp) |>
  auk_species("Collared Kingfisher") |>
  auk_time(c("06:00", "10:00")) |>
  auk_complete()
f <- auk_filter(f, file = "obs.txt", file_sampling = "smp.txt", overwrite = TRUE)
zf <- auk_zerofill(f, collapse = TRUE)   # species_observed is TRUE or FALSE
```

Docs: https://cornelllabofornithology.github.io/auk/
