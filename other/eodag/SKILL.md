---
name: eodag
description: EODAG, a Python library and command line that searches and downloads satellite products from many providers through one interface. Use when finding Sentinel or Landsat scenes, or porting EODAG 2.x or 3.x code.
license: CC0-1.0
metadata:
  package: pypi:eodag
  version: "4.12.1"
  checked: "2026-12-23"
  example: read
---

Since 4.0 the product type is `collection`: `search(collection="S2_MSI_L2A")`. Leaving it out, or passing `productType`, fails validation, which by default gives you an empty result and a logged error. Search filters and results use STAC names, so write `**{"eo:cloud_cover": 20}` (a maximum) and read `product.properties["eo:cloud_cover"]`, `["start_datetime"]` and `["id"]`.

By default `search()` returns 20 results and hides provider errors; pass `raise_errors=True` while testing and `search_all()` for every page. `len(results)` is what was returned, and `count=True` fills `results.number_matched`. Name a `provider` for repeatable results, since the default depends on priority. Several providers, such as `cop_dataspace`, search without a login; downloads need that provider's credentials in `~/.config/eodag/eodag.yml` or environment variables.

```python
# pip install eodag
from eodag import EODataAccessGateway
dag = EODataAccessGateway()
results = dag.search(
    provider="cop_dataspace", collection="S2_MSI_L2A",
    geom=[1, 43.5, 1.5, 44],                    # lonmin, latmin, lonmax, latmax
    start="2024-07-01", end="2024-07-10",
    count=True, raise_errors=True, **{"eo:cloud_cover": 20},
)
print(results.number_matched, [p.properties["id"] for p in results])
path = dag.download(results[0], output_dir="/abs/path/data")   # needs credentials
```

Docs: https://eodag.readthedocs.io
