---
name: cbs-data
description: Query any CBS StatLine table (Statistics Netherlands open data, cbs_* tools) — search the ~6 000-table catalog, understand a table's dimensions, codes and measures, and fetch exactly the slice needed in as few requests as possible. Shortcuts for demographics (population by age, sex, year, provincie/gemeente), age pyramids, herkomst (country of origin), immigratie/emigratie, bevolkingsontwikkeling, Kerncijfers wijken en buurten and gebiedsindelingen (gemeente → provincie/COROP/GGD/veiligheidsregio). Use whenever the user asks for Dutch official statistics ("hoeveel inwoners heeft…", "aandeel 65-plussers per gemeente", "hoeveel immigranten kwamen er in 2024", "herkomst bevolking Rotterdam", "gemiddelde WOZ-waarde in mijn wijk", "welke gemeenten horen bij GGD Utrecht", "zoek een CBS-tabel over…", "CBS cijfers over werkloosheid/inkomen/woningen/inflatie/bbp/…", "how many people live in…", "population of Dutch municipalities"), even when CBS isn't named.
---

# CBS StatLine open data

Statistics Netherlands (CBS) publishes ~6 000 tables, public, no key.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/cbs.md

## Tools

| Question | Tool call |
|---|---|
| Find a table | `cbs_search_tables` query `"werkloosheid gemeente"` · query `"population age"`, english true · includeDiscontinued true · deep true (also searches descriptions) · catalog `"Politie"`. More title matches than `limit` (15), or description matches next to title matches: `{totaal, let, tabellen}` |
| What's in a table (dims, code counts, groups, measures) | `cbs_table_info` table `"85458NED"` → `cbs_codes` table `"85458NED"`, dimension `"Herkomstland"`, search `"turk"` · table `"37259ned"`, dimension `"Measure"`, search `"migratie"` |
| Any slice of any table | `cbs_query` table, filters `{"Dim": "values"}`, region, period, measures (unset dims → total code, latest period: the last whole year if the table has years, `let` names newer months) |
| Top/bottom N server-side | `cbs_query` table `"03759ned"`, filters `{"RegioS": "gemeenten"}`, period `"2025"`, measures `"M000352"`, top 10 (ascending true for the smallest) |
| Change between two periods, ranked (fastest growers) | `cbs_query` table `"03759ned"`, level `"gemeente"`, measures `"M000352"`, compareTo `"2015"`, top 10, sortBy `"verschil_pct"` (or `"verschil"`; ascending true for the biggest falls): one row per region with `waarde`, `vorige_waarde`, `verschil`, `verschil_pct`, all gemeenten in one call. Same on `cbs_population` (also with ageBands or gemiddeldeLeeftijd). Same frequency, compareTo the earlier; a % measure ranks on `verschil` in procentpunten. A null side sorts last (`let` counts them); herindelingen make merged gemeenten jump |
| Count per 1 000 inwoners, ranked (bijstand, bedrijfsvestigingen per gemeente) | `cbs_query` table `"82015NED"`, filters `{"UitkeringenInRelatieMetDeAOW": "10000"}`, level `"gemeente"`, period `"2026-06"`, measures `"D000203_1"`, perInhabitant true, top 10, minInhabitants 10000: rows get `inwoners` and `per1000`, `top` ranks per1000, all gemeenten in one call (+1 population request, cached). Counts only (eenheid aantal, euro, ha, with x 1 000 / mln / mld, or none): %, averages (gem., also when only the group title or CBS's presentation says so), distances, codes, years, relative and per-something measures are refused. Population of 1 January of the row's year (quarters/months: that year's), the nearest year when 03759ned lacks it (`let` says so); wijk/buurt: the newest Kerncijfers (`let` names its year). `top`/sortBy per1000 rank one period. Ranking a level (level, `GM*`, group) leaves out gemeenten under 5 000 (wijk/buurt 500) inwoners unless minInhabitants says otherwise; listed regions always stay. With compareTo, per1000 is compared between the periods, with `inwoners` and `vorige_inwoners` |
| Totals per veiligheidsregio / GGD-regio / arbeidsmarktregio / COROP / provincie from gemeente rows | `cbs_query` table `"03759ned"`, measures `"M000352"`, period `"2025"`, aggregateTo `"veiligheidsregio"` (or `ggd`, `arbeidsmarktregio`, `corop`, `provincie`): one row per region with `aantalGemeenten` and the sums, all gemeenten in one call (+ up to 8 Gebieden in Nederland requests the first time per year, then cached). Each period uses its own year's indeling, from 1996 on (earlier years are refused; years without the asked region type give no rows and a note naming them, refused only when no selected year has it; with compareTo or trend a region present in only one period keeps its row with one side empty and is named in the note only, no structured field; gemeenten merged later still count for their old region; a year beyond the newest table takes the nearest, a table without periods its title year). Counts only (the perInhabitant rule: several count measures may be summed at once). A region with a gemeente without value (secret, missing, outside `within`) is null and `aggregatie.ontbrekend` names it; gemeenten outside the indeling are in `aggregatie.nietIngedeeld`. Leave region out (all gemeenten) or use `within`; other levels are refused. `top` ranks the sum (one period), perInhabitant divides by the summed inwoners of the members, compareTo pairs the regions' sums: a region whose area changed between the periods (a gemeente moved in or out, or merged across the region border; mergers inside a region don't count, from 03759ned's herindelingen) is in `aggregatie.ledenGewijzigd` (also for trend rows): part of its change is the boundary. maxRows counts gemeente rows; countOnly adds `gebiedenRequests`: up to 8 requests the first time per year, then cached; countOnly's number is an upper bound |
| Gemeenten in a provincie / GGD / veiligheidsregio | level `"gemeente"`, within `"Utrecht (PV)"` · within `"VR13"` · within `"GGD Regio Utrecht"` |
| Wijken/buurten of a gemeente | level `"buurt"`, within `"Utrecht"` |
| Size before fetching (0 requests) | `cbs_query` … countOnly true. Results above maxRows (default 2 500) are refused, also by the shortcuts (`cbs_population`, `cbs_age_pyramid`, `cbs_origin`, `cbs_migration*`, `cbs_neighbourhood`): narrow or raise it. A `top` on a v3 table (dataderden) ranks after fetching every row, so it still counts the full selection |
| Population by age band / sex / year (bands get `pct`) | `cbs_population` regions `"Utrecht,Amersfoort"`, period `"2015..2025"`, ageBands `"0-17,18-64,65+"` (sex `"v"`) · ranking: level `"gemeente"`, ageBands `"65+"`, top 10, sortBy `"pct"`. `0-17` and `0 t/m 17` include 17; `0 tot 18` (CBS style) = 0-17; bands may overlap (`65+,80+`); a band listed twice counts once |
| Gemiddelde (or median) leeftijd per gemeente / provincie (CBS publishes none per gemeente) | `cbs_population` level `"gemeente"`, gemiddeldeLeeftijd true: one row per region with `gemiddeldeLeeftijd` and `mediaanLeeftijd`, computed from the single years (all 342 gemeenten in one call) · youngest 10: top 10, ascending true. Not per wijk/buurt: 03759ned stops at gemeente |
| Age pyramid | `cbs_age_pyramid` regions `"Zeeland"`, bandWidth 5 |
| Herkomst (country of origin) + share | `cbs_origin` regions `"Rotterdam"` (detail true, byBirthCountry true, countries `"Turkije,Marokko"`) |
| Births, deaths, immigration, emigration, moves, growth | `cbs_migration` regions `"Amsterdam"`, period `"2015..2025"` |
| Immigration by geboorteland / nationaliteit | `cbs_migration_by_country` period `"2024"` (detail true) · by `"nationaliteit"` |
| Neighbourhood profile (inwoners, leeftijd, herkomst, WOZ, inkomen, …) | `cbs_neighbourhood` areas `"Jordaan"` · areas `"Binnenstad"`, within `"Utrecht"` · areas `"BU0363AD01"` |
| Rank wijken/buurten (falls back to an older table if the newest has no values yet) | `cbs_neighbourhood` within `"Utrecht"`, level `"buurt"`, rankBy `"Gemiddelde WOZ-waarde van woningen"`, top 10 |
| Gemeente → provincie, COROP, GGD, VR, arbeidsmarktregio … / members of a region | `cbs_region` name `"Utrecht"` · name `"Utrecht (PV)"` · name `"VR13"` · year `"2005"` (any year from 1996) |
| Methodology | `cbs_methodology` table `"37259ned"` (lists `secties`) → section 1 |
| Raw OData | `cbs_raw` path `"CBS/03759ned/Observations"`, params `{"$filter": "…", "$select": "…"}` (no `$top` given: `$top=limit+1` is added; `afgekapt` marks a cut-off; v3 hosts show at most 9 999 rows; a cut result has `totaal` on v4 when params have a `$filter` (none on v3), and `let` says how to go on: `$skip` (v4 needs a fixed `$orderby`), a narrower `$filter`) |

Selections: `region`/`regions` wins over `level`/`within`; `within` without `level` lists gemeenten (of a COROP, GGD or veiligheidsregio: as in the period's year; for several years those of the first and last year plus the ones that existed in between, which `let` says; a region the first year lacks: the last year's gemeenten and their predecessors); a group title like
`@Utrecht (PV)` errors when several groups share it. `laatste:N` = the last N periods counted in **years** unless
suffixed (`laatste:12m` months, `laatste:4k`/`4q` quarters; a table without years: its last N periods); period codes
such as `2025JJ00` work too. Note: the politie tools count `laatste:N` in months. A month or quarter the table lacks
errors with the available periods per frequency (a yearly table has no `2024-03`). "Utrecht" = the gemeente; an
ambiguous name errors with the candidates. sex also takes Geslacht codes (`3000`, `4000`). `measures`: id, column key
or title fragment (a fragment may match several).

## Output

`{tabel, titel, bron, api, vast, kolommen, rijen, voorlopig}`: `vast` = dimensions fixed to one code (what the
numbers are filtered on — read it), `kolommen` = column key → measure id/title/unit/group, rows carry the `<Dim>` code
+ `<Dim>_titel` of each varying dimension and one column per measure. `voorlopig` lists provisional periods (`[]` =
none); `legeRijenWeggelaten` counts all-null rows dropped (historical codes in a group/prefix selection); `let` is a
note to pass on. Computed columns (`pct`, `saldo_*`) are in `kolommen` with `id: "berekend"` and their base.
`cbs_query` with one numeric measure over several periods adds `verschil` and `verschil_pct` to every row, against
the previous period present in the result for the same series (same codes on every other dimension), never across
frequencies (a year is not compared with a quarter). That period may skip periods you didn't select: name it when
quoting a change. `verschil_pct` is null when the previous value is 0 or
null. Months and quarters are not seasonally adjusted: month on month is not a trend; compare the same month a
year earlier (select both) or use a seasonally adjusted measure. Several measures, `top` or a single period give no
trend columns. With `compareTo` (one period against `period`, default the latest) the rows are one per series
instead: `waarde`, `vorige_waarde`, `verschil`, `verschil_pct`, the period in `vast` and the other in `vergelekenMet`.
`cbs_neighbourhood` adds `kolommen[].jaar` (table year, not reference year) and `aangevuld` when values come from an
older table. `cbs_age_pyramid` returns `piramides[]` with men/women per band. `cbs_codes` returns `{tabel, bron,
dimensie, totaal, codes}` for a dimension and for `Measure` alike (capped by `limit`).

## Writing your own queries

Read [references/api.md](references/api.md) (v4 vs v3 behaviour, limits, efficiency rules), then
[references/tables.md](references/tables.md) (key tables, codes, structure differences; starting ids for labour,
income, prices, housing, economy, health, education, safety) and [references/recipes.md](references/recipes.md)
(verified tool calls).

## Related skills

- Registered crime, aangiften, overlast, police response times per gemeente/wijk/buurt → `politie-data`. Registered
  crime is not all crime: CBS has the victim survey, which counts unreported crime too (Veiligheidsmonitor `85146NED`,
  slachtofferschap `85322NED` traditional / `85472NED` online, per regio, 2021/2023/2025), and suspects by
  age/herkomst (`85655NED`).
- Health per gemeente/wijk/buurt, vaccination uptake, causes of death per gemeente, life expectancy, care costs per
  neighbourhood → the `rivm` skill (`rivm_health`, `rivm_vaccination`, `rivm_mortality`, `rivm_care_costs`). Other
  RIVM tables, youth health (`50131NED`) among them, work with `cbs_query`.
- Election results (votes, turnout, seats per gemeente) → the `kiesraad` skill (`kiesraad_results`).
- Court rulings → `rechtspraak`. Case counts are CBS: prosecution/trial `85812NED` (to 2023); all-court `70229ned`
  stopped in 2016.
- Kamerleden, votes, moties, kamerstukken → `tweede-kamer`.
- Data CBS doesn't publish (addresses/geo, vehicles, weather, water, air quality, laws, local datasets) →
  `overheid-data` (`overheid_route` question `"<need>"`).

## Answering

- Cite table id + `bron` link, period and region code; say when figures are `voorlopig`.
- `gewijzigd` is when CBS last changed the table, not the period the figures cover.
- Compare regions with rates/shares, not absolute counts (`cbs_origin` and age bands give `pct`; divide by the
  population otherwise).
- Kerncijfers wijken en buurten: newer tables fill in over 1–2 years (income, WOZ lag); codes follow each table year's
  indeling. Gemeente totals can differ from the sum of buurten.
- Herkomst (since 2022): born abroad → own birth country; born in NL → the parents' birth country (mother's first)
  (`cbs_methodology` table `"85458NED"`).
- Herindelingen (e.g. Weesp → Amsterdam 2022): mention them for growth over time; `cbs_region`/`cbs_methodology`
  don't list them — check `cbs_codes` table, dimension `"RegioS"`, search `"<naam>"`.
- Averages for small buurten/bedrijventerreinen (few homes or residents) dominate rankings; report the size
  (measures `"Woningvoorraad,Aantal inwoners"`) next to the ranked value.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Public, no key, JSON; URL-encode spaces and quotes if
your fetch tool doesn't. Full behaviour and limits: [references/api.md](references/api.md).

| Need | Request |
|---|---|
| Find a table | `https://datasets.cbs.nl/odata/v1/CBS/Datasets?$filter=contains(Title,'werkloosheid')&$select=Identifier,Title,Modified&$top=10` |
| Dimensions and measures of a table | `https://datasets.cbs.nl/odata/v1/CBS/03759ned/Dimensions`, `…/MeasureCodes`, `…/RegioSCodes` |
| Region code by name | `https://opendata.cbs.nl/ODataApi/OData/03759ned/RegioS?$filter=startswith(Title,'Utrecht')&$select=Key,Title` (gemeente = `Utrecht (gemeente)`, provincie = `(PV)`) |
| Data, v4 (one row per observation) | `https://datasets.cbs.nl/odata/v1/CBS/03759ned/Observations?$filter=RegioS in ('GM0344','GM0307') and Perioden eq '2025JJ00' and Geslacht eq 'T001038' and Leeftijd eq '10000' and BurgerlijkeStaat eq 'T001019' and Measure eq 'M000352'&$select=RegioS,Perioden,Value` |
| Data, v3 (one column per measure) | `https://opendata.cbs.nl/ODataApi/OData/03759ned/TypedDataSet?$filter=RegioS eq 'GM0344' and Perioden eq '2025JJ00' and Geslacht eq 'T001038' and Leeftijd eq '10000' and BurgerlijkeStaat eq 'T001019'&$select=RegioS,Perioden,BevolkingOp1Januari_1` |

- Fix every dimension you don't break down to its total code (from `<Dim>Codes`), or you get every combination.
- Periods: `2025JJ00` year, `2025KW01` quarter, `2025MM03` month. Use `ge`/`le` ranges on v4 only: v3 silently
  applies just the first comparison, so list v3 periods with `or`.
- v3 caps a result at 10 000 rows (HTTP 500 above; page with `/ODataFeed/` instead of `/ODataApi/`) and pads codes to
  a fixed width (`'NL01  '`). v4 pages by 100 000 rows: follow `@odata.nextLink`.
- Cite the table id and the StatLine page `https://opendata.cbs.nl/statline/#/CBS/nl/dataset/<id>/table`.
