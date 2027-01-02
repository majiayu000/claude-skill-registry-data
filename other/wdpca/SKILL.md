---
name: wdpca
description: WDPCA, the world database of protected and conserved areas. Use when fetching protected area boundaries or attributes, or fixing code written for the WDPA or API v3.
license: CC0-1.0
metadata:
  package: url:https://www.protectedplanet.net/en/thematic-areas/wdpa
  version: "monthly"
  checked: "2026-12-23"
  example: read
---

The WDPA and the WD-OECM became one database, the WDPCA, on 1 November 2025. Protected areas and other conserved areas (OECMs) now share a table, so filter on `site_type` or `is_oecm` before you compare with older protected area totals.

```sh
curl -H "Authorization: Bearer $PP_TOKEN" \
  "https://api.protectedplanet.net/v4/protected_areas/search?country=GBR&marine=true&with_geometry=true&per_page=50"
```

Use API v4; v3 was due to be taken down on 1 May 2026. Every call needs a free token from the request form. A search needs at least one filter, returns at most 50 sites a page, and leaves out geometry unless you ask for it.

Version 4 renamed fields: the identifiers are `site_id` and `site_pid`, where the second marks parcels of one site. Count sites by `site_id`, because a site can have several parcels.

The website offers the full database as a new release each month. Commercial use and any redistribution, including inside derived data, need written permission from UNEP-WCMC. Cite the month and year of the release.

Docs: https://api.protectedplanet.net/documentation
