---
name: biomes
description: biomes, an R package that assigns occurrence points to biomes under 31 published global schemes. Use when classifying species records by biome, or when choosing which biome map suits a dataset.
license: CC0-1.0
metadata:
  package: cran:biomes
  version: "0.9.5"
  checked: "2026-12-23"
  example: ran
---

The package reads one 31-layer global raster at 10 km (36 MB), downloaded on first use. An interactive session asks to keep it; a script stores it in the temporary folder and downloads it again in every session until you have agreed once. The data suit continental to global questions; 10 km is too coarse for work inside one country.

`biomes_rank()` scores all schemes for your records and stores the winner in the `best_scheme` attribute. The winner can be a land-use scheme with classes such as villages and cropland, so set `definition` (for example `"vegetation"` or `"climate"`) when you mean natural biomes. Then classify with `biomes_classify()` and count with `biomes_tab()`. Points off the map come back as `no_biome`.

Version 0.9.5 replaced the example data `biomes_example` with `bombacoideae_occurrences` and removed the `scaling` argument of `biomes_rank()`. Cite the scheme you used as well as the package.

```r
install.packages("biomes")
library(biomes)
data("bombacoideae_occurrences")      # decimalLongitude, decimalLatitude
r   <- biomes_rank(bombacoideae_occurrences, definition = "vegetation", verbose = FALSE)
cls <- biomes_classify(bombacoideae_occurrences, scheme = attr(r, "best_scheme"))
head(biomes_tab(cls))
```

Docs: https://azizka.github.io/biomes/
