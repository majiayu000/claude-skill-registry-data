---
name: rws
description: "Rijkswaterstaat open data (rws_* tools): water levels, discharge, temperature, waves and wind per measuring location (now, series, forecasts, tide); registered road accidents (BRON 2022-2024: counts and lists); A and N roads (managers, km posts, speed limits); Rijkswaterstaat bridges, tunnels, viaducts, locks; waterway bridges, locks and berths with operating hours and closures (Notices to Skippers). Use whenever the user asks about water, accidents, roads, bridges, locks or waterways in the Netherlands, even when Rijkswaterstaat isn't named (\"waterstand Lobith\", \"verwachting waterstand Rotterdam\", \"dodelijke ongelukken 2024 per provincie\", \"maximumsnelheid A2 km 45\", \"wie beheert de A12\", \"bedieningstijden Erasmusbrug\", \"welke sluizen zijn gestremd op de Maas\"). Older accident years come from yearly downloads explained here."
---

# Rijkswaterstaat (rws)

Source: Rijkswaterstaat. Water from WaterWebservices DD-API 2.0 (`ddapi20-waterwebservices.rijkswaterstaat.nl`), road
accidents from BRON (Bestand geRegistreerde Ongevallen in Nederland) through its WFS on `geo.rijkswaterstaat.nl`;
roads (Nationaal Wegenbestand, maximum speeds) and assets (DISK) from the GDR ArcGIS services on the same host;
waterways from FIS (`vaarweginformatie.nl` dataservice 1.4) and the Notices to Skippers on the same site.
Public, no key.

Never quote water levels or accident figures from memory: query them and cite the location code or the WFS filter.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** use this source's raw passthrough tool (named below), if the server
   offers it (`RAW_TOOLS` can switch it off).
3. **No tools, or a tool keeps failing** on an upstream error that other input doesn't fix: say so, then query the
   public API yourself with what you have (a web fetch tool, `curl`). "Direct API fallback" at the end of this
   skill lists endpoints and ready-to-run requests. Keep requests small (a row limit, only the fields you need,
   filters), respect the rate limits, and cite the URL you used.
4. Never answer from memory. Always give the source (id or link) so the user can check it. Neither the tool
   nor the model can guarantee the data: for a decision that matters, the user should check the source itself.

Connect the server:
- Claude Code: `/plugin marketplace add j3lte/dutch-data`, then `/plugin install dutch-data@dutch-data`
- Other MCP clients (Claude Desktop, Cursor, Codex, Gemini CLI, …): `bunx --bun @j3lte/dutch-data mcp`
  (or `npx -y @j3lte/dutch-data mcp`)
- claude.ai, ChatGPT and other web clients: the URL of a self-hosted server
- Setup per client: https://github.com/j3lte/dutch-data/blob/main/docs/clients.md
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rws.md

## When to use

- Water level, discharge, temperature, waves or wind at a place, now → `rws_water_now`
- The same over a period, a forecast (`soort: verwachting`) or the tide (`soort: astronomisch`) → `rws_water_series`
- Highest/lowest/average over a period up to a year, or how long and on how many days a level was above or below a
  threshold → `rws_water_series` with `samenvatting`, `boven` or `onder`
- A place name is ambiguous or unknown, or which locations measure something → `rws_locations`
- How many road accidents (per year, outcome, kind, provincie, …) → `rws_accident_count`
- Accidents per 100 000 inhabitants (which provincie is worst, a gemeente's rate) → `rws_accident_count` with `perInwoners`
- Which accidents, where and under what circumstances → `rws_accidents`
- Road managers and km range of an A or N road, or what is at a km (place, speed limit) → `rws_road`
- Rijkswaterstaat bridges, tunnels, viaducts, locks, pumping stations (count, on a road, in a gemeente, nearby) → `rws_assets`
- Waterway bridges, locks, lock chambers, berths, with operating hours → `rws_waterway_objects`
- Closed bridges, locks or fairways (Notices to Skippers) → `rws_closures` (experimental)
- Other DD-API services or grootheden the tools don't cover → `rws_raw`
- Not this source: weather (KNMI) → `knmi`; air quality → `luchtmeetnet`; traffic jams, accidents and roadworks now, bridge openings → `ndw`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Latest values | `rws_water_now` | `locaties` (≤ 10 names or codes), `grootheid`, `compartiment` |
| Series, forecast, tide | `rws_water_series` | `locatie`, `soort`, `van`, `tot` (local YYYY-MM-DD or YYYY-MM-DDTHH:MM), `grootheid` |
| Period statistics, exceedance | `rws_water_series` | `samenvatting: true`, `boven`, `onder` (≤ 366 days) |
| Find location codes | `rws_locations` | `query`, `grootheid`; `totaal` when the list is cut at `limit` |
| Count accidents | `rws_accident_count` | `jaar`/`jaarTot`, `gemeente`, `provincie`, `afloop`, `groepeerOp`, `perInwoners` |
| List accidents | `rws_accidents` | the same filters, `limit` |
| Road, or what is at a km | `rws_road` | `wegnummer` (A2, N201), `km` |
| Assets | `rws_assets` | `soort`, `wegnummer`, `gemeente` or `bij`, `alleenAantal` |
| Waterway objects | `rws_waterway_objects` | `soort` (brug, sluis, kolk, ligplaats), `naam`, `vaarweg` or `bij`, `metBedieningstijden` |
| Closures (experimental) | `rws_closures` | `van`, `tot` (≤ 31 days), `vaarweg`, `naam`, `ookHinder`, `metReden` |
| Raw DD-API call | `rws_raw` | `dienst`, `body` (JSON) |

## Water

- **Summary** (`samenvatting: true`, or `boven` / `onder`, which always give the summary, even with `samenvatting:
  false`): up to 366 days in one call, e.g. "highest level at Lobith in 2024, and how many days above 1400 cm" =
  `{locatie: "lobith.bovenrijn.tolkamer", van: "2024-01-01", tot: "2025-01-01", boven: 1400}`. No points: per series
  `stapMinuten`, `eersteTijd`/`laatsteTijd`, `samenvatting` `{min, minTijd, max, maxTijd, gem, p10, p50, p90, n,
  ontbrekend, twijfelachtig, nietNormaal}` and per threshold `{drempel, aantalMetingen, uren, dagenMetOverschrijding,
  eerste, laatste}`.
  - A direction (`WINDRTG`, `WR1`, `Th0`, `Th3`, `STROOMRTG`, degrees): `gem` is the vector mean (350° and 10° give
    0°), and there is no min, max or percentile, in the summary and in hourly or daily buckets alike. A raw
    point can be 360, which is the north a mean gives as 0.
  - Computed from the raw values, sorted and de-duplicated (the DD-API can repeat or reorder a series across
    entries), not from bucket means. `stapMinuten` is the most common interval (10 for nearly everything, 1440 for
    an Etmaalgemiddelde series). Each value counts until the next one, at most one step: that weights `gem` and
    `uren`. Percentiles are over the values.
  - Quality (Kwaliteitswaardecode): 50 (doubtful) is left out of every statistic and counted in `twijfelachtig`;
    99 and missing values (999 999 999) are left out as missing. Other non-00 codes (Lobith Q has 25 a few times a
    week) are kept and counted in `nietNormaal`.
  - `ontbrekend` = slots between the series' own `eersteTijd` and `laatsteTijd` without a usable value (missing
    values plus absent timestamps); never filled. A series that starts late or stops early (Lobith Q "Debiet uit
    Q-f relatie" ends 2024-06-18: a retired method, not a broken gauge) is named in `let`; check its span before
    quoting it as a yearly figure. A calendar quarter without data is named in `let` too.
  - `boven` is strictly above, `onder` strictly below. Days are Europe/Amsterdam calendar days.
  - For measured values a `tot` in the future is cut to now (said in `let`); a `van` in the future is refused.
  - Fetched as whole calendar quarters, two at a time (a year: 4 requests, about 6-10 s the first time). A quarter
    that fails fails the whole call, never a partial maximum: retry.
  - Several series per location are summarised separately: Lobith Q has two Q-f relations (`methode`) and a daily
    mean (`bewerking: Etmaalgemiddelde`). Name which one you quote.
- `rws_water_now` can return a measured and an astronomical series for one location: `procestype` tells them apart.

## Accidents (BRON)

- **No road number:** BRON has no road-number field and national roads carry no wegvak id. Use `wegbeheerder: "Rijk"`
  (national roads) and/or `straatnaam` (e.g. "Rijksweg 27"); say that a road filter is approximate.
- **Gemeente** must name one gemeente: the official name, a unique name without its suffix ("Hengelo" → "Hengelo (O)")
  or "Den Haag" / "Den Bosch". An ambiguous name ("Bergen") or a near miss is refused with the candidates.
  Provincie is spelled as BRON does ("Friesland").
- **Grouping** (`groepeerOp`): one count per value, plus a "zonder waarde" row when some accidents lack the field.
  A field can't be both a filter and the grouping.
- **Per 100 000 inhabitants** (`perInwoners: true`): adds `inwoners` and `per100k`, from CBS 03759ned (1 January of
  the accident year; `bronInwoners` cites it). The region is the `gemeente` filter, else the `provincie` filter, else
  each provincie of `groepeerOp: "provincie"` (sorted by `per100k`, highest first, with the national rate on `totaal`).
  Refused without one of those, and for a gemeente filter with `groepeerOp: "provincie"`. Other groupings divide every
  group by the filter's region. `groepeerOp: "jaar"` rates each year by its own population (no rate on the total); a
  range without it divides the whole range by the mean population (a note says so).
- **Herindelingen:** BRON files older accidents under today's gemeente (Weesp's 2022 accidents under Amsterdam,
  Voorne aan Zee in 2022). For a gemeente that came out of a herindeling after 1 January of the accident year,
  `inwoners` is the sum of the gemeenten it came from in that year (a note lists them); grenswijzigingen are ignored.
  If CBS fails or takes over 20 s, the counts still come back with `inwoners` null and a `fout`.
- **Not in the data:** date, time and number of victims (not published). Outcome (`afloop`) is the most serious one:
  dodelijk (fatal), letsel (injury), ums (damage only).
- **Older years** (2003-2021) and **2025**: not in the WFS. See [references/bron.md](references/bron.md) for the
  yearly downloads and their layout.

## Roads and assets

- `rws_road A2` lists the road managers (beheerders) with their km ranges; with `km` it gives per carriageway (R =
  increasing km, L = decreasing) the nearest hectometre post, lat/lon, street, place, gemeente and the speed limit.
  A time-dependent limit reads `{overdag: 100, buiten: 130, van: "06:00", tot: "19:00"}`: 100 between those hours,
  130 outside them. Main carriageways only; exits and parallel carriageways are left out.
- `rws_assets` covers what Rijkswaterstaat manages (DISK), not municipal or provincial bridges. `aantal` is the
  total match, `objecten` at most `limit`. `bij` is a 10 km radius. Names can be missing (`null`).

## Waterways

- `rws_waterway_objects` needs `naam`, `vaarweg` or `bij` (25 km). A fairway name can belong to several fairways
  ("Maas" is 7 stretches): the tool takes them all. Partial names work when they point to one fairway.
- Operating hours (`metBedieningstijden`) come as seasons from a date (`vanaf: "04-01"`, until the next season) with
  hours per weekday (`ma` … `zo`, `feestdag`), plus holidays and fixed-date exceptions. "geen bediening" = not
  operated that day. A lock chamber (`kolk`) shows its lock's hours.
- `rws_closures` is **experimental**: it reads the website's own API, which can change without notice. Default
  BLOCKED notices (NOSERV no service, OBSTRU obstruction) from now to 7 days ahead; `ookHinder` adds height/width
  limits and delays. A notice without `tot` is open-ended. `metReden` adds the reason (REPAIR, WORK, …) and text,
  for at most 20 notices (one request each).
  Always tell the user to check vaarweginformatie.nl before sailing.

## Gotchas

- With `bij` the answer names the place used (`bij`, or `gebied` for assets); `benadering: true` means the name differs
  from the question (an unknown street can resolve to its town): check it before you report.
- Lobith and other river stations also report old yearly maxima; `rws_water_now` drops series that are more than
  2 days behind the newest one of that location.
- Accident counts changed little between releases, but BRON is updated yearly: cite the year and the WFS filter.

## References

- [references/bron.md](references/bron.md): BRON yearly downloads (2003-2025), files and columns.
- NWB and DISK on the GDR services: https://geo.rijkswaterstaat.nl/arcgis/rest/services/GDR
- FIS dataservice: https://www.vaarweginformatie.nl/wfswms/dataservice/1.4/geogeneration

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). All APIs are keyless. DD-API calls are POST with a
JSON body; the WFS, GDR (ArcGIS) and FIS take GET (the tools POST GDR queries as a form, which long `IN` lists need).

| Need | Request |
|---|---|
| Latest water level Hoek van Holland | `POST https://ddapi20-waterwebservices.rijkswaterstaat.nl/ONLINEWAARNEMINGENSERVICES/OphalenLaatsteWaarnemingen` with `{"LocatieLijst":[{"Code":"hoekvanholland"}],"AquoPlusWaarnemingMetadataLijst":[{"AquoMetadata":{"Compartiment":{"Code":"OW"},"Grootheid":{"Code":"WATHTE"}}}]}` |
| Forecast series | `POST …/ONLINEWAARNEMINGENSERVICES/OphalenWaarnemingen` with `{"Locatie":{"Code":"hoekvanholland"},"AquoPlusWaarnemingMetadata":{"AquoMetadata":{"Compartiment":{"Code":"OW"},"Grootheid":{"Code":"WATHTE"},"ProcesType":"verwachting"}},"Periode":{"Begindatumtijd":"2026-12-18T00:00:00.000+01:00","Einddatumtijd":"2026-12-19T00:00:00.000+01:00"}}` |
| Location catalog (1.6 MB) | `POST https://ddapi20-waterwebservices.rijkswaterstaat.nl/METADATASERVICES/OphalenCatalogus` with `{"CatalogusFilter":{"Grootheden":true,"Compartimenten":true}}` |
| Count accidents | `https://geo.rijkswaterstaat.nl/services/ogc/gdr/verkeersongevallen_nederland/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=ongevallen_2024&resultType=hits&cql_filter=gemeente%3D%27Utrecht%27` |
| List accidents (GeoJSON) | `…/ows?service=WFS&version=2.0.0&request=GetFeature&typeNames=ongevallen_2024&count=20&outputFormat=application/json&srsName=EPSG:4326&cql_filter=gemeente%3D%27Utrecht%27` |

| A2 wegvakken at km 45, both carriageways | `https://geo.rijkswaterstaat.nl/arcgis/rest/services/GDR/nwb_wegen/MapServer/2/query?where=wegnummer%3D%27002%27%20AND%20wegnr_hmp%3D%27A2%27%20AND%20hecto_lttr%3D%27%23%27%20AND%20((beginkm%3C%3D45%20AND%20eindkm%3E%3D45)%20OR%20(beginkm%3E%3D45%20AND%20eindkm%3C%3D45))&outFields=wvk_id,rpe_code,stt_naam,wegbehnaam&returnGeometry=false&f=json` |
| Speed limit of a wegvak | `…/GDR/maximum_snelheden/MapServer/0/query?where=wvk_id%3D255341016&outFields=maxshd,maxshd_alt,begintijd,eindtijd&returnGeometry=false&f=json` |
| Count movable bridges on the A7 | `…/GDR/disk_beheerobjecten/MapServer/4/query?where=route%3D%27A7%27&returnCountOnly=true&f=json` |
| AlertC location 7965 (VILD) | `…/GDR/vild/MapServer/1/query?where=loc_nr%3D7965&outFields=loc_nr,roadnumber,first_name&outSR=4326&f=json` |
| FIS generation, then bridges | `https://www.vaarweginformatie.nl/wfswms/dataservice/1.4/geogeneration`, then `…/1.4/<GeoGeneration>/bridge?count=500&offset=0` |
| Closures next 7 days | `https://www.vaarweginformatie.nl/frp/api/messages/nts/summaries?validFrom=<ms>&validUntil=<ms>&ntsTypes=FTM&limitationGroup=BLOCKED` |

- Location codes come from the catalog (`LocatieLijst[].Code`). No data for that combination or period is HTTP 204
  with an empty body; a 400 explains itself (`{"period": "De startdatum mag niet na de einddatum zijn …"}`). Keep series periods short: two years of 10-minute values are 76 MB.
- A GetFeature without `cql_filter` (or bbox) is refused; `resultType=hits` without one works. Double a `'` inside a
  CQL string ('''s-Gravenhage').
- GDR: `wegnummer` is zero-padded and shared by A2 and N2 ("002"): add `wegnr_hmp='A2'`. On the left carriageway
  `beginkm > eindkm`. Errors come as HTTP 200 with `{"error": …}`; long `IN` lists need POST (form body).
- FIS: `count` is capped at 500 without a word, page with `offset` until `TotalCount`; an old generation is 410;
  there are no server-side filters. Geometry is WKT, lon first.
- Cite the location code and the time, the typeName and the filter, or the FIS / NtS id.
