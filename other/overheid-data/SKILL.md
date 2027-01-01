---
name: overheid-data
description: Decide which Dutch government open data source or API answers a data need, and how to access it — routes to the source's own skill when one covers it, otherwise finds the dataset in the data.overheid.nl catalog (~21 000 datasets, CKAN) with endpoint, license and access restrictions, and queries it through its own API (RDW Socrata, ArcGIS, PDOK OGC API/WFS). Also reads the value of a map layer (WMS) at one address or point, such as heat, noise or flood depth ("hitte-eiland op mijn adres", "geluidbelasting volgens de kaart bij …"). Covers PDOK BGT/BRT, other RDW datasets, KNMI radar/forecasts, Rijkswaterstaat and officiële publicaties. Use whenever the user asks where/how to get Dutch government data ("is er open data over…", "welke API heeft…", "waar vind ik gegevens over laadpalen/bomen/parkeren", "waterstanden opvragen", "TenderNed-datasets downloaden", "gemeentegrenzen als GeoJSON", "zoek op data.overheid.nl"), or before writing code against an unfamiliar Dutch government source.
---

# Overheid open data: welke bron, welke API?

Discovery layer: the **data.overheid.nl** catalog (CKAN 2.8 Action API, DCAT-AP-DONL, public, no key) plus a curated
registry of the sources that matter — several of which aren't in the catalog (Tweede Kamer) or are listed there with
stale URLs (old `*.basisregistraties.overheid.nl`). Plus one query tool: rows through five dataset protocols, or one
place of a WMS map layer.

Vehicle questions (what a kenteken is, APK, recalls, counts of registered vehicles, parking garages, paid and permit parking zones) go to the `rdw`
skill (`rdw_vehicle`, `rdw_apk`, `rdw_fleet_count`, `rdw_parking`, `rdw_parking_now`). Other RDW datasets stay here, through
`overheid_query`.

Charging points for electric cars (laadpalen): where they are, how many there are and which are free go to the `ndw`
skill (`ndw_charging`). Which dataset, API or licence exists for charging points stays here (`overheid_route`).

Air quality questions (luchtkwaliteit, fijnstof, NO2, ozon, LKI, smog; now, a station's series, stations, a forecast at
an address) go to the `luchtmeetnet` skill (`lucht_now`, `lucht_series`, `lucht_stations`, `lucht_forecast`).

Woo documents (open.overheid.nl: Woo-besluiten, beslisnota's, published reports and their PDF text) go to the `woo`
skill (`woo_search`, `woo_document`).

Schools, exam results and pupil and student numbers (DUO) go to the `duo` skill (`duo_schools`, `duo_school`, `duo_exams`,
`duo_students`, `duo_query`).

RIVM health figures (health per neighbourhood, vaccination uptake, causes of death, life expectancy, care costs) go
to the `rivm` skill (`rivm_health`, `rivm_vaccination`, `rivm_mortality`, `rivm_care_costs`). RIVM downloads and map
layers (data.rivm.nl) stay here: search them with author `"Rijksinstituut voor Volksgezondheid en Milieu"` (`"RIVM"`
gives 0 hits).

Officiële bekendmakingen (Gemeenteblad, Provinciaal blad, Waterschapsblad, Staatscourant, Staatsblad; permits such as
omgevingsvergunningen and evenementenvergunningen; verkeersbesluiten) go to the `bekendmakingen` skill
(`bekendmakingen_search`, `bekendmakingen_text`).

Building and planning rules at an address (omgevingsplan, verordeningen, old bestemmingsplannen, drafts ter inzage;
the DSO and Ruimtelijke plannen APIs, each with a free key) go to the `omgevingswet` skill (`dso_documents`,
`dso_rules`, `dso_zoning`, `dso_text`).

Soil type and groundwater depth at an address (soil map, groundwater model, ground height), the height of a building or tree,
soil drillings, cone penetration tests, groundwater levels (BRO) and TNO's subsurface model GeoTOP go to the `bodem` skill (`bodem_place`,
`bodem_nearby`, `bodem_drilling`, `bodem_groundwater`, `bodem_geotop`). So do the download links of the AHN point
cloud (puntenwolk, LAZ): `bodem_pointcloud`.

Council documents (gemeenteraad, Provinciale Staten, waterschap: raadsvoorstellen, agendas, moties, votes, minutes) go to the
`raadsinformatie` skill (`raad_search`, `raad_document`, `raad_sources`).

The algorithms and AI systems that government bodies registered (Algoritmeregister, algoritmes.overheid.nl) go to the
`algoritmeregister` skill (`algoritmes_search`, `algoritmes_detail`).

The rijksbegroting (amounts per ministry and artikel, ontwerpbegroting vs jaarverslag) and who received how much subsidy go
to the `rijksfinancien` skill (`rijksfin_budget`, `rijksfin_instruments`). Fiscale regelingen and zbo's stay here (which zbo's exist: `overheidsorganisaties`).

Registered medicines (what one contains, holder, prescription status, leaflet) go to the `geneesmiddelen` skill
(`cbg_search`, `cbg_medicine`).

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/overheid.md

## Tools

| Question | Tool call |
|---|---|
| Which source/API for this need? (**start here**) | `overheid_route` question `"hoeveel laadpalen zijn er in Utrecht"` |
| Search the catalog | `overheid_search_datasets` query `"fietsenstallingen"` · theme `"criminaliteit"`, apiOnly true · query `"grenzen"`, org `"nationaalgeoregister-nl"`, formats `["WFS"]` |
| Narrow by bronhouder / recency / quality | author `"rijkswaterstaat"` · since `"2026-01-01"` · recent true · highValue true · baseRegistry true · openOnly true |
| One dataset: all resources, endpoint, license, contact | `overheid_dataset` id `"<naam>"` (or the data.overheid.nl URL) |
| Fields of a dataset's API | `overheid_query` dataset `"<naam>"`, schema true |
| Rows through the dataset's own API (Socrata, ArcGIS, OGC API, WFS, CSV) | `overheid_query` dataset `"<naam>"`, filter `["veld=waarde"]`, select `["a","b"]`, limit 25 |
| Value of a map layer (WMS) at one address or point | `overheid_query` dataset `"<naam>"`, point `"<address>"`, `"lat,lon"` or RD `"x,y"` |
| Count / group / aggregate, server-side where possible | `overheid_query` dataset `"hilversum-agol-laadpalen-voorkeurslocaties"`, filter `["charging_points>=1"]`, group `["city"]`, limit 10 · count true · agg `"sum:veld"` |
| Pick layer / resource, geometry | layer `"gemeentegebied"` · resource `"2024"` (number or name part) · geo true (GeoJSON; keep limit small) |
| The curated source list / one source (no network call) | `overheid_sources` · query `"weer"` · query `"rdw"`, `"knmi"`, `"rws-water"`, `"ori"` (points to raad_*), `"open-overheid"`, `"tenderned"`, `"rijksfinancien"` |
| Catalog in numbers (organisation slugs, formats, licenses) | `overheid_catalog_overview` |
| Call an API `overheid_query` doesn't speak | `overheid_get` url `"https://…"` |
| Any read-only CKAN action | `overheid_ckan` action `"package_search"`, params `"q=…&fq=…&fl=…"` |

Catalog filters (`overheid_route`, `overheid_search_datasets`):
- `org` is the harvest source, not the publisher (`nationaalgeoregister-nl` holds all ~7 700 geo records); `*`
  wildcards work; `overheid_catalog_overview` lists the slugs. Filter the publisher with `author` (words matched in the
  OWMS URI): Kiesraad election results sit under organisation `data-overheid-nl`, so use author `"kiesraad"`.
- `theme`: OWMS theme words, all must match (`"openbare orde"`). `formats`: any of; WFS/WMS/WCS match the `*_SRVC`
  service types. `apiOnly`: a JSON, ATOM, WFS, WMS, WCS, RDF or XML resource, not only files. `highValue`: ~140 EU
  high-value datasets. `baseRegistry`: ~35 basisregistraties (BAG, BRK, BRT, …). `openOnly`: access rights PUBLIC
  (drops NON_PUBLIC/RESTRICTED such as `cbs-microdata`). `since`: catalog metadata changed on or after the date.

`toegang.type`: `cbs-odata`/`politie-odata` (with `tabel` + `skill`: use the cbs_* / politie_* tools), `odata` /
`tweede-kamer` (tk_* tools), `rechtspraak` (rechtspraak_* tools), `ogc-api`, `wfs`, `wms`, `wcs`, `atom`, `socrata`
(RDW: `endpoint` = SODA resource, `tabel` = 4x4 id), `arcgis` (FeatureServer/MapServer), `sparql`, `download` (direct
file), `webpagina` (only a landing page — no machine access found), `vervallen` (the catalog only links a service
that no longer exists: don't call it; take the alternative from `let` or look elsewhere). A record with a live WMS
resource can be read with `point`, whatever its type says.

`pdok` (`overheid_route`, `overheid_search_datasets`): nationwide PDOK OGC APIs matching the words, each with
`endpoint`. Query that with `overheid_query` (dataset = the endpoint) rather than one province's copy in the catalog.
A note in its place says when the list could not be checked; next to it, that it is an older copy. The list is left out
with filters other than `apiOnly`/`openOnly`, and with `recent`. A record of the Nationaal Georegister with dead links,
or without a queryable route, points at the PDOK API with the same title (`let` says so).

## `overheid_query`: rows through five protocols

Resolves the dataset's access type from the catalog (or takes an endpoint URL with `type`, or an RDW 4x4 id). `filter`
`~` = contains, literally: `%`, `_` and `*` are not wildcards; one condition per item. On big tables `~` scans every
row — RDW kentekens, ~17 M rows: 13–40 s vs ~1 s for `=` with the exact value. `where` is ignored by types other than
Socrata and ArcGIS; `group` results are ordered by the aggregate, descending. `gebied` (ArcGIS, OGC API and WFS only,
not with `bbox`, `group`/`agg` or `offset`): the answer names the area it used (check it), only rows inside its exact
boundary come back, and the server is asked for 4 × `limit` rows in the surrounding rectangle: when a note says only
that many were checked, add a `filter` (e.g. on a gemeente or woonplaats column) or raise `limit`. A `count` counts
inside the boundary by fetching the features (max 10 000): past that the answer is `totaalMinimaal`, a lower bound, not
`totaal`.

For a WFS dataset the layer the record names is used, from the resource name or the `typeName` in its URL: `laag` in
the answer (`featuretype` with `schema`) says which. When the record names several, the error lists them. Read `let`: it
says when the record names a layer the service does not have, or has layers on another service. An explicit `layer` wins;
a bare name that fits several layers is an error that lists their full names.

| Type | Server-side | Client-side |
|---|---|---|
| `socrata` (RDW) | everything (SoQL `$where/$select/$group/$order`) | — |
| `arcgis` | where, count, group (outStatistics), order, paging | — |
| `ogc-api` | CQL2 filters on queryables (PDOK), bbox, paging | other filters, group, order, count (`totaal` is the server's `numberMatched` when nothing was filtered here; otherwise counted by paging, max 10 000 features, and hitting that cap gives `totaalMinimaal`, not `totaal`); no server offset: `offset` + `limit` ≤ 10 000 |
| `wfs` | FES 2.0 filters, count (`resultType=hits`) | group, order (also on GeoJSON with geo true) |
| `download` (CSV) | — (streamed; stops as soon as the first `limit` matches are in when there is no group/order/count — then no `totaal`) | everything; delimiter sniffed, charset from Content-Type else UTF-8 or windows-1252 |

- Filtering, ordering and aggregating done here read decimal commas ("1.234,56") and thousands ("1.234.567").
  `sum`/`avg`/`min`/`max` read a lone "1.234" or "1,234" by the decimal mark the rest of the column uses. Without such
  proof, and always in a filter or order, it is read as a decimal; a note says so unless the column confirms it.
  `=`/`!=` compare codes as text ("0363" is not "363"). An empty value, or one without a digit ("onbekend"), never
  passes `<` `>` against a number.
  `sum`/`avg`/`min`/`max` skip values that are no number (units, €) and say so in `let`; a group with none gives null.
  `min`/`max` also take ISO dates.
- `agg` `sum`/`avg`/`min`/`max` without `group` gives one row (`sum_veld`); `totaal` is always the number of matching
  rows, or absent. `agg` `count` without `group` is `count` true. Groups cut at `limit` get a note.
- OGC API/WFS: a field on no fetched feature is empty or misspelled. In `select`, `order`, `group` or `agg` you get
  rows plus a note. In a filter run here it is an error with the field list; when not everything was searched (or
  nothing came back), there is no total and the first note says so.
- Geometry-heavy OGC/WFS scans (group/order/non-queryable filters) download full features: filter server-side first.
  OGC API without `geo`: a query whose filters the server can't run (not in the schema, e.g. `code` on BRK gebieden),
  or a group/order without filter, keeps the collection's attribute rows 15 min, so the next costs no download (not
  for a plain `count`, nor for a collection whose rows are over 4 million characters).
- Output is capped at ~250 KB of rows (`let` says when it was cut); CSV downloads stop at 50 MB, at an unterminated
  quoted field of 4 MB, and at very many rows shorter than the header (the rows so far come back with a note); a CSV
  with more than 16 384 columns is refused. `overheid_ckan`
  output is capped the same way (`let` names what was cut: narrow with rows/fl, facet.limit, or limit/offset for
  package_list and organization_list). `overheid_get` refuses binary files (PDF, images, zip, Office); an
  `application/octet-stream` answer is read and refused only when its body is binary (JSON and text files are often
  served that way). `overheid_get` also refuses JSON over 512 KB (use the API's paging) and cuts text at 100 000
  characters; when the whole reply is needed and a shell is available, the refusal names the CLI command with
  `--full` that writes it to a file: read parts of that file (`jq`, `head`), never the whole file into the chat.
- Cite `request` (the exact upstream URL) and the catalog page.

## One place on a map: `point`

For "what does the map say here": heat, noise, flood depth and other WMS layers (soil, groundwater, and the height
of the ground, a building or a tree: `bodem`). It reads one place; it gives no rows, counts or totals.

Known maps, no search needed (`overheid_route` gives the same calls):

| Topic | `dataset` | `layer` |
|---|---|---|
| Urban heat island | `30398-stedelijk-hitte-eiland-effect--uhi--in-nederland` | |
| Cooling by green and water | `30399-verkoelend-effect-van-groen-en-blauw` | |
| Noise, all sources (Lden) | `7133-geluid-in-nederland--lden-` | `rivm_Geluid_lden_allebronnen_actueel` |
| Road traffic noise (Lden) | `5589-geluid-in-nederland-van-wegverkeer--lden-` | `rivm_20250101_Geluid_lden_wegverkeer_2022` |

1. Other topics: find the dataset with topic words only, without the address: an address in the question makes the
   catalog search worse (`overheid_route` question `"<topic> kaart"`).
2. `overheid_query` dataset `"<naam>"` (or a WMS URL), point `"<address>"`, `"lat,lon"` or RD `"x,y"`. An area name
   such as a gemeente is refused. When the error lists several layers or services, pass `layer` or `resource`; of
   several map versions of a record, take the newest that fits and say which year.

`point` does not go with `schema`, `filter`, `where`, `select`, `group`, `agg`, `order`, `offset`, `count`, `bbox`,
`geo`, `gebied` or `type`.

The answer has `laag`, `punt`, `request` and, by kind of layer: `waarde` with `veld` (raster; `cel` = centre of the
cell, `klasse` = its legend class, when the service gives them), `waarden` (several bands: usually the colours of the
picture, no measurement) or `objecten` (polygons and other features at the point). Read `let`, and:

- Unit and year are not in the answer: take them from `omschrijving`, the titles or `overheid_dataset`, else say they
  are unknown.
- `waarde: null` = no data or outside the map, never 0. With `ruweWaarde` the code is doubtful (often "no data"):
  don't report it as a value.
- A point on the edge of a cell: `let` gives the range of the cells around it.
- One cell or polygon is no average of a street or buurt.
- An address is geocoded to its BAG point, often inside a building: some layers (ground height) have no data there.
- A modelled map is no measurement at that spot: say which it is.
- Cite `request` and the dataset page.

## API keys

`overheid_get` never sends an API key. These APIs need a personal key and are not supported (yet): KNMI Data Platform (free
personal key; station history is served keyless by the `knmi` skill, the platform stays for radar, forecasts and 10-minute data), KVK (paid per request), DNB Statistics (free registration) and the developer.overheid.nl API register
(free key). `overheid_get` on their hosts returns 401/403 with a hint to look for a keyless route.
Some dutch-data tools can use a key of the user's own: `dutch_data_sources` lists what is not set (`keysNotSet`) and
how to set it. Never ask the user to paste a key into the chat.
`overheid_route`/`overheid_sources` still list them: `sleutel` says a key is needed and, where there is one, names the
keyless alternative (DNB: dataset pages with CSV export on dnb.nl; KVK: the open dataset on kvk.nl, or CBS for
company counts). Without an alternative, say the data needs a key instead of guessing figures. RDW needs no key (an optional app token only raises the rate limit).

## Then

- Boundary map file (GeoJSON/TopoJSON URL of gemeenten, provincies, wijken, buurten, other CBS regions) → `dutch_data_map`, not PDOK.
- Weather history (temperature, rain, sun, wind per station, daily, hourly, per month or year; rain gauges) → the `knmi`
  skill (`knmi_stations`, `knmi_daily`, `knmi_hourly`, `knmi_summary`, `knmi_rain`), not `overheid_get`. Radar, forecasts and 10-minute
  data are on the keyed KNMI Data Platform: not supported, say so.
- Public tenders (aanbestedingen, openstaande tenders, winners, counts per CPV or year) → the `tenderned` skill
  (`tenderned_search`, `tenderned_tender`, `tenderned_count`, `tenderned_buyers`), not `overheid_get`. Bulk dataset files stay here.
- Address, building (BAG), kadastraal perceel (BRK) or which area a point lies in → the `pdok` skill (`pdok_address`,
  `pdok_locate`, `pdok_parcel`, `pdok_features`), not `overheid_query`. Counts and groups over the BAG (panden per
  bouwjaar in a gemeente) stay here.
- Covered by a sibling → switch to its tools (cbs_* for cbs-data: CBS StatLine statistics; politie_* for
  politie-data: crime figures, wanted/missing persons; tk_* for tweede-kamer: votes, motions, MPs, parliamentary
  papers; rechtspraak_* for rechtspraak: court rulings by ECLI; pdok_* for pdok: one address, building or parcel; lucht_* for luchtmeetnet: air quality; knmi_* for knmi: weather history per station; tenderned_* for tenderned: public tenders, notices, buyers; bekendmakingen_* for bekendmakingen: Gemeenteblad, Staatscourant and permit announcements; raad_* for raadsinformatie: council documents, moties and meetings; algoritmes_* for algoritmeregister: registered government algorithms and AI; rijksfin_* for rijksfinancien: rijksbegroting, subsidy recipients; rivm_* for rivm: health, vaccination, mortality and care cost figures; bodem_* for bodem: soil type, groundwater, ground height, drillings and CPTs (BRO)); don't hand-roll queries against those APIs.
- Otherwise use `overheid_query`; for protocols it doesn't speak (SRU) call `api.basis` with `overheid_get` (`body` makes it a POST, e.g. Rijkswaterstaat's DD-API). Request patterns: [references/apis.md](references/apis.md).
- Catalog query syntax, fields and quirks (for `overheid_ckan`): [references/catalogus.md](references/catalogus.md).

## Answering

- Name the source, the endpoint, whether a key is needed (`sleutel`) and the license. Link the catalog page (`url`).
- Prefer APIs over files and national over local sources; for statistics prefer CBS (consistent definitions, every
  gemeente) over a single gemeente's portal.
- Catalog metadata can be stale: check `gewijzigd`, `frequentie`, `niet_open` (NON_PUBLIC/RESTRICTED, status niet
  beschikbaar) before recommending a dataset.
- A local portal missing a topic (e.g. trees in Rotterdam) doesn't mean the data doesn't exist: say what was
  searched, offer national alternatives, and never present another gemeente's dataset as the asked-for one.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Every API in [references/apis.md](references/apis.md)
lists its base URL and an example; catalog syntax is in [references/catalogus.md](references/catalogus.md).

| Need | Request |
|---|---|
| Find datasets (CKAN) | `https://data.overheid.nl/data/api/3/action/package_search?q=fietsparkeren&rows=10&fl=name,title,organization` |
| A dataset and its download/API links | `https://data.overheid.nl/data/api/3/action/package_show?id=utrecht-p-route-parkeren` (`result.resources[].url`) |
| Address → coordinates, gemeente and buurt codes | `https://api.pdok.nl/bzk/locatieserver/search/v3_1/free?q=Damrak 1 Amsterdam&fq=type:adres&rows=1&fl=weergavenaam,centroide_ll,gemeentecode,buurtcode` |
| Buildings and addresses (BAG) | `https://api.pdok.nl/kadaster/bag/ogc/v2/collections?f=json`, then `…/collections/<id>/items?f=json&limit=10` |
| Find another RDW dataset (vehicles, plates, APK and parking are the `rdw` skill) | `https://opendata.rdw.nl/api/catalog/v1?q=parkeer&limit=5` (`resource.id` is the 4x4 id for `https://opendata.rdw.nl/resource/<id>.json`) |
| Laws (BWB; the `wetten` skill and its `wetten_search` / `wetten_text` tools cover this) | `https://zoekservice.overheid.nl/sru/Search?x-connection=BWB&operation=searchRetrieve&version=1.2&query=overheidbwb.titel any "omgevingswet"&maximumRecords=10` |

- Keyed APIs (KNMI Data Platform, KVK, DNB, …) need the user's own key; without the server, say which key is needed and where to
  get it instead of guessing data.
- Use small pages (`rows`, `limit`, `$limit`) and server-side filters; never download a full dataset to answer one
  question.
- Cite the dataset page `https://data.overheid.nl/dataset/<name>` or the API URL.
