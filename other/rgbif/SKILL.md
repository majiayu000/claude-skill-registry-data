---
name: rgbif
description: rgbif, the R client for GBIF species occurrences and names. Use when matching taxon names, searching or downloading GBIF records from R, or when old code passes numeric GBIF taxon keys.
license: CC0-1.0
metadata:
  package: cran:rgbif
  version: "3.9.0"
  checked: "2026-12-23"
  example: ran
---

Since 3.9.0 (October 2026) `name_backbone()`, `name_backbone_checklist()`, `occ_search()`, `occ_download()` and the map functions use the Catalogue of Life extended release (COL) by default. Taxon keys are now text such as `"4CGXQ"`, so store them as character. A numeric key still works: rgbif warns and switches that query to the old GBIF Backbone. The same key stored as text, `"5219426"`, finds 0 records. Convert old keys with `gbif_to_col()`.

The taxon key columns in `occ_search()$data` remain numeric Backbone keys. Read COL keys and names from `$classifications$COL`, which has one row per record.

`name_lookup()`, `name_suggest()` and `name_usage()` are deprecated. rgbif points to the `rcol` package for these, which is not on CRAN. `occ_search()` needs no account and returns 500 records unless you raise `limit`; `$meta$count` gives the total. `occ_download()` needs a free GBIF login and gives a citable DOI, so use it for anything you publish.

```r
install.packages("rgbif")
library(rgbif)
key <- name_backbone("Panthera onca")$usageKey   # "4CGXQ"
r <- occ_search(taxonKey = key, country = "BR", hasCoordinate = TRUE, limit = 5)
r$data
r$classifications$COL                            # COL names and keys
gbif_to_col(5219426)$usage$key                   # old key to COL key
```

Docs: https://docs.ropensci.org/rgbif/articles/col_migration_guide.html
