---
name: taxify
description: taxify, an R package that matches species names offline to Catalogue of Life, GBIF, WFO, WoRMS and others. Use when cleaning long name lists, resolving synonyms, or joining traits by accepted name.
license: CC0-1.0
metadata:
  package: cran:taxify
  version: "0.7.1"
  checked: "2026-12-23"
  example: ran
---

Reach for taxify over taxize or rgbif for long lists: names are matched against files on disk, so there are no rate limits. Once per session `taxify()` replaces an installed backbone with the latest release, so results can change between runs; set `options(taxify.offline = TRUE)` or `taxify_pin()` to keep the same data.

Run `install_backbones()` once; it fetches Catalogue of Life, GBIF and ITIS, about 1.1 GB. Name others explicitly, for example `install_backbones("worms")`. In a non-interactive script `taxify()` stops if a backbone is missing.

Without `backbone` it tries every installed one in a fixed order, so a plant list can mix sources. Pass a vector such as `c("wfo", "col")` to fix the chain, or `mode = "wide"` to compare them. Fuzzy matching is on by default. Check `inspect()` before trusting `accepted_name`, record versions with `taxify_lock()`, and print sources with `cite()`.

```r
install.packages("taxify")
library(taxify)
options(taxify.data_dir = taxify_example_data())   # small demo set; omit after install_backbones()
res <- taxify(c("Quercus robur", "Quercus robus", "Pinus sylvestris"))
res[, c("input_name", "accepted_name", "match_type", "backbone")]
inspect(res)
```

Docs: https://gillescolling.com/taxify/
