---
name: luchtmeetnet
description: "Dutch air quality from Luchtmeetnet (RIVM and the regional environment agencies, lucht_* tools): the latest hourly NO2, PM10, PM2.5 and ozone and the luchtkwaliteitsindex (LKI 1-11 with klasse) at measuring stations or near an address, hourly or daily series of one station over up to 31 days (with min, max, mean, hours above a threshold), which stations exist near a place or measure a stof, and the modelled air quality at an address for now and the next ~20 hours. Use whenever the user asks about air quality in the Netherlands, even when Luchtmeetnet isn't named (\"luchtkwaliteit in Groningen\", \"hoe is de lucht in Utrecht nu\", \"fijnstof\", \"PM2.5 bij mijn huis\", \"stikstofdioxide langs de A10\", \"ozon vandaag\", \"is er smog\", \"wat is de LKI\", \"how is the air quality in Amsterdam\", \"where can I see the ozone level\"). Not for weather or temperature (KNMI, via overheid-data), water levels (rws), emission statistics per sector or year (cbs-data), or validated multi-year air quality archives (data.rivm.nl)."
---

# Luchtmeetnet (air quality)

Source: Luchtmeetnet, the national air quality network of RIVM with the GGD's and regional agencies: about 100
stations, hourly means of NO2, PM10, PM2.5, O3 and more, the LKI, and a model forecast per point. API
`api.luchtmeetnet.nl/open_api`, no key. Terms: attribution (www.luchtmeetnet.nl) is required: every tool result says so.

Never quote figures from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `api.luchtmeetnet.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/lucht.md

## When to use

- Air quality now at a station, or near an address or place → `lucht_now`
- One station over hours or days, peaks, averages, hours above a limit → `lucht_series`
- Which stations are near a place, in a gemeente, measure ozone, or are traffic stations → `lucht_stations`
- Air quality at an address tomorrow or the next hours (modelled) → `lucht_forecast`
- Not this source: weather, temperature, wind → `knmi`; water levels → `rws`; emissions per sector or
  year, national totals → `cbs-data`; validated years of data → data.rivm.nl (see Gotchas)

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find stations | `lucht_stations` | `zoek` (name, gemeente, number), `bij` (nearest first), `stof`, `type`, `limit` |
| Latest values and LKI | `lucht_now` | `stations` (up to 5) or `bij` + `aantal` |
| Hourly or daily history of one station | `lucht_series` | `station` or `bij`, `stoffen`, `van`, `tot`, `samenvatting`, `boven` |
| Modelled values at an address, ~20 h ahead | `lucht_forecast` | `plaats` |

There is no raw tool: for other API paths (for example `/components`) use `overheid_get` on `api.luchtmeetnet.nl`
(it shares the rate limit of these tools).

## Workflow

1. A place or address, no station named: `lucht_now` with `bij` (the nearest stations that have data; `aantal` up to 5).
2. A named station: `lucht_stations` with `zoek` for its number if the name is ambiguous, then `lucht_now` or
   `lucht_series` with that number.
3. A period: `lucht_series` with `van` and `tot` (local dates). Up to 2 days comes hourly, longer as daily
   min/gem/max; add `samenvatting` for statistics and `boven` to count hours above a threshold.
4. Tomorrow or "the coming hours": `lucht_forecast` (model), not `lucht_now`.
5. Answer with the value, unit, time, station and the attribution; say the data is unvalidated.

## Interpreting results

- Values are hourly means in µg/m³ (ultrafine particles: n/cm³; FN and BCWB have no unit and are indicative).
  Negative values are real (measurement uncertainty); keep them.
- **LKI** (luchtkwaliteitsindex) is an integer 1 (little pollution) to 11 (much): the stof with the highest sub-index
  among NO2, PM10, PM2.5 and O3 sets it. Classes (luchtmeetnet.nl, RIVM report on the index): 1–3 goed,
  4–6 matig, 7–8 onvoldoende, 9–10 slecht, 11 zeer slecht. `klasse` is derived from the API's LKI; the tools report
  the API's LKI and never rebuild it from the hourly values (the index uses moving means for particulate matter).
- **Time:** `tijd` is the END of the hour, in local time (Europe/Amsterdam): the value at 14:00 is the mean over
  13:00–14:00. The API itself speaks UTC. In `lucht_series`, daily rows (`dag`) use the local day the hour started in.
- `lucht_now`: one row per station with `tijd` (newest hour across the four stoffen), `lki`, `klasse`, and NO2, PM10,
  PM25, O3 (`null` = no value at that hour, listed under `achterstand`). A station with no value in 3 hours has
  `tijd: null` and a note.
- `lucht_forecast`: model hours with `lki` (rounded up) and `lkiBerekend` (2 decimals), a 125 m grid model
  (RIVM OPS + TREDM), not a measurement; about 20 hours ahead.
- Every result has `bron` (API URL) and `bronvermelding`; keep both in the answer.

## Gotchas

- **All API data is unvalidated** (provisional hourly means, also for older days). Validated hourly values per station
  are published by RIVM at https://data.rivm.nl/data/luchtmeetnet/ (previous years; the current year follows from
  15 March). Say so when a question needs official figures.
- **Period cap: 31 days per call** in `lucht_series`. The API itself cuts a request of more than 7 days (302 to
  `iq.luchtmeetnet.nl` with a moved start): the tool splits into fixed 7-day blocks, a raw request must not. Longer or
  validated history: data.rivm.nl (yearly files per station and stof).
- **Rate limit: 100 requests per 5 minutes** for the whole network. The tools throttle and cache (the now window is
  shared by all callers, 10 minutes); a repeated question costs nothing. Do not loop over all stations: use `bij` or a
  short `stations` list.
- A station name that matches several stations is an error that lists the numbers: pick one. Stations come and go;
  the list is a committed seed plus the live list, so a very new station can lack coordinates.
- The answer names the place used (`bij`, or `plaats` for the forecast); `benadering: true` means it differs from the
  question (an unknown street can resolve to its town).
- `bij` needs a place PDOK can find; coordinates (`52.37,4.89`) always work. The forecast only exists inside the
  Netherlands.
- Not every station measures every stof; `lucht_stations` with `stof` filters. LKI is not a stof of a station.
- EU and WHO limit values are not in the tool output: do not state them from memory; point to the RIVM or IPLO pages.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://api.luchtmeetnet.nl/open_api`, JSON,
no key, 100 requests per 5 minutes: keep requests few, one second apart. Times are UTC with a `Z` (a bare date is a 400).
Cite www.luchtmeetnet.nl (required) and say the data is unvalidated.

| Need | Request |
|---|---|
| Stations (25 per page; `pagination.last_page` = 5) | `https://api.luchtmeetnet.nl/open_api/stations?page=1` |
| One station: type, components, coordinates `[lon, lat]`, gemeente | `https://api.luchtmeetnet.nl/open_api/stations/NL49014` |
| Hourly NO2 of a station (at most 7 days per request) | `https://api.luchtmeetnet.nl/open_api/measurements?station_number=NL49014&formula=NO2&start=2026-12-20T00:00:00Z&end=2026-12-21T00:00:00Z` |
| LKI per hour of a station | `https://api.luchtmeetnet.nl/open_api/lki?station_number=NL49014&start=2026-12-20T00:00:00Z&end=2026-12-21T00:00:00Z` |
| Modelled NO2 at a point, now and ~20 h ahead (also formula LKI, O3, PM10, PM25) | `https://api.luchtmeetnet.nl/open_api/concentrations?formula=NO2&latitude=52.3579&longitude=4.8686` |

- `/measurements` has 1 000 rows per page (`page=2`, …), the end is inclusive (24 h gives 25 rows) and `timestamp_measured`
  is the END of the hour (UTC); `timestamp_measured_start` is one hour earlier.
- **More than 7 days in one request:** the API answers 302 to `iq.luchtmeetnet.nl/open_api/measurements?…` with the
  start moved to end − 7 days, and the older part is silently missing. Ask in blocks of at most 7 days. Without
  `start` you get the last 7 days.
- `station_number=A,B` (comma list) works on `/measurements`, not on `/lki` (empty). `formula=A,B` uses only the
  first; `/measurements?formula=LKI` is empty (use `/lki`). An unknown station or formula is a 200 with empty
  `data`, not a 404 (`/stations/<unknown>` is a 404).
- `/concentrations` answers decimals and may start with stale rows from earlier days: drop rows older than the
  current hour. LKI there is a decimal: round up.
- Cite https://www.luchtmeetnet.nl and the request URL; validated data: https://data.rivm.nl/data/luchtmeetnet/.
