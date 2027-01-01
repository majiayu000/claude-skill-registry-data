---
name: rivm
description: "RIVM health figures on StatLine (rivm_* tools): health, mental health, loneliness, smoking, drinking, obesity, exercise, noise nuisance and money worries per gemeente, wijk or buurt; vaccination uptake (vaccinatiegraad, BMR, HPV, DKTP) per gemeente and GGD region; deaths by cause and life expectancy; health care costs and patients (GGZ, huisarts, farmacie) per neighbourhood. Use whenever the user asks how healthy, lonely, stressed or vaccinated people in a Dutch area are, what they die of or what their care costs, even when RIVM isn't named (\"hoeveel rokers in Enschede\", \"eenzaamheid in de Jordaan\", \"vaccinatiegraad mazelen per gemeente\", \"levensverwachting in Groningen\", \"ggz-kosten in mijn wijk\"). Not for national health surveys, hospital or population statistics (cbs-data), air quality (luchtmeetnet), police nuisance reports (politie-data) or infectious disease outbreaks."
---

# RIVM health figures (StatLine)

Source: RIVM's tables on StatLine (`dataderden.cbs.nl`, catalog RIVM), CC BY 4.0, no key. Yearly or four-yearly
figures, no live data. Any other RIVM table (youth health, for one) stays reachable with `cbs_table_info` and
`cbs_query` (skill `cbs-data`), for example `50131NED`.

Never quote health figures from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `cbs_table_info` and `cbs_query` on the RIVM table id (skill
   `cbs-data`), or `overheid_get` on `dataderden.cbs.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rivm.md

## When to use

- Health, lifestyle, loneliness, mental health, noise or money worries in a neighbourhood or gemeente → `rivm_health`
- Vaccination uptake → `rivm_vaccination`
- Causes of death, mortality rates, life expectancy → `rivm_mortality`
- Care costs and patients under the basisverzekering → `rivm_care_costs`
- Environment maps (noise, soil, nitrogen, drinking water, green space) → see "Environment maps" below
- Not this source: national CBS health surveys, hospital admissions, population → `cbs-data`; air quality →
  `luchtmeetnet`; police reports of nuisance → `politie-data`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Profile, trend or ranking of health measures | `rivm_health` | `gebied`, `maat`, `thema`, `jaar`, `trend`, `ranglijst`, `binnen`, `leeftijd`, `marges`, `top`, `volgorde` |
| Vaccination uptake | `rivm_vaccination` | `regio`, `vaccin`, `jaar`, `trend`, `ranglijst`, `top`, `volgorde`, `leeftijdsgrens` |
| Deaths by cause, life expectancy | `rivm_mortality` | `regio`, `wat`, `oorzaak`, `geslacht`, `leeftijd`, `jaar`, `trend`, `marges` |
| Care costs and patients | `rivm_care_costs` | `gebied`, `zorgsoort`, `jaar`, `trend` |

There is no raw tool: use `cbs_query` or `cbs_raw` on the table id.

## Workflow

1. Give the area as the user says it: `"Jordaan (Amsterdam)"`, `"Enschede"`, `"Enschede,Hengelo"`, a CBS code, or
   for vaccination and deaths `"GGD Twente"`. One area comes with the levels above it and Nederland.
2. One measure: `maat` (`roken`, `eenzaam`, `obesitas`). A theme: `thema`. Neither: a short profile.
3. Over time: `trend` with `maat`, `vaccin`, `oorzaak` or `zorgsoort`.
4. Who is highest or lowest: `ranglijst`. `rivm_health` ranks gemeenten, wijken, or buurten within one gemeente
   (`binnen`); `rivm_vaccination` ranks gemeenten. No ranking for deaths or care costs.
5. Before you say two areas differ on a health figure, ask again with `marges`.

## Interpreting results

- **Health figures are model estimates** (modelschattingen) from the Gezondheidsmonitor, not counts, in % of adults.
  Say so. Overlapping 95% intervals: do not claim that two areas differ.
- **`null` is not published, never 0.** A ranking says how many areas have no figure (`zonder_cijfer`).
- **Never average or add percentages** over areas. Ask the higher level instead.
- State the year, the table id (`tabel`) and the `indeling`. Do not compare areas across tables with different
  borders.
- Vaccination is registered uptake. From 2022 anonymous registrations are missing, so real uptake is higher. Be
  careful with differences between gemeenten and between years: consent to register differs.
- Deaths: compare regions on `direct_gestandaardiseerd` or `cmf`, not on raw rates per 10 000.

## Gotchas

- **Care rates per 10 000 of a wijk or buurt are not exactly comparable with those of a gemeente or Nederland**:
  they rest on another population count (the source does not say why). Say so whenever you put them side by side.
  A rate of patients above 10 000 is flagged in `waarschuwingen`: do not present it as a share of inhabitants.
- GGZ costs and patients drop sharply in 2021: a break in the series, without an explanation in the source.
- Not every health measure has every year. 2012 and 2016 are 18+ too (18-year-olds were estimated); 2022 was the
  Corona monitor.
- Some measures exist for one age group only (broze gezondheid 65+, fietsen naar school of werk 18-65). Without
  `leeftijd` you get that age, named in the measure's title: repeat it in your answer. There is no vaping measure.
- Other age groups (75-plussers, jongeren) are not in these tables. National figures per age group are at CBS
  (`cbs_search_tables`, e.g. `85766NED` for loneliness): never give 65+ as the answer for 75+.
- A four-year period rolls on every year (`2020-2023`, `2021-2024`): they overlap, so do not read them as separate
  years. `overledenen` in a four-year period is the sum over four years.
- Per gemeente, causes of death and life expectancy exist only for four-year periods, only for men and women
  together and only for the main causes. Nederland and GGD regions have detailed causes (longkanker, zelfdoding,
  dementie) per year, as rates without counts.
- Maternal flu vaccination exists per GGD region and Nederland only. Uptake without age limit starts in 2022. A
  `*` on a year marks a provisional figure.
- A merged gemeente has no code in a newer table: search by name, or use the gemeente that absorbed it.
- `deelmatch` means the name asked was only part of the area's name: check it is the area meant.
- A wijk or buurt name that occurs in several gemeenten gives a list: add the gemeente in brackets. `ook_mogelijk`
  names another area the same name could have meant.
- Care costs often stop some years before the table title says: the answer gives the newest year with figures.

## Environment maps (not in the rivm_* tools)

RIVM's environment maps (noise, soil, nitrogen, drinking water, green space, Atlas Leefomgeving) are datasets on
data.overheid.nl with their data on `data.rivm.nl`. Query them like this (skill `overheid-data`):

1. `overheid_search_datasets` query `"geluid"` (one Dutch word), author
   `"Rijksinstituut voor Volksgezondheid en Milieu"` (the full name: `"RIVM"` gives 0 hits), formats `["WFS"]`.
2. `overheid_dataset` on the hit.
3. `overheid_query` dataset `"<naam>"`, schema true, then rows.

The layer comes from the record. A record may name several (gemeente, wijk, buurt; years): the error lists them and
you pass `layer`. Some layers refuse `offset` and reading more than 1 000 features (HTTP 400): narrow with `filter`.
State the layer and the dataset URL in the answer. A WMS-only map has no rows, but one place on it can be read:
`overheid_query` dataset `"<naam>"`, point `"<address or lat,lon>"` (heat island, cooling by green, noise). Unit and
year come from the description.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://dataderden.cbs.nl/ODataApi/OData`,
JSON, no key, no published rate limit: keep to a few requests per second.

| Need | Request |
|---|---|
| RIVM tables | `https://dataderden.cbs.nl/ODataCatalog/Tables?$format=json&$filter=Catalog%20eq%20%27RIVM%27&$select=Identifier,Title,Modified` |
| Column names of a table | `https://dataderden.cbs.nl/ODataApi/OData/50150NED/DataProperties?$format=json&$select=Key,Title` |
| Wijk codes of one gemeente | `https://dataderden.cbs.nl/ODataApi/OData/50150NED/WijkenEnBuurten?$format=json&$filter=startswith(Key,%27WK0153%27)` |
| Health rows of one gemeente | `https://dataderden.cbs.nl/ODataApi/OData/50150NED/TypedDataSet?$format=json&$filter=startswith(WijkenEnBuurten,%27GM0153%27)%20and%20Leeftijd%20eq%20%2720300%27%20and%20Marges%20eq%20%27MW00000%27%20and%20Perioden%20eq%20%272024JJ00%27` |
| Vaccine codes | `https://dataderden.cbs.nl/ODataApi/OData/50151NED/Vaccinaties?$format=json` |
| Features of an environment map | `https://data.rivm.nl/geo/alo/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=alo:rivm_20251201_geluidhinder_gem_industrie_2024&outputFormat=application/json&count=10` |

- **`eq` on a dimension needs the key with its padding** (`'GM0153    '`, 10 wide in `WijkenEnBuurten`, 6 in
  `RegioS`); without it you get HTTP 200 and no rows. `startswith` works without padding.
- **`$filter` and `$orderby` on a measure column are silently ignored**: filter on dimensions only and sort
  yourself.
- A request over 10 000 rows fails: add dimension filters.
- Cite the table id and `https://dataderden.cbs.nl`.
