---
name: politie-data
description: Dutch police open data (politie_* tools) — the Politie open data registers (data.politie.nl, CBS-hosted OData on dataderden.cbs.nl) plus api.politie.nl, with CBS population for per-inwoner rates and PDOK for addresses and boundaries. Use whenever the user asks about geregistreerde misdrijven/crime figures, aangiften, woninginbraak, fietsendiefstal, geweld, fraude, cybercrime, overlast (verwarde personen, jeugd, drugs), ophelderingspercentages, politie reactietijden/Prio 1, how safe an address or buurt is, crime maps, opsporingsberichten/gezochte personen, vermiste personen, politienieuws, wijkagenten or politiebureaus — even if phrased casually ("hoeveel inbraken in mijn buurt", "is criminaliteit in Utrecht gestegen", "veiligste gemeente van Gelderland", "wie is de wijkagent op de Dam", "hoe snel is de politie ter plaatse in Tholen", "make a crime map of Amsterdam").
---

# Politie open data

Sources (all public, no key):
- **Statistics**: the 12 tables of catalog `Politie` on `https://dataderden.cbs.nl` (data.politie.nl is only the
  viewer). OData **v3**. Police registration (BVI), updated monthly on the 15th.
- **Live**: `https://api.politie.nl` — gezocht, vermist, nieuws, wijkagenten, politiebureaus.
- **Context**: CBS StatLine (population, gemeente → provincie/veiligheidsregio/politie-eenheid; the same data the
  `cbs-data` skill uses) and PDOK (`api.pdok.nl` address lookup, `service.pdok.nl` boundaries). The tools fetch these
  themselves.

Never quote figures from memory — query them.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/politie.md

## Tools

| Question | Tool call |
|---|---|
| Crime in a place/period, by type | `politie_crimes` regions `"Amsterdam,Rotterdam"`, category `"woning"`, period `"2025"` |
| Same for wijk / buurt / woonplaats | `politie_crimes` regions `"Jordaan"`, period `"laatste:3"` · regions `"BU0363AD01"` · regions `"Aalsmeerderbrug"` |
| Overlast (verward persoon, jeugd, …) | `politie_nuisance` regions `"Utrecht"`, category `"alle"`, period `"2025"` |
| Police response times (Prio 1) | `politie_response_times` regions `"Tholen"`, period `"2025"` |
| Ophelderingen (RE + NL only) | `politie_clearance` regions `"NL01"`, period `"2023"` |
| Long-term trend + % change | `politie_trend` regions `"Utrecht"`, category `"woning"`, from `"2015"` |
| Seasonality (which months are busy) | `politie_trend` category `"woning"`, perMaand true (national; years 5 by default) |
| This year so far vs last year | `politie_year_to_date` regions `"Amsterdam"` (category `"fiets"`) · rolling 12 months: rolling true |
| What crime dominates somewhere | `politie_breakdown` region `"Jordaan"`, period `"2025"` |
| Top/bottom areas | `politie_ranking` level `"buurt"`, within `"Amsterdam"`, period `"2025"` · level `"gemeente"`, category `"woning"` |
| Biggest risers/fallers | `politie_ranking` category `"woning"`, period `"2025"`, compareTo `"2024"`, minBase 50 |
| Worst response times | `politie_ranking` dataset `"reactietijd"`, topic `"relatief"`, period `"2025"`, ascending true |
| Find codes | `politie_find_region` query `"centrum"`, level `"wijk"`, gemeente `"Utrecht"` · `politie_crime_types` query `"inbraak"` |
| Per inwoner (fair comparison) | add perInhabitant true to `politie_crimes`, `politie_nuisance`, `politie_trend`, `politie_year_to_date`, `politie_ranking`, `politie_geojson`: `politie_ranking` within `"Gelderland"`, period `"2025"`, perInhabitant true |
| Rank inside a provincie/eenheid | `politie_ranking` within `"Utrecht (PV)"` · within `"Amsterdam (RE)"` · within `"VR13"` |
| How safe is this address/buurt | `politie_neighbourhood_profile` location `"Oudegracht 99, Utrecht"` (buurt vs wijk vs gemeente per 1000, top crimes, overlast, wijkagent) |
| Address → codes, hierarchy, inwoners | `politie_address` location `"3511AB"` · `politie_area` region `"Utrecht"` · region `"Amsterdam (RE)"` |
| Map data (GeoJSON) | `politie_geojson` level `"buurt"`, within `"Amsterdam"`, category `"woning"`, period `"2025"`, perInhabitant true (maxFeatures, precision); plain boundaries without figures: `dutch_data_map` |
| Wanted / missing persons | `politie_wanted` near `"Eindhoven"`, radiusKm 5 · `politie_wanted` type `"nationale-opsporingslijst"` · `politie_missing` · `politie_case` uuid `"<uuid>"` |
| Police news | `politie_news` query `"inbraak"`, near `"Utrecht"`, radiusKm 10, from `"2026-11-01"` |
| Wijkagent / police station | `politie_community_officer` location `"Dam 1, Amsterdam"` · `politie_stations` location `"3511AB"` |
| Tables, latest period, next update | `politie_tables` · `politie_table_info` table `"47013NED"` · `politie_methodology` table `"47013NED"`, section 1 |
| Anything else (raw OData) | `politie_raw` table `"47013NED"`, entity `"TypedDataSet"`, params `{"$filter": "…", "$select": "…"}` (feed true for > 10 000 rows) |

## Inputs

- `regions` / `region`: names or codes, comma-separated, one level per call (`GM0363`, `PV26`, `RE05`, `LD03`,
  `WP1182`, `WK0363AB`, `BU0363AD01`). "Utrecht" is the gemeente, `"Utrecht (PV)"` the province, `"Amsterdam (RE)"`
  the police unit; an ambiguous name ("Bergen") errors with the candidates. A wijk/buurt name used in several
  gemeenten ("Centrum") errors with the candidates and their gemeente: add the gemeente in brackets
  (`"Centrum (Alkmaar)"`, `"Centrum (GM0361)"`) or pass the code. A gemeente in brackets is searched, never a
  same-named region elsewhere: `"Rijswijk (Altena)"` is the wijk in Altena, not the gemeente Rijswijk (ZH.). A whole
  title wins first (`"Bergen (NH.)"`, `"Rijswijk (NB)"`). Default: Nederland (`NL01`). `level` resolves a bare name
  at one level (`"Utrecht"` + level `"provincie"` → `PV26`).
- `period`: `laatste` (default: latest month), `laatste:N` = the last N **months**, one row each (`laatste:12`; the
  cbs tools count `laatste:N` in years), `2025`, `2025-03`, `2020..2025`, `2025-01..2025-06`, comma lists. The current
  year sums its months so far and is labelled `2026 (t/m november)`; a summed period that misses months in the source
  (for any measure) is listed in `onvolledig`, and a percentage over summed months only uses months where both of
  its counts are known.
- `maxRows` (data tools, trend, year-to-date; default 2 500): regions × categories × periods above it are refused
  before fetching. Narrow (one category instead of `alle`, fewer months) or raise it. A nationwide buurt query over
  several months above 100 000 estimated rows is refused too: add `within` a gemeente or pick a complete year.
- `category`: name fragment (`woning`, `fiets`, `verward`), code (`1.1.1`, `E33`), code prefix (`1.4` = every violence
  type), comma list, or `alle`; default = the total `0.0.0`. `politie_ranking` and `politie_geojson` compare areas
  on ONE type: `alle` is the total there, and a prefix, list or fragment matching several types is refused with the
  candidates (rank each type separately). Their `soort` names the type ranked.
- `dataset` (trend, year-to-date, breakdown, ranking, geojson): `misdrijven` (default), `overlast`, `opheldering`
  (eenheden + NL only), `reactietijd` (Prio 1, per gemeente); `topic` picks the measure by key or title fragment:
  misdrijven `geregistreerde_misdrijven` (default), `aangiften`, `internetaangiften`; opheldering `ophelderingen`,
  `ophelderingen_pct`; reactietijd `totaal` (number of Prio 1 meldingen, default) or `relatief` (% on site within 15
  minutes). `politie_year_to_date` sums months, so it takes count topics only.
- `perInhabitant`: adds `inwoners` and per-1000 rates from CBS population on 1 January of the period's year (wijk/buurt:
  Kerncijfers wijken en buurten; eenheid, provincie, landsdeel: the sum of today's gemeenten). There is no population for woonplaatsen.
  The police tables file every year under today's gemeenten, so for years before a herindeling the inwoners of the
  gemeenten of then are summed; after a split (Haaren, 2021) the first year in today's borders is used. `bevolking`
  says when either happened or another year than the crimes' was used.
  `politie_trend` then computes the % change on the rate.
- Ranking/map fields (`politie_ranking`, `politie_geojson`): `within` takes a provincie (`"Gelderland"`,
  `"Utrecht (PV)"`), politie-eenheid (`"Amsterdam (RE)"`, `RE05`), landsdeel (`LD03`) or veiligheidsregio (`VR13`) for
  level gemeente, and a gemeente for wijk/buurt. `compareTo` uses the period syntax and adds `vorig`, `verschil`,
  `verschilPct` (ranked by change).
  When the two sides hold a different number of months (an incomplete year against a whole one), the longer year is
  cut to the same months (`2025 (t/m november)` in `periode`); where that can't be done the call is refused with a
  usable pair. Periods that overlap within one side (`2025,2025-03`) are refused, and so are identical sides; a month
  on both sides counts for both. An area with no numbers, or numbers for only some months, of a side is not ranked (on
  a map: no value) and is named in `onvolledig`. `minBase` (default 20): the minimum count in `compareTo` for a % change; for a
  percentage topic the minimum summed base (meldingen, misdrijven) of each period, shown as `basis`.
- `politie_trend` `from`/`to`: years, default the last 10 (from = latest − 9, not before the table's first year). The
  current, incomplete year is labelled `(t/m <maand>)` and gets no % change: "this year vs last year" is
  `politie_year_to_date` (January up to the latest month vs the same months a year earlier, or rolling 12 months).
- `politie_trend` perMaand true: the mean per calendar month over whole calendar years only (the current incomplete
  year is left out and named in `let`): `years` back from `to` (default 5, back from the latest whole year; fewer
  whole years than asked is said in `let`), or `from`..`to`; `from` with `years`, `years` without perMaand and a year
  that is not whole are refused. Per series only the years with all 12 months count (a month missing in some years
  would tilt it towards other years); the years left out are listed in `onvolledig`. `index` = month mean / mean of
  the month means × 100 (1 decimal); `indexPerDag` does the same per day, so February's 28/29 days don't read as a
  quiet month. 12 output rows per region and category count for maxRows. Counts only: a % topic and perInhabitant
  are refused (the index is already relative). Levels as the dataset has them (misdrijven and overlast down to
  wijk/buurt, misdrijven also woonplaats; opheldering RE + NL only); fewer than 100 cases behind a month mean is
  noise: listed in `kleineAantallen`.
- `location` / `near`: an address (`"Oudegracht 99, Utrecht"`), postcode with or without huisnummer (`"3511AB"`,
  `"3511AB 99"`), plaats, gemeente, GM/WK/BU code or `"lat,lon"`, geocoded with PDOK. `benadering: true` means only a
  fuzzy match was found: check the name before relying on it. In `politie_neighbourhood_profile` an area without
  figures has `misdrijven12m: null` (not 0), and `let` says when months are missing.

## Output

`politie_find_region` lists exact names first, then names that start with the query, then a later word, then
fragments; within each, gemeenten and larger regions before woonplaatsen, wijken and buurten. When more match than
`top` it returns `{totaal, let, regios}` instead of a list.

Data tools: `{tabel, bron, rijen: [{regio, code, soort, soortCode, periode, <measure>…}]}`. `politie_trend` returns
`reeksen[].jaren`
with `verschilPct`; with perMaand `reeksen[].maanden` = 12 rows `{maand, gemiddelde, perDag, index, indexPerDag,
jaren}` (`jaren` = years averaged; a month with no value in any year is null, the base is then the mean of the known
months, and the series is listed in `onvolledig`); `politie_year_to_date` sums only the months with a value (`null`
when none) and gives a `verschil`/`verschilPct` only when both sides have every month (the rest in `onvolledig`);
`politie_ranking` returns `ranking[]` with `rang`, `nu`, `per1000`, `vorig`, `verschilPct` and the thresholds applied
(`minimumInwoners`, `minimumBasis`). A percentage topic (`relatief`, `ophelderingen_pct`) over several periods is
the share of the summed counts, with that base in `basis`; never add percentages up.
`politie_crime_types` returns `{tabel, bron, soorten}`. `politie_geojson` feature properties: `code`, `naam`,
`waarde`, `inwoners?`, `per1000?`, `vorig?`, `verschilPct?`. With perInhabitant, wijk/buurt rates use the newest
Kerncijfers population for every period (`bevolking` says so). `politie_geojson` returns a FeatureCollection with
`metadata` (`features`, `featuresTotaal`, `zonderWaarde`, `precisie`); maxFeatures defaults to 50. `let` is a note to
pass on.

## Writing your own queries

Read [references/api.md](references/api.md) (limits + **filter bugs**), then
[references/tables.md](references/tables.md) (tables, dimensions, codes),
[references/recipes.md](references/recipes.md) (verified tool calls and raw queries) and
[references/sources.md](references/sources.md) (api.politie.nl, CBS population/hierarchy, PDOK).

Hard rules for `politie_raw` (each one is an error or silently wrong data otherwise):

- Keys are **space-padded**: `RegioS eq 'NL01  '`, `SoortMisdrijf eq '0.0.0 '` (width 6), `WijkenEnBuurten eq 'WK0363AB  '` (10). Unpadded → empty result, no error.
- **Only `eq`/`or` are reliable on dimensions.** `Perioden ge A and Perioden le B` silently drops the `le`; `startswith(Perioden,…)` can HTTP 500. List periods as OR-ed `eq` (179 terms is fine).
- ODataApi: ≤ 10 000 rows per query (else HTTP 500), no `$skip`, `$orderby` ignored, `$count` ignores `$filter`. More rows → feed true (pages of 10 000).
- A cut result has `afgekapt: true` and no total (dataderden gives no count): narrow the `$filter`, or `feed: true` with `$skip`; `let` gives the next `$skip`.
- Filters on topics (`Totaal_2 ge 1000`) are silently ignored: filter dimensions server-side, values client-side.
- Always filter on every dimension and `$select` the topics you need.

## Answering

- Cite table id + `bron` link, period, region code and whether a year is incomplete (`2026 (t/m november)`).
- Rank and compare with perInhabitant (per 1000 inwoners); absolute counts always put big cities and busy centres on
  top. City-centre/station buurten have few inhabitants, so their rates explode — mention it (minInhabitants).
- Attempts are included (moord/doodslag counts include pogingen). Unreported crime: the CBS victim survey, see
  `cbs-data`.
- Recent months get revised; vuurwerk 2025 is explicitly provisional.

## Related skills

- `cbs-data`: the victim survey (unreported crime), suspects and prosecution figures, and any non-crime statistics.
- `rechtspraak`: what courts decided in published criminal cases (`rechtspraak_search` area `["strafrecht"]`,
  summaryRegex `"<onderwerp>"`).
- `tweede-kamer`: moties, debates and Kamervragen about police and safety policy.
- `rws`: registered road accidents (BRON).
- `overheid-data`: other government data, e.g. a gemeente's own datasets.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Public, no key, JSON; URL-encode spaces and quotes if
your fetch tool doesn't. Behaviour, limits and filter bugs: [references/api.md](references/api.md); more requests in
[references/recipes.md](references/recipes.md) and [references/sources.md](references/sources.md).

| Need | Request |
|---|---|
| Tables of the Politie catalog | `https://dataderden.cbs.nl/ODataCatalog/Tables?$filter=Catalog eq 'Politie'&$select=Identifier,ShortTitle,Modified,Period&$format=json` |
| Dimensions and topics of a table | `https://dataderden.cbs.nl/ODataApi/OData/47013NED/DataProperties?$format=json` |
| Region / crime-type codes | `https://dataderden.cbs.nl/ODataApi/OData/47013NED/RegioS?$filter=substringof('utrecht',tolower(Title))&$select=Key,Title&$format=json` · `…/47013NED/SoortMisdrijf?$select=Key,Title&$format=json` |
| Crime per gemeente, one year | `https://dataderden.cbs.nl/ODataApi/OData/47013NED/TypedDataSet?$filter=(RegioS eq 'GM0363' or RegioS eq 'GM0599') and SoortMisdrijf eq '1.1.1 ' and Perioden eq '2025JJ00'&$select=RegioS,Perioden,GeregistreerdeMisdrijven_1&$format=json` |
| Wijk/buurt codes and data | `https://dataderden.cbs.nl/ODataApi/OData/47018NED/WijkenEnBuurten?$filter=substringof('jordaan',tolower(Title))&$select=Key,Title,Municipality&$format=json`, then `…/47018NED/TypedDataSet?$filter=WijkenEnBuurten eq 'WK0363AB  ' and SoortMisdrijf eq '0.0.0 ' and Perioden eq '2025JJ00'&$format=json` |
| Wanted persons near a point | `https://api.politie.nl/v5/gezocht?lat=51.44&lon=5.48&radius=5.0&maxnumberofitems=25&offset=0` |
| Police news | `https://api.politie.nl/v4/nieuws?query=inbraak&maxnumberofitems=25&offset=0` |

- The `politie_raw` hard rules above apply: padded keys, periods as OR-ed `eq` (`2025JJ00` year, `2025MM03` month), no
  `$orderby`/`$count`/topic filters.
- More than 10 000 rows → `https://dataderden.cbs.nl/ODataFeed/OData/<id>/TypedDataSet?…` and follow
  `odata.nextLink`.
- api.politie.nl: `radius` only 0.5, 2.0, 5.0, 10.0 or 25.0 (anything else = whole country); `maxnumberofitems` ≤ 25.
  Its CDN (Akamai) answers 403 to browser-like and unfamiliar User-Agents: plain `curl` and a tool name such as
  `dutch-data/0.1` get through.
- Cite the table id and the portal page `https://data.politie.nl/#/Politie/nl/dataset/<id>/table`.
