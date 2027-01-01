---
name: knmi
description: "Dutch weather history from KNMI (knmi_* tools): temperature, rain, sunshine, wind, pressure and humidity per weather station, daily (De Bilt since 1901), hourly, and per month, year or season (ijsdagen, zomerse en tropische dagen, regensom, warmste en koudste), and rain per town from the ~310 rain gauges (neerslagstations). Finds the nearest station to a place. Use whenever the user asks what the weather was or how warm, cold, wet, sunny or windy it was, even when KNMI isn't named (\"hoe warm was het in december 2025\", \"hoeveel regen viel er in juli 2021 in Maastricht\", \"temperatuur De Bilt gisteren per uur\", \"aantal ijsdagen per winter\", \"wat was de hoogste windstoot\", \"welk weerstation ligt het dichtst bij Zwolle\", \"how much rain fell in Utrecht last month\", \"hottest day ever in De Bilt\"). Not for forecasts, radar or 10-minute data (KNMI Data Platform, needs a key; overheid-data), water levels and waves (rws), or other government datasets (overheid-data)."
---

# KNMI (weather history)

Source: KNMI klimatologie, the daily (daggegevens) and hourly (uurgegevens) observations of the ~50 KNMI weather
stations and the daily rain of the ~310 rain gauges (neerslagstations), through KNMI's keyless script endpoint. Licence CC BY 4.0: cite "KNMI" and the station.
KNMI has announced that this script endpoint will stop ("stopt binnenkort", script page checked 2026-12-21); the data
then lives only on the KNMI Data Platform, which needs an API key and is not supported here. When the tools fail
with "did not answer with data", say so and do not guess values.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/knmi.md

## When to use

- Daily values (temperature, rain, sun, wind) for a station and period, up to 366 days → `knmi_daily`
- Hour values (temperature, rain, wind gusts, weather flags), up to 31 days → `knmi_hourly`
- Per month, year, season or calendar month, records with their date, day counts (ijsdagen, vorstdagen, zomerse dagen,
  tropische dagen, natte dagen), rain and sun sums, comparison with a 1991-2020 style mean → `knmi_summary`
- Rain at a town or address, per month, year, season or day, longer ago than about a month → `knmi_rain`
  (rain gauges, on average a few km away; the weather stations are often 20 km or more). Rain of the last weeks, or
  together with temperature → `knmi_daily` / `knmi_summary`
- Which station, where, what it measures, nearest to a place, since when → `knmi_stations`
- Not this source: forecasts, radar, 10-minute data, satellite → KNMI Data Platform (key needed, not supported:
  say so, see `overheid-data`); water levels, waves, tide → `rws`;
  other government datasets → `overheid-data`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Stations and what they measure, or the rain gauges | `knmi_stations` | `bij`, `gebied`, `zoek`, `netwerk` (`weer`, `neerslag`), `limit` |
| Daily values | `knmi_daily` | `stations` or `bij`, `variabelen`, `van`, `tot` |
| Hour values | `knmi_hourly` | `stations` or `bij`, `variabelen`, `van`, `tot` |
| Aggregates | `knmi_summary` | `stations` or `bij`, `van`, `tot`, `per`, `variabelen` |
| Rain at a place | `knmi_rain` | `stations` (gauge codes) or `bij`, `van`, `tot`, `per` |

## Workflow

1. Pick the station. A named station: `stations` (code or name: `['260']`, `['De Bilt']`). A place, address or
   postcode: `bij` (the nearest station that has the data, with `afstandKm`; a nearer station that lacks the variable
   or the period is skipped and named in `notities`, with why: "measures no zon", "data from 1990"). Without `variabelen`
   only the temperature is required of the station; name `variabelen` to require more. For "which station is near X" or "where is the station": `knmi_stations`.
2. Pick the grain. A day or a few weeks → `knmi_daily`; one day's course → `knmi_hourly`; a month, year, season, or a
   record or day count → `knmi_summary` (computed over the daily data in one call, any span from 1901).
3. Periods are `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, `tot` inclusive. Pass `van: "2025-12"` for the whole month.
4. Answer with the station name and code, the period and the unit, and cite KNMI.

## Station choice

- A history question ("sinds 1950", "in 1976") needs a station with data in that period: `knmi_stations` shows
  `sinds` and `tot` (years with data). De Bilt (260) has daily data from 1901. With `bij`, a closed station can be
  chosen when it covers the period.
- `bij` can take a station that lacks days, so check `dekking` (1 only when nothing is missing) or `compleet`:
  - `knmi_daily`, `knmi_hourly`: the nearest station with at least 90 % of the period's days (hours), else the one with
    the most. For a period within the last 12 days: the nearest station that measures it, days not checked.
  - `knmi_summary`: compares calendar years, not days: the nearest station with data in at least 90 % of the period's
    years, else the one with the most.
- Coastal and water stations (IJmond, Hoek van Holland, platforms, lightships) often measure only wind. `meet` in
  `knmi_stations` lists what a station measures now; with `bij`, ask for what you need and the tool skips stations that lack it.
- Closed stations (210 Valkenburg, 265 Soesterberg, 311 Hoofdplaat, 391 Arcen) have history only. A name like "Valkenburg"
  can match a closed station: use `bij` for a place.
- With `bij` the answer names the place used (`plaats`); `benadering: true` means its name differs from the question (an
  unknown or misspelled place): check it before you answer.

## Rain gauges (`knmi_rain`)

- A separate network with its own numbers: De Bilt is gauge 550, weather station 260; gauge 260 is Oudkarspel. Take gauge
  codes from `knmi_stations` with `netwerk: neerslag`, never from the weather list.
- `per`: `maand` (default), `jaar`, `seizoen`, `kalendermaand`, `periode`, or `dag` for mm per day (max 1000 rows). For the
  wettest day use `per: jaar` or `maand` and read `rdMax` with `rdMaxDatum`. Fields as in `knmi_summary`, with `rd` for `rh`.
- A value dated D covers 08 UTC on D-1 to 08 UTC on D (read by hand in the morning), so most of it often fell the day
  before. `knmi_daily` covers 00-24 UTC: never compare the two day by day.
- KNMI publishes the gauges after validation, so they run up to about a month behind. "No data yet" means use `knmi_daily`, and say so.
- `bij` takes the nearest gauge with at least 90% of the days; the note names nearer ones that were passed over, with their
  share. For a town the distance is from about the middle of its postcodes: give an address or postcode when the exact spot
  matters. Check `dekking` and `compleet` before quoting a sum: a gap makes it too low.
- Positions are centres of 1 km cells; about half of the gauges, all closed, have none and are found by name
  or code only. So `bij` for a period long ago can miss a nearer closed gauge.

## Interpreting results

- Values are in real units, keyed by KNMI code; `variabelen` (daily, hourly) and `eenheden` (summary) are the legend.
  Daily: TG mean, TN min, TX max temperature (°C), RH rain (mm), SQ sunshine (h), SP sunshine (%), FG mean wind
  and FXX highest gust (m/s), PG pressure (hPa), UG humidity (%), NG cloud (octants, 9 = sky not visible).
- A daily value covers the UT day (00-24 UT). An hourly `tijd` is the end of the hour in local time (Amsterdam); the
  value covers the hour before it.
- Trace values (-1, less than 0.05 mm or h) are shown as 0 and the result says so.
- `null` is a missing value, not 0. `compleet` in a summary row is true only when no day is missing in any value shown
  (gusts and SP only count where the station measured them); `...Ontbrekend` counts the missing days of TG, RH, SQ, FG.
  A note names another column when only that one explains a `compleet: false`. `dekking` is the share of days with data
  (hours for `knmi_hourly`), rounded down.
- Day counts in `knmi_summary` (`eenheden.dagen` lists them): warmeDagen TX ≥ 20 °C, zomerseDagen ≥ 25, tropischeDagen ≥ 30,
  vorstdagen TN < 0, ijsdagen TX < 0, strengeVorstdagen TN < -10, natteDagen RH ≥ 1 mm, zeerNatteDagen ≥ 10 mm.
- A heat wave (hittegolf, KNMI definition: at least 5 consecutive days with TX ≥ 25 °C, of which at least 3 with
  TX ≥ 30 °C) is not a summary field: derive it from `knmi_daily` TX of the summer.
- `knmi_summary` with per maand, jaar or seizoen widens the period to whole months, years or seasons (the note says so;
  a half bucket is never labelled whole). A bucket is `compleet: false` when a day is missing, e.g. the last one when
  the data ends or the first when a station starts mid-way. Buckets without any value, the years before a station's
  first data included, are left out and counted in `notities`. `bron` is one URL per station over the whole period;
  the tool fetched it in decade chunks.
- `knmi_summary` seasons are meteorological (winter = December-February, labelled "winter 2024/25") and follow the
  KNMI convention that a season belongs to the year it ends in: `van 2025 per seizoen` gives winter 2024/25, lente,
  zomer and herfst 2025 (no winter 2025/26). `kalendermaand` averages the complete months of the same calendar month
  over the years, each value over the months complete for its own column (TG, TN, TX, RH, SQ, SP, FG). `jaren` counts
  those of TG, RH, SQ, FG (`tgJaren`, `rhJaren`, `sqJaren`, `fgJaren` where the groups differ); a note names TN, TX or
  SP where they rest on other years. Extremes come from all data, also of months left out of the means, so gusts can
  rest on fewer years.
- `bij` without `variabelen` picks the nearest station on temperature alone; a note names the default groups it does
  not measure (those fields are empty). Name `variabelen` to get the nearest station that measures them.

## Gotchas

- "KNMI returned no rows" (error or note) is probably a fault at KNMI, not an absence of data: say so, never "there was
  no rain" or a sum over the rest. Try again after 5 minutes. If the message adds that the station may have no data for
  these days, name both causes.
- Data runs about 2 days behind: yesterday is usually not there yet. The result notes the last available day.
- The series are not homogenised (station moves, method changes) and KNMI calls them unfit for trend analysis. Do not
  claim a warming trend or a record "since measurements began" from them. Homogenised temperature series exist for
  De Kooy (235), De Bilt (260), Eelde (280), Vlissingen (310) and Maastricht (380):
  https://www.knmi.nl/nederland-nu/klimatologie/daggegevens
- Rain in `knmi_daily` and `knmi_summary` is the weather stations' rain only (~33 measure it). A cloudburst is local (July
  2021 in Limburg): use `knmi_rain` for a place, and even a gauge 5 km away can have missed it.
- The periods are capped (daily 366 days, hourly 31 days, summary about 200 kB of rows, estimated before any request): the error says what to change.
- Wind: `FG` is the daily mean, `FXX` the highest gust; Beaufort is not given.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Public, no key; GET with `fmt=csv` or `fmt=json`. Values
are integers in KNMI's own units (TG, TN, TX, RH, SQ, FG in tenths; -1 = under 0.05); a CSV header lists every unit and
the station list. An unknown station or variable → HTTP 500 (an HTML page). Hourly `start` and `end` are
`YYYYMMDDHH`, hours are UT 1-24: use `start=D01` and `end=E00` (E00 returns all 24 hours of day E; E24 spills into the
next day). The endpoint is deprecated by KNMI.

| Need | Request |
|---|---|
| Daily De Bilt, 1-3 Dec 2025 | `https://www.daggegevens.knmi.nl/klimatologie/daggegevens?stns=260&vars=TG:TN:TX:RH:SQ&start=20251201&end=20251203&fmt=csv` |
| Same as JSON | `https://www.daggegevens.knmi.nl/klimatologie/daggegevens?stns=260&vars=TG:RH&start=20251201&end=20251203&fmt=json` |
| Hourly De Bilt, 1 Dec 2025 | `https://www.daggegevens.knmi.nl/klimatologie/uurgegevens?stns=260&vars=T:RH:FH:FX&start=2025120101&end=2025120100&fmt=csv` |
| All stations (header lists them) | `https://www.daggegevens.knmi.nl/klimatologie/daggegevens?stns=ALL&vars=TG&start=20251210&end=20251210&fmt=csv` |
| Rain gauges Winterswijk (666) and De Bilt (550), RD in 0.1 mm | `https://www.daggegevens.knmi.nl/klimatologie/monv/reeksen?stns=666:550&vars=RD&start=20240701&end=20240731&fmt=csv` |
| Several stations | `https://www.daggegevens.knmi.nl/klimatologie/daggegevens?stns=235:260:380&vars=TG&start=20251201&end=20251202&fmt=json` |

- Divide tenths by 10 yourself; cite the station and https://www.knmi.nl/nederland-nu/klimatologie/daggegevens.
- Rain gauges: over ~100 000 rows (stations × days) answers an HTML page with status 200; ask fewer stations or days.
- Not homogenised; say so for any trend question.
