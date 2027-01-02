---
name: foehn
description: foehn, a Python package, command line and MCP server for MeteoSwiss open data. Use when loading Swiss station records, climate grids, ICON forecasts or radar, or giving an agent Swiss weather tools.
license: CC0-1.0
metadata:
  package: pypi:foehn
  version: "0.5.1"
  checked: "2026-12-23"
  example: ran
---

No login is needed. `load()` returns a Polars DataFrame, one row per time step, with MeteoSwiss column codes such as `tre200d0`; `foehn.parameters("smn")` explains them and `foehn.stations("smn")` lists station codes. With no `time_slice`, station data runs from 1 January of this year to yesterday, so pass `time_slice="historical"` for everything before it (Bern starts in 1864). The year and date filters trim rows only after a whole file has been downloaded.

Grids need the extra `foehn[grids]` and `open_dataset(..., match=...)`. Forecast files disappear after about a day and radar files after two weeks.

For the MCP server, install `foehn[mcp]` and run `foehn mcp`. Its tools include `load_data`, `describe_data`, `get_stations`, `get_parameters`, `get_points` and `describe_grid`. `load_data` returns 50 rows a call unless you raise `limit`, which stops at 500, and it does not say when rows were cut.

```python
# pip install foehn
import foehn
print(foehn.list_datasets())
df = foehn.load("smn", station="BER", frequency="d")     # Bern, daily, this year
codes = foehn.parameters("smn")
print(df.select("reference_timestamp", "tre200d0").tail(3))
```

Docs: https://kayhendriksen.github.io/foehn/
