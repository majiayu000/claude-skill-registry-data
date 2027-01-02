---
name: ede
description: EDE, an R package that estimates extinction dates from sighting records. Use when inferring when a species died out, or the chance it survives, from dated sightings, uncertain records or surveys.
license: CC0-1.0
metadata:
  package: cran:EDE
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Reach for EDE when you want several published estimators on the same record. `ede_compare()` runs twelve and returns estimates, limits and notes side by side; read `interval_type`, since most give a one-sided upper bound.

Everything starts from `sighting_data()`: time in the first column and number of sightings in the second. The earliest time is taken as the start of observation, so add a row with a count of 0 if monitoring began before the first sighting. Some methods count every sighting and others only distinct years.

`test_year` is the year you are assessing from. An `NA` limit with a note means the test never became significant before that year. For records of doubtful quality combined with surveys, `thompson2017()` implements the model behind the IUCN Red List tool.

```r
install.packages("EDE")
library(EDE)
sd <- sighting_data(data.frame(year = c(1900, 1905, 1911, 1918, 1920, 1928, 1936),
                               n    = c(4, 2, 3, 1, 2, 1, 1)))
ole(sd)                               # optimal linear estimation
ede_compare(sd, test_year = 2000)
```

Docs: https://github.com/rodrigosqrt3/EDE
