---
name: bodem
description: "Soil, groundwater, subsurface and heights at a place in the Netherlands, from the BRO (Basisregistratie Ondergrond) and the AHN (bodem_* tools): soil type, groundwater depth (GHG, GLG, GVG, grondwatertrap), ground height in m NAP, how high a building or tree is, measured levels of monitoring wells (peilbuis), drillings with their layers, nearby CPTs (sonderingen), TNO's 3D model GeoTOP (clay, peat, sand), and download links of the AHN point cloud (LAZ). Use whenever the user asks what is in the ground, how high the groundwater is or how tall a building is, even when BRO isn't named (\"welke grondsoort zit onder dit adres\", \"klei, veen of zand\", \"grondwaterstand in de buurt\", \"hoe hoog komt het grondwater\", \"sonderingen en boringen bij\", \"maaiveldhoogte t.o.v. NAP\", \"hoe hoog is dit gebouw\", \"what soil type is under this address\"). Not for river or sea levels (rws), building facts and parcels (pdok), maximum building height (omgevingswet), soil pollution data (overheid-data), or foundation and building advice."
---

# BRO (soil, groundwater, subsurface)

Source: the Basisregistratie Ondergrond (BRO): drillings, cone penetration tests (CPTs) and groundwater wells that
government bodies delivered, plus the soil map 1:50,000, the groundwater depth model and the height models of the ground and the surface (AHN)
published through PDOK. No key. Attribution: repeat the `bron` of the block you use. The soil map and the groundwater
model are CC BY 4.0 and name "Wageningen Environmental Research (2025)"; the AHN heights are CC0, the AHN point cloud has a
`licentie` per file; drillings, CPTs and wells are
BRO (CC0).

GeoTOP (`bodem_geotop`) has two statements about its use. The [national register](https://www.nationaalgeoregister.nl/geonetwork/srv/dut/catalog.search#/metadata/7D35598D-DFBF-C64D-0F1A-92A80A45EB14)
lists it as CC0 without restrictions. The file that the tool reads, on www.dinodata.nl, refers to www.dinoloket.nl, and the
[disclaimer there](https://www.dinoloket.nl/disclaimer) allows personal, non-commercial use, otherwise prior written
permission of TNO. That disclaimer is for www.dinoloket.nl and says that other TNO websites can have other terms.
Repeat the `voorwaarden` of the answer, name both when the user asks about reuse, and do not judge which one holds.

Never quote figures from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `publiek.broservices.nl`, `api.pdok.nl` or
   `service.pdok.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/bodem.md

## When to use

- Soil type, groundwater depth class or ground height at one address or point → `bodem_place`
- How high the building or tree at a point is → `bodem_place` (`oppervlak`)
- Which drillings, CPTs or monitoring wells lie near a place → `bodem_nearby`
- Measured groundwater levels over time of one well → `bodem_groundwater`
- The layers of one drilling → `bodem_drilling`
- Clay, peat and sand per layer under the spot itself, as TNO models it (GeoTOP) → `bodem_geotop`
- The laser points of the AHN themselves (puntenwolk, LAZ), to download → `bodem_pointcloud`
- Not this source: river, lake and sea levels → `rws`; bouwjaar, size, parcel → `pdok`; how high one may build → `omgevingswet`; soil pollution → not in the
  `bodem_*` tools, look for a dataset with `overheid-data`; foundation or building advice → no source gives that, say so

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Soil map, groundwater model, ground height and the height of a building or tree at a point | `bodem_place` | `locatie` (address with number, or `lat,lon`) |
| Investigations and wells nearby, nearest first (wells: running series first, those without measurement dates last) | `bodem_nearby` | `locatie`, `soort` (`sondering`, `boring`, `put`), `straalM` (default 500, put 1000, max 3000), `minDiepteM`, `vanaf` (sondering, boring), `reeksVanaf` (put), `limit` |
| Levels of one well series | `bodem_groundwater` | `gld`, `van`, `tot`, `per` (`jaar` default, `maand`, `dag`) |
| Layers of one drilling | `bodem_drilling` | `bhr`, `register` (`BHR-GT`, `BHR-P`, `BHR-G`, as `bodem_nearby` gives it; optional) |
| Modelled layers at a point (GeoTOP, experimental) | `bodem_geotop` | `locatie`, `diepteM` (default 30, max 160) |
| Download links of the AHN laser points | `bodem_pointcloud` | `locatie` |

There is no raw tool: use `overheid_get` for anything else.

## What `bodem_place` answers

`locatie`, `punt`, then four blocks, each with its own `soortGegeven`, `bron`, and the WMS that was read (`dienst`, `lagen`):

| Block | Keys |
|---|---|
| `bodem` (`kaart`) | `schaal`, `dieptebereikM`, `waarde` (rows of `code`, `naam`; `profiel` when it says more than `naam`; `profielCode` when that profile belongs to another code; `naamHoortBijCode` when the name covers only that part of the code), or `waarde` null with `reden` |
| `grondwater` (`model`) | `celM`, `ghgCmOnderMaaiveld`, `glgCmOnderMaaiveld`, `gvgCmOnderMaaiveld`, `grondwatertrap`, `gtCode`, `ofDieper`, `reden` |
| `maaiveld` (`meting`) | `mNAP`, `reden`, and `omgeving` (`afstandM`, `minMNAP`, `maxMNAP`, and `metWaarde` of `gevraagd` points with a height) when there is no height at the point |
| `oppervlak` (`meting`) | The surface with buildings, trees and bridges: `mNAP`, or null with `reden`. Height above ground: `bovenMaaiveldM` with `maaiveldVan` `punt` (ground at the point itself), or `bovenMaaiveldMinM` and `bovenMaaiveldMaxM` with `maaiveldVan` `omgeving` (the ground at 25 m around it, as under a building) |

A block with `fout` could not be read: that is not "no data". A layer that failed within `grondwater` has no key at all.
`melding` appears when every map is empty (outside the Netherlands or at sea). Keys in `ofDieper` hold the cap: that
value or deeper.

## What `bodem_geotop` answers

One column of a 3D model with cells of 100 x 100 x 0.5 m, from the top down.

| Key | Meaning |
|---|---|
| `model` | `versie`, the cell (`cel`, RD) and the base of the model (`onderkantMNAP`) |
| `bovenkantMNAP` | Top of the column: the ground level that `vanM` and `totM` count from; in open water the water bottom |
| `gevraagdeDiepteM`, `bereiktM` | Depth asked, and the depth that the column has |
| `lagen` | `vanM`, `totM` (below the top), `vanMNAP`, `totMNAP`, `grondsoort`, `eenheid` (geological unit), `kansMinPct`, `kansMaxPct` (chance of the class shown), `onzekerheidGrondsoort`, `onzekerheidEenheid` (0 low, 1 high; the second can exceed 1), `waarschijnlijker`, `waarschijnlijkerPct` (another class with a higher mean chance over the layer, else null) |
| `eenheden` | Name per unit code |
| `perGrondsoort` | Metres per class down to `bereiktM` |
| `reden` | Why there is no column: outside the grid, or not modelled here |
| `voorwaarden`, `bron` | Terms and citation: repeat them; TNO's own form ends with "geraadpleegd op dd-mm-jjjj" |

## What `bodem_pointcloud` answers

Links to the official files of the square kilometre around the point, never the points themselves.

| Key | Meaning |
|---|---|
| `tegel` | The square in RD metres: `naam` (its south-west corner), `xVan`, `xTot`, `yVan`, `yTot` |
| `bestanden` | Newest first: `versie` (AHN6 to AHN2), `gevlogen` (years of the flights), `grootteMB`, `licentie`, `link` |
| `nietGevonden` | Versions that have no file here |
| `fout` | Files that could not be checked: not the same as absent |

## Workflow

**Soil type under an address:** `bodem_place`. Quote the code and name of the soil map, and say it is a map unit at
1:50,000 to about 1.2 m, not a sample of that garden. In built-up area the map has no soil: offer the nearest drilling
(`bodem_nearby` with `soort` `boring`) as a measurement elsewhere.

**How high is this building or tree:** `bodem_place`, block `oppervlak`. Give the height above ground, say that it is the
height of one cell of 0.5 m, and which ground was subtracted (`maaiveldVan`; for `omgeving` also at how many points).
- An address is one point in the building, often not its highest part. For a tower or a tree, use the `lat,lon` of the
  spot itself, and try a few points when the top matters.
- No height above ground, as in the middle of a large block: call `bodem_place` at a point in the street beside it and
  subtract that `maaiveld.mNAP`. Say so in the answer.

**The point cloud of a place:** `bodem_pointcloud`. Give the link of the version that fits (the newest, unless the user
compares years), its size, flight years and licence: AHN5 and AHN6 are CC BY 4.0 and need the name of the AHN.
- The files are COPC (a LAZ file that can be read in parts). With PDAL, `readers.copc` takes the link as `filename` and
  a box in RD as `bounds`, for example `([92700, 92800], [436400, 436500])`, and fetches only that part.
- Points show what one height per cell cannot, such as a narrow tower under a wide roof. For one height, use
  `bodem_place`: it reads AHN4, so a newer version of the points can differ from it.
- Only for one or a few places: the server stops answering an address that asks too much. The tool therefore allows about
  8 new places in 5 minutes and then says "try again later". Do not get round that with the CLI or with own requests. For
  a whole area, give the names by pattern and say that they are not checked. `x` and `y` are the south-west corner of the
  square kilometre in RD, in six digits (`092000_436000`), after `https://basisdata.nl/hwh-ahn/`: AHN2 to AHN5
  `AHN5_KM/01_LAZ/AHN5_C_x_y.COPC.LAZ` (the number twice), AHN6 of 2025 `AHN6/01_LAZ/AHN6_2025_C_x_y.COPC.LAZ`, AHN6 of
  2026 `AHN6/01_LAZ/AHN6_2026_C_x_y.COPC.LAZ` with `x` without its leading zero (`92000_436000`).

**How high does the groundwater get:** `bodem_place` for GHG, GLG, GVG and grondwatertrap (model). For measured
values, `bodem_nearby` with `soort` `put`, then `bodem_groundwater`. Report map or model and measurement apart.

**How groundwater changed at the nearest well since 2020:** `bodem_nearby` with `soort` `put` and
`reeksVanaf` `2020-01-01`, then `bodem_groundwater` with `van` `2020`. Prefer a row with `ondiepste` true for the
water table. Compare complete years (`onvolledig` false) or the same months only. If no series reaches back, the answer
lists the nearest running ones with their registered start dates: for the one or two you name, say from when the levels
start (`reeksVan` of `bodem_groundwater`), and that the change since 2020 cannot be read from them.

**What is in the ground to 30 m:** two answers, and say which one you give.
- Measured, nearby: `bodem_nearby` with `soort` `boring` and `minDiepteM` 30, then `bodem_drilling`. Say it is a
  measurement at the stated distance, not the ground under the house. If nothing reaches 30 m, `diepste` is the deepest
  one in the circle: raise `straalM`.
- Modelled, at the spot: `bodem_geotop`. Say it is a model and name its version and terms, and offer the nearest drilling
  as the measurement. Compare the two in m NAP, not in depth below ground.

**Drillings and CPTs nearby:** `bodem_nearby` with `soort` `sondering` or `boring`; report distance, final depth, date
and id. `vanaf` keeps the recent ones. Every row of `bodem_nearby`, wells included, has `lat` and `lon`.

## Interpreting results

- **Map, model, measurement:** `soortGegeven` says which. The soil map is a `kaart`, GHG/GLG/GVG a 50 m `model`, wells,
  drillings and CPTs a `meting`. Never carry a value over from a measurement or a neighbour to the address.
- **GeoTOP** is a `model` of 100 m cells, without other data not suited for one street or building. The class shown is not
  always the most likely one: `waarschijnlijker` names a likelier class for the layer as a whole, and null does not rule
  one out for a part of it. 100 % or uncertainty 0 does not make a cell certain. The areas Zuid-Holland, Noord-Holland
  and Rivierengebied do not yet meet the BRO's quality rules (v1.6.1).
  Antropogeen (made ground) has no chances. A layer of `eenheid` without a name keeps its number.
- **Units and reference:** `cm` below ground level (maaiveld) is not m NAP. Convert between them only with a ground
  level the answer states; never with an assumed one.
- **GHG and GLG** are long-term averages of the three highest or lowest levels of a year, not extremes. The water can
  come higher in a wet period.
- **254 cm** is the highest value the model raster gives: report it as "254 cm or deeper".
- **Grondwatertrap** is a class from Ia (groundwater close to the surface all year) to VIIId (deep), from the same model.
- **No value:** the groundwater model covers the unpaved, unbuilt land: built-up area, roads, open water, deep
  groundwater, verges or landfill give no value. "Bebouwd gebied" and "Water" come from the soil map. The AHN
  ground model has no value under buildings, bridges and dense trees, or on water; a nearby range is shown apart.
- **`oppervlak`** is one cell of the AHN surface model: a plant room, a lower roof or a tree over the point changes it,
  and the model does not say what stands there. A cell mixes the laser hits in it, so an open tree crown can read lower.
  It is AHN4, flown in 2020-2022: what was built later is missing (0 m above ground can be a newer building), and what
  was demolished later is still in it. It is never the official or the maximum building height.
- **Screen depth:** a deep screen measures a head (stijghoogte), not the water table. Tubes of one well can differ by
  metres. `ondiepste` compares all tubes within 5 m.
  `gemCmOnderMaaiveld` appears only for the shallowest tube with a mean level near its screen. Pumping and
  tide are not recorded.
- **`eersteMeting`, `laatsteMeting`, `loopt`** in `bodem_nearby` (and so `reeksVanaf`) follow the registered dates of a
  series, which also count control measurements and rejected or undecided values. Levels can start years later, end years
  earlier or be absent. `reeksVan` and `reeksTot` of `bodem_groundwater` give the first and last day with a level, with
  possible gaps in between: check them and the rows before promising a period. A series without dates usually has no
  measurements at BRO (yet): it is listed last and counted in `zonderMeetdatum`, not in `nietMeerLopend`. Take a row that
  has dates; when there is none, raise `straalM`.
- **voorlopig** values are unchecked and can hold sensor spikes. `grenswaarde` marks a value that is only a bound.
- **IMBRO/A** means delivered under relaxed quality rules, meant for archive data (also seen on recent dates): details
  may be missing.
- **Height 0.00** (or method `onbekend`) can be a filled-in value, not a measured height.
- Drilling depths are metres below the reference point (usually maaiveld). The groundwater level in a drilling is the
  one met on that day. `grondwaterInProfiel`, when present, is a GHG and GLG the describer estimated from the colour and
  rust stains of the soil: no measured level, and not the model of `bodem_place`.
- **A postcode** is answered for one of its addresses: `opmerkingen` names it. Ask for the house number.

## Gotchas

- **More than 2000 objects in a circle is refused**, never cut: lower `straalM` (dense cities: a few hundred metres).
- **CPT curves are not read**: give the object link.
- **`bodem_geotop` is experimental:** TNO gives no service level for its server. When it fails, use the drillings; the
  other tools do not need it. About 71 % of the country is modelled: not parts of
  Flevoland, the east and the north, nor South Limburg.
- **Not covered:** soil pits (SFR).
- The BRO holds what was delivered to it, so no hit does not mean nobody ever investigated there. Point to
  https://www.broloket.nl and, for more, https://www.dinoloket.nl (TNO).
- A drilling id does not tell its register; `bodem_drilling` tries them in turn.
- No advice on foundations, building, drainage or pollution: an engineering firm does that.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). No key. BRO answers XML, PDOK JSON. Cite the BRO id and
the request URL, and attribute "Wageningen Environmental Research (2025)" for the soil map and the groundwater model
(CC BY 4.0); 255 in the model means no value. GeoTOP: `lithok` 0 made ground, 1 peat, 2 clay, 3 clayey sand, sandy clay or
loam, 5 fine, 6 medium, 7 coarse sand, 8 gravel, 9 shells, -127 no data.

| Need | Request |
|---|---|
| Geotechnical drillings in a circle (`radius` in km) | POST `https://publiek.broservices.nl/sr/bhrgt/v2/characteristics/searches` with JSON `{"area":{"enclosingCircle":{"center":{"lat":52.0907,"lon":5.1214},"radius":0.5}}}` |
| One drilling object | `https://publiek.broservices.nl/sr/bhrgt/v2/objects/BHR000000378640` |
| Levels of one groundwater series (CSV; also do the next request) | `https://publiek.broservices.nl/gm/gld/v1/seriesAsCsv/GLD000000013726?asISO8601=JA&filterOnStatusQualityControl=goedgekeurd,nogNietBeoordeeld,onbekend` |
| The rejected and undecided values of that series, to drop from it | `https://publiek.broservices.nl/gm/gld/v1/seriesAsCsv/GLD000000013726?asISO8601=JA&filterOnStatusQualityControl=onbeslist,afgekeurd` |
| One series with its registered dates and tube (GeoJSON) | `https://api.pdok.nl/tno/bro-grondwatermonitoring-in-samenhang-karakteristieken/ogc/v1/collections/gm_gld/items?f=json&bro_id=GLD000000013726` |
| Soil map at RD 140000.25,455000.25 (gives Rn44C) | `https://service.pdok.nl/tno/bro-bodemkaart/wms/v1_0?service=WMS&version=1.3.0&request=GetFeatureInfo&layers=soilarea&query_layers=soilarea&styles=&crs=EPSG:28992&bbox=140000.235,455000.235,140000.265,455000.265&width=3&height=3&i=1&j=1&info_format=application/json` |
| GeoTOP column at RD 121400,487300 (mind TNO's terms; index = (x - 13600) / 100 and (y - 338500) / 100, rounded down; from -50 m NAP up, 0.5 m a step) | `https://www.dinodata.nl/opendap/GeoTOP/geotop.nc.ascii?x%5B1078%5D,y%5B1488%5D,strat.strat%5B1078%5D%5B1488%5D%5B0:1:312%5D,lithok.lithok%5B1078%5D%5B1488%5D%5B0:1:312%5D` |
| Ground height at the same point (m NAP) | `https://service.pdok.nl/rws/ahn/wms/v1_0?service=WMS&version=1.3.0&request=GetFeatureInfo&layers=dtm_05m&query_layers=dtm_05m&styles=&crs=EPSG:28992&bbox=140000.235,455000.235,140000.265,455000.265&width=3&height=3&i=1&j=1&info_format=application/json` |
| Surface with buildings and trees at the same point (m NAP; minus the ground height is the height above ground) | the same request with `dsm_05m` in `layers` and `query_layers` |
| Size of one AHN point cloud file (one HEAD, never a series; name = south-west corner of the square kilometre in RD; 403 for a file that does not exist, but also when the server refuses you: check with a file that exists, as this one) | `https://basisdata.nl/hwh-ahn/AHN5_KM/01_LAZ/AHN5_C_092000_436000.COPC.LAZ` |
| GHG at the same point (cm below ground) | `https://service.pdok.nl/tno/bro-model-grondwaterspiegeldiepte/wms/v2_0?service=WMS&version=1.3.0&request=GetFeatureInfo&layers=bro-grondwaterspiegeldieptemetingen-GHG&query_layers=bro-grondwaterspiegeldieptemetingen-GHG&styles=&crs=EPSG:28992&bbox=140000.235,455000.235,140000.265,455000.265&width=3&height=3&i=1&j=1&info_format=application/json` |

- Other registers: `sr/cpt/v1`, `sr/bhrg/v3`, `sr/bhrp/v2`. More than 2000 hits is a 400 with a `rejectionReason`; an
  id in the wrong register too.
- The CSV takes no period: cut it yourself. Columns are preliminary, assessed, control and unknown values: leave control
  out. The status filter only empties the assessed column, so the preliminary value of a rejected measurement stays in:
  drop every time stamp that the second request lists, and an equal preliminary value exactly one hour later (a copy
  in summer time).
- Make the WMS box tiny (0.01 m pixels): a wide box can read the neighbouring cell.
