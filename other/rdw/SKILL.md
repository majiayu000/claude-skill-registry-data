---
name: rdw
description: "Dutch vehicle registry and parking data from the RDW (rdw_* tools): what a kenteken (licence plate) belongs to (make, model, colour, first registration, mass, fuel, emissions, APK expiry), APK history, defects and recalls of one vehicle, counts of registered vehicles by make, model, year, colour or fuel (never lists of plates), where paid parking and permit zones are, and parking garages and P+R per gemeente with location, capacity, charging points, height and free spaces right now. Use whenever the user asks about cars, plates or parking in the Netherlands, even when RDW isn't named (\"welke auto is kenteken AB-12-CD\", \"wanneer verloopt mijn APK\", \"is er een terugroepactie\", \"hoeveel Tesla's zijn er\", \"parkeergarages in Utrecht\", \"waar is betaald parkeren in Breda\", \"is er plek in de parkeergarages van Rotterdam\", \"look up this licence plate\"). Not for car ownership or sales per gemeente (cbs-data), traffic jams (ndw), road accidents (rws) or other RDW datasets (overheid-data)."
---

# RDW (rdw)

Source: RDW open data on `opendata.rdw.nl` (Socrata): the vehicle register (about 17 million vehicles), fuel and body
data, APK inspections, defects and recalls, and the national parking registry, refreshed daily and public domain; plus
live occupancy of parking facilities from the registry's NPR API (experimental, no stated licence or limits). All with
no key; an optional app token (`RDW_APP_TOKEN`) raises the request limit of these tools.

Never quote figures from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_query` with the RDW dataset id (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rdw.md

## When to use

- What is this kenteken (make, model, fuel, APK expiry) → `rdw_vehicle` `kentekens`
- APK history, defects found, open recall → `rdw_apk` `kenteken`
- How many cars of a make, model, colour or year; most popular makes → `rdw_fleet_count` (dataset `voertuigen`)
- How many diesel, petrol, hybrid or electric vehicles → `rdw_fleet_count` dataset `brandstof` (fuel of all vehicle
  kinds, no `voertuigsoort`); electric cars → dataset `voertuigen` with `zonderVerbrandingsmotor` + `voertuigsoort:
  Personenauto`
- Where paid parking (betaald parkeren) and permit zones (vergunninghouders) are; parking garages (their max height
  and registered charging capacity) and P+R in a gemeente → `rdw_parking`
- Free spaces and occupancy right now in garages, P+R and lots of a gemeente ("is er plek", "hoe druk is het") →
  `rdw_parking_now`
- Not this source: charging points (where, how many, which are free) → `ndw` (`ndw_charging`); car ownership or sales per gemeente, buurt or year → `cbs-data`; traffic jams or roadworks now →
  `ndw`; registered road accidents → `rws`; a decision or publication about parking → `bekendmakingen`; other RDW datasets
  (erkende bedrijven, tarieven) → `overheid-data` with
  `overheid_query` (dataset id or catalog name)

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Vehicles by plate (up to 5) | `rdw_vehicle` | `kentekens`, `assen`, `alles` |
| APK history, defects, recalls of one plate | `rdw_apk` | `kenteken`, `max` |
| Grouped counts, never plates | `rdw_fleet_count` | `dataset` (voertuigen, brandstof), `groupBy` (up to 2), filters, `top` |
| Parking areas and garages of a gemeente | `rdw_parking` | `gemeente`, `soort`, `limit`, `ookBeeindigd`, `vorm`, `zoek` |
| Free spaces now in a gemeente | `rdw_parking_now` | `gemeente`, `zoek` |

There is no raw tool: for any other RDW dataset use `overheid_query` (skill `overheid-data`).

## Workflow

1. A plate: pass it as the user wrote it (dashes and case do not matter) to `rdw_vehicle`; add `rdw_apk` for
   inspections and recalls. Plates not found come back in `nietGevonden`.
2. A count: call `rdw_fleet_count` with a `groupBy` first when you do not know RDW's spelling of a value (merk,
   handelsbenaming, kleur), then repeat with the exact value as a filter.
3. Fuel questions use dataset `brandstof`; make and model questions use dataset `voertuigen`. They cannot be combined
   in one call.
4. Parking: `rdw_parking` with the gemeente name (a wrong name returns the closest names). Default `soort` is `garage`;
   `betaald` and `vergunning` give the zones. `zoek` narrows to an area id, usage code or part of a name; `vorm: true`
   adds the shapes (use it with `zoek`: the answer holds 60 000 characters of shapes).
5. Free spaces: `rdw_parking_now` with the gemeente name; `zoek` narrows to an area id or part of a name. Give the
   time of each reading (`gemeten`) with the figure.
6. Answer with the figure and the `bron` pages, and say that the register is a snapshot of today and a reading one of
   its own time.

## Interpreting results

- `rdw_vehicle`: one object per plate with uniform keys (`null` = RDW has no value). `brandstoffen` has one entry per
  fuel (a plug-in hybrid has two); the unit is in the key: `catalogusprijsEur`, `massaLedigKg`, `massaRijklaarKg`,
  `cilinderinhoudCc`, axle `spoorbreedteCm`, `afstandTotVolgendeAsCm`, `aslastWettelijkKg`; `vervaldatumApk` is the
  current expiry only (the history is in `rdw_apk`).
  `alles: true` adds every other registered field as `velden`.
- `rdw_apk`: `keuringen`, `gebreken` and `terugroepacties` newest first. `nietGevonden: true` means no row in any of the
  datasets for that plate.
- `rdw_fleet_count`: `groepen` largest first (years chronological); `totaal` is the sum of the groups and null when the
  list was cut (`afgekapt`). `request` is the exact Socrata URL used: cite it. Group values are RDW's own spelling and
  can be reused as filters.
- `rdw_parking`: one row per area with `capaciteit`, `laadpunten` (charging points), `maxHoogteCm`, `lat`/`lon`,
  `locatie`, `exploitant` and `actief`. `locatie` says what the point is: `ingang` (an entrance of a garage, P+R or lot,
  for vehicles where RDW says so), `vlak` (a point inside the zone's largest part, not an address), `punt` (the registry
  only has a point), `oudergebied <id> (<name>)` (a sub-area without a shape: a point inside its parent area, whose name
  is often the only one there is) or null (nothing current registered). `laadpunten` is the capacity a garage registered,
  not the public charging points: those, and which are free, are `ndw_charging`. `gemeente` says which areamanagerid was
  matched.
- `ookAls` names other registrations of the same site that were merged into the row (with their capacity when it
  differs); `totaal` counts the merged rows. `onduidelijk` lists areas under general parking whose name does not say
  whether they are a garage: mention them, do not count them as garages. `gebruik` holds every RDW usage id of the area
  (`BETAALDP, GPK`). `noot` says what was left out, how many areas have no location, and, for a gemeente without areas
  of the soort, how many have ended and which other usage codes it registers (`BEWONERP`, `BLAUWEZ`).
- `fout`: the shapes, entrances or other codes could not be loaded. The list of areas is complete, but
  `locatie` can be null for an area that does have a place.
- `vorm` is WKT in lon lat (WGS84), about 1 m precise; null when the area has no shape or the answer is full.
  `vormenUrl` links the registry's own rows with every shape of the gemeente (history included, operators' not).
- `rdw_parking_now`: `totalen` adds up the usable readings per `soort` (garage, parkride, terrein, overig), so it is
  never "all garages of the gemeente"; closed facilities are not in it. Do not add up garage and parkride: one building
  can be registered as both, with the same spaces (P1 Arena in Amsterdam). `plaatsen` has `vrij`, `capaciteit` and
  `bezettingPct` as the operator reports them, `open`, `vol` and `gemeten` (Amsterdam time). `vrij` is meant for
  short-stay parking and is no guarantee. `nietActueel`: the last reading is over an hour old, so no figure (an ended
  area is left out once it has been silent for 30 days). `onbetrouwbaar`: more free than capacity, negative, no
  capacity, or full (`vol`) with more than a tenth free; do not quote these as free spaces. `mislukt`: the request
  failed, try again.
- `zonderLive`: current garages and P+R without a public reading (`aantal`, at most 25 `namen`: `zoek` finds the others;
  `besloten` counts those whose data the operator only gives to parties with access). It says nothing about how full
  they are: never call them full or closed, and say that the live list is not every garage of the gemeente.

## Gotchas

- **Dataset `brandstof` covers all vehicle kinds** (cars, trucks, motorcycles, tractors) and has no `voertuigsoort`,
  so "how many electric cars" cannot be answered there. Use `voertuigen` + `zonderVerbrandingsmotor` + `voertuigsoort:
  Personenauto`.
- **Fuel × make cannot be combined.** Fuel lives in a dataset without make or model, and Socrata has no join. Such a
  call is refused. For electric cars per make use `rdw_fleet_count` on `voertuigen` with `voertuigsoort: Personenauto`
  and `zonderVerbrandingsmotor: true`: vehicles with neither engine capacity nor cylinder count. That is a proxy for
  battery-electric and fuel cell cars, not a fuel field, and only meaningful per vehicle kind (trailers and some
  tractors have no engine data either): without `voertuigsoort` the call is refused.
- **`Elektriciteit` includes hybrids, and the hybrid class sits on every fuel row of a hybrid.** A plug-in hybrid has an
  Elektriciteit row and a Benzine row, both with `OVC-HEV`. So `hybride` (as filter or `groupBy`) implies brandstof
  Elektriciteit unless you set or group by `brandstof`; that counts on Elektriciteit, which is one row per vehicle (the tool adds it and says so in `filters` and
  `noot`). Pure battery-electric = Elektriciteit + `hybride: geen`; `OVC-HEV` is plug-in, `NOVC-HEV` full hybrid.
  Without a hybrid class, a vehicle with two fuels counts once per fuel.
- **Spelling as RDW stores it:** `merk` is uppercase (`TESLA`, `MERCEDES-BENZ`, `VOLKSWAGEN`), `handelsbenaming`
  uppercase and filtered as a prefix (`MODEL` matches MODEL 3 and MODEL Y; `GOLF` also counts GOLF PLUS but misses
  VW GOLF, so check the spellings with `groupBy: handelsbenaming`), `voertuigsoort` is `Personenauto`,
  `Bedrijfsauto`, `Motorfiets`, `Bromfiets`, `Aanhangwagen`.
- **Privacy: no plate lists.** The tools look up plates the user gives and count vehicles; they never list plates by
  make, colour or owner. Do not work around this with `overheid_query`.
- **Parking:** `gemeente` is the area manager as RDW lists it, and ids are unique per manager, not nationwide. A
  gemeente's answer also has the areas of companies named after it (Parkeren Amersfoort BV) and of operators (Q-Park,
  Interparking), which sit under the operator's areamanagerid (e.g. 2449) with the gemeente id as areaid prefix
  (`344_P2`); `exploitant` names the manager.
- **Garages are not only `GARAGEP`:** many gemeenten register theirs as general parking (`PARKEREN`), together with
  lots and P+R. The tool tells them apart by name, so a garage with an unusual name can be in `onduidelijk` or
  missing; the list is not guaranteed to be complete. `soort: parkride` takes the P+R areas under `PARKEREN` too.
- **Merging is by name:** a site registered under two different names stays two rows, so summed
  capacities are an upper estimate. `soort: alle` merges nothing.
- **Some operator areas are not found by gemeente:** some P+R of Nederlandse Spoorwegen (own prefix `2199_`)
  and a few garages under the id of a gemeente that no longer exists. When a site is missing, ask for the operator
  (`gemeente: Nederlandse Spoorwegen`).
- **No zones is not free parking:** many gemeenten register no paid or permit zones with RDW, or register them under
  codes of their own (`BEWONERP`, `VERGUNALG`, `BLAUWEZ`, `BZONE`): `soort: alle` with `zoek` lists those. Zones carry
  no tariffs or hours in this tool.
- **Live data covers part of the facilities:** in most gemeenten none or a few publish. A facility can also report live
  elsewhere while RDW does not list it (P+R Kralingse Zoom in Rotterdam).
- Some areas have no shape or entrance and so no location. Ended areas are left out unless `ookBeeindigd`; they mostly
  have no current shape.
- Counts over the whole register can take up to a minute when the server is slow; the tools wait for it.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Socrata SODA, keyless (an `X-App-Token` header is
optional). Put the user's plate in place of the example `AB12CD`. Plates are stored uppercase without dashes; every
value comes back as a string.

| Need | Request |
|---|---|
| Vehicle by plate | `https://opendata.rdw.nl/resource/m9d7-ebf2.json?kenteken=AB12CD` |
| Fuel and emissions of that plate | `https://opendata.rdw.nl/resource/8ys7-d773.json?kenteken=AB12CD` |
| Teslas per first-registration year | `https://opendata.rdw.nl/resource/m9d7-ebf2.json?$select=date_extract_y(datum_eerste_toelating_dt) as jaar,count(*) as aantal&$where=merk='TESLA' AND voertuigsoort='Personenauto'&$group=jaar&$order=jaar` |
| Electric registrations by hybrid class | `https://opendata.rdw.nl/resource/8ys7-d773.json?$select=klasse_hybride_elektrisch_voertuig,count(*) as aantal&$where=brandstof_omschrijving='Elektriciteit'&$group=klasse_hybride_elektrisch_voertuig` |
| Current APK expiry of a plate (not the history) | `https://opendata.rdw.nl/resource/vkij-7mwc.json?kenteken=AB12CD` |
| APK inspection history of a plate (empty until the first APK) | `https://opendata.rdw.nl/resource/sgfe-77wx.json?kenteken=AB12CD&$order=meld_datum_door_keuringsinstantie%20DESC&$limit=20` |
| Parking: gemeente id by name | `https://opendata.rdw.nl/resource/2uc2-nnv3.json?$where=areamanagerdesc like 'Utrecht%'` |
| Parking: garages of a gemeente (under `PARKEREN` also lots and P+R: check the name) | `https://opendata.rdw.nl/resource/mz4f-59fw.json?$where=(areamanagerid='344' OR starts_with(areaid,'344\_')) AND usageid in ('GARAGEP','PARKEREN')` |
| Parking: name, start and end of those areas | `https://opendata.rdw.nl/resource/adw6-9hsg.json?areamanagerid=344` |
| Parking: capacity and max height | `https://opendata.rdw.nl/resource/b3us-f26s.json?areamanagerid=344` |
| Parking: shapes of zones (WKT, lon lat; a current row has no `enddatearea` or a later one) | `https://opendata.rdw.nl/resource/nsk3-v9n7.json?areamanagerid=344&$limit=5000` |
| Parking: entrances of garages and P+R | `https://opendata.rdw.nl/resource/c653-u9z2.json?areamanagerid=344&$limit=5000` |
| Parking: position of entrances (by `entranceexitid`) | `https://opendata.rdw.nl/resource/k3dr-ge3w.json?$where=locationreferencetype='I-O' AND locationreference in ('1','2')` |
| Parking: NPR ids of a gemeente's areas (`uuid`) | `https://opendata.rdw.nl/resource/mz4f-59fw.json?$select=areaid,areaname,uuid&areamanagerid=344` |
| Parking: free spaces of one facility now (401 or 404: no public data) | `https://npropendata.rdw.nl/parkingdata/v2/dynamic/<uuid>` |

- Encode the query (`curl -G --data-urlencode`). Never use a leading wildcard (`like '%x%'`) or an ungrouped count
  on `m9d7-ebf2`: both scan 17 million rows and take a minute or more.
- In `starts_with` and `like`, `_` and `%` are wildcards; put a backslash before them to match the character itself.
- A wrong column name is a 400 `query.soql.no-such-column`; Socrata has no joins.
- Cite the dataset page `https://opendata.rdw.nl/d/<id>`.
