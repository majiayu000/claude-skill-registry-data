---
name: galah
description: galah, an R package that queries GBIF and the national living atlases with dplyr verbs. Use when counting or downloading species records from the Atlas of Living Australia, NBN, GBIF or another atlas in R.
license: CC0-1.0
metadata:
  package: cran:galah
  version: "2.4-1"
  checked: "2026-12-23"
  example: ran
---

Build a query with `galah_call()`, dplyr verbs and `collect()`. The verbs replace the older `galah_filter()` and `galah_select()` style. `identify()` takes the taxon name. Pick the atlas with `galah_config(atlas = )` or for one query with `galah_call(from = )`.

Version 2.4.0 moved GBIF queries to Catalogue of Life names, so GBIF taxon keys are now text such as `"4CGXQ"`. France and Sweden are no longer valid atlases. Reach Swedish data through GBIF. `show_all(atlases)` lists the ten that work.

Counts from the Australian atlas need no login, and record downloads need an email registered with the atlas. With `atlas = "GBIF"` even `count()` stops unless you supply `email`, `username`, `password` and `download_reason_id`, through `galah_config()` or `authenticate()` in the pipe.

```r
install.packages("galah")
library(galah)
galah_config(atlas = "Australia")
galah_call() |>
  identify("Eolophus roseicapilla") |>
  filter(year >= 2020) |>
  count() |>
  collect()
```

Docs: https://galah.ala.org.au/R/
