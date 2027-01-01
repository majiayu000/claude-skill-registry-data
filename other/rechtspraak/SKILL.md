---
name: rechtspraak
description: Search and read published Dutch court rulings (uitspraken, arresten, vonnissen, beschikkingen, conclusies van de A-G) via Open Data van de Rechtspraak (data.rechtspraak.nl) — find ECLIs by court, legal area, date and type, filter summaries on a topic, count rulings per year/month/court/area, read a ruling's metadata, inhoudsindicatie, full text or just the beslissing, follow the chain eerste aanleg → hoger beroep → conclusie → cassatie, convert old LJN numbers — and look up judges (functies, nevenfuncties) and the rulings linked to them via openrechtspraak.nl. Use whenever the user asks about Dutch case law, jurisprudence, rechtspraak or judges ("uitspraken van de Hoge Raad over…", "recente vonnissen rechtbank Amsterdam over ontruiming", "wat besliste de rechter in ECLI:NL:HR:2024:1000", "hoeveel uitspraken over vreemdelingenrecht in 2025", "is hoger beroep ingesteld", "LJN AB1234", "nevenfuncties van rechter X", "welke zaken deed raadsheer Y"), even when Rechtspraak isn't named.
---

# Open Data van de Rechtspraak

Source: `https://data.rechtspraak.nl` (public, no key, XML). ~3.8 M ECLIs, ~0.98 M with text on rechtspraak.nl.
Service rules: **≤ 10 requests/s, no full-set downloads.** The tools throttle to 8/s and cap every call at 5 000 ECLIs (5 search
pages, one more from an unaligned offset) and 50 documents. Don't loop the tools to get around those caps.
Judges: `https://openrechtspraak.nl/api/v1` (Open State Foundation, third party, JSON), the only source that links
rulings to judges.

Never cite rulings from memory: look them up and give the ECLI + link.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rechtspraak.md

## Tools

| Question | Tool call (requests) |
|---|---|
| Recent rulings of a court / area / period | `rechtspraak_search` court `["Rechtbank Amsterdam"]`, area `["civiel recht"]`, date `"2026"`, limit 20 (1) |
| Topic (summary text) | `rechtspraak_search` court `["RBAMS"]`, date `"2026"`, summaryRegex `"ontruiming\|huurachterstand"`, limit 10 (1–3; words or phrases separated by `\|`, no regex, on inhoudsindicatie + zaaknummer) |
| Hoge Raad conclusies (A-G) | `rechtspraak_search` court `["HR"]`, type `"conclusie"` (→ Parket bij de Hoge Raad, PHR) |
| Add rechtsgebieden/procedures/relaties per hit | `rechtspraak_search` … limit 10, withMetadata true (1 + 1 per hit, limit ≤ 50; also zittingsplaats, publicatiedatum, vindplaatsen) |
| How many? | `rechtspraak_count` area `["vreemdelingenrecht"]`, date `"2025"` (1) |
| Counts per year / month / area / sub-area / court / type | `rechtspraak_count` court `["HR"]`, date `"2015..2025"`, groupBy `"year"` · groupBy `"subarea"` + area `["bestuursrecht"]` · groupBy `"court"` + court `["gerechtshoven"]` (1 per group, max 60) |
| Read a ruling | `rechtspraak_ruling` ecli `["ECLI:NL:HR:2024:1000"]` (1; text truncated to 8 000 chars, chars 0 for all: a full text can be 100 000+ chars) |
| Only the relevant passages | `rechtspraak_ruling` … match `"redelijke termijn\|art. 6 EVRM"` (words or phrases separated by `\|`, no regex; matching paragraphs ± 1 paragraph of context, as `fragmenten`) |
| Only the decision / considerations | `rechtspraak_ruling` … part `"beslissing"` (or `overwegingen`, `procesverloop`; output `delen` lists what exists; older rulings often have no marked parts) |
| Metadata of several rulings | `rechtspraak_ruling` ecli `[<ECLI>, <ECLI>, …]`, metaOnly true |
| Appeal chain | `rechtspraak_chain` ecli `"ECLI:NL:HR:2024:1000"` (1 per linked ruling, max 15) |
| A judge: functions, nevenfuncties | `rechtspraak_judges` name `"V. van den Brink"` (includeFormer adds former judges) (1) |
| Rulings linked to a judge | `rechtspraak_judge_rulings` judge `"V. van den Brink"`, limit 50 (1 per 100 (+1 from an unaligned offset), max 500) |
| LJN → ECLI | `rechtspraak_search` ljn `"AA1005"`, includeWithoutText true |
| Updates since a date | `rechtspraak_search` modified `"2026-12-01"`, limit 100 |
| Courts / areas / procedure types | `rechtspraak_values` list `"courts"`, filter `"amsterdam"` (includeHistorical for abolished courts) · list `"areas"` · list `"procedures"` |
| Totals, filters, limits | `rechtspraak_info` |
| Raw XML (fields the tools don't expose) | `rechtspraak_raw` path `"uitspraken/content?id=ECLI:NL:HR:2024:1000&return=META"` or `"Waardelijst/Instanties"`; on `uitspraken/zoeken` always set `max=` (a page of 1000 is ~550 KB); chars 0 = all, still capped at ~250 KB |

Filters (`rechtspraak_search`, `rechtspraak_count`): **court** = name, afkorting = ECLI court code (`HR`, `PHR`, `RVS`,
`CRVB`, `CBB`, `RBAMS`, `RBDHA`, `RBROT`, `RBMNE`, `GHAMS`, `GHARL`, `GHDHA`, `GHSHE`), a place (`Utrecht` → Rechtbank
Midden-Nederland), an ECLI, or a group (`rechtbanken`, `gerechtshoven`, `tucht`, `koninkrijk`, `kantongerechten`,
`buitenland`); **area** = one of 32 areas: 4 main areas (bestuursrecht, civiel recht, strafrecht, internationaal
publiekrecht) that include their sub-areas, and 28 sub-areas (belastingrecht, vreemdelingenrecht,
socialezekerheidsrecht, omgevingsrecht, arbeidsrecht, personen- en familierecht, verbintenissenrecht, insolventierecht,
materieel strafrecht, strafprocesrecht, …). Mededingingsrecht exists twice: `bestuursrecht_mededingingsrecht` or
`civielRecht_mededingingsrecht`. Areas are coarse: for a topic like huurrecht use `verbintenissenrecht` + summaryRegex
`"huur"`. **type** `uitspraak` | `conclusie`; **date** = uitspraakdatum `2024`, `2024-03`, `2024-03-15`, `2023-06..2024`,
`2024-05-01..` (open end = today). Several values in one array = OR; different filters = AND. Default: only ECLIs with
text on rechtspraak.nl; includeWithoutText adds the rest (tuchtrecht, LJN lookups, many old rulings). Sort:
newest-modified first (oldestFirst = oldest), never by uitspraakdatum. Paging: offset = the output's `volgende`; keep
limit ≤ 50 for answers. summaryRegex and match are case-insensitive and literal (`.`, `*`, `(` match themselves).
An `ecli` may also be given as an uitspraken.rechtspraak.nl URL; the format is `ECLI:NL:<court code>:<year>:<number>`.

## Output

`rechtspraak_search`: `filters` shows how names were resolved — check it. `samenvatting` is the inhoudsindicatie (null
on old rulings). With summaryRegex also `tekstfilter` and `gescand` (entries scanned); `let`
says how many of those have no summary, so the filter can miss them: pass that on. Output is capped at ~250 KB
(`let` says so): continue with `volgende`.
`rechtspraak_ruling`: one ECLI → object, several → array. `verwijzingen` with `soort: "wet"` carry a
wetten.overheid.nl link (rare, mostly older rulings). `ingekort` says the text was cut (by `chars`, or by the ~250 KB
output cap when many rulings are read with chars 0: ask fewer ECLIs per call, or use part / match).
`rechtspraak_count` groupBy `year` defaults to the last 10 years and `month` to this year (both stay within `date` when
given); `area` splits into the 4 main areas (or the sub-areas of `area`; a chosen sub-area is its own group), `subarea` into all 28 (or those of `area`),
`court` into the main courts of the period (20 today, plus those abolished in 2013 when
`date` reaches back or is absent) or each of `court`.
`rechtspraak_chain`: oldest first; `samenvatting` is cut at 300 characters, and a linked ruling that isn't published
shows `fout`.
`rechtspraak_judges`: `functies` are the register's entries as-is (current first; overlaps and duplicates occur).
Empty `nevenfuncties` + `geenNevenfuncties` = declared none; + `nevenfunctiesNietGemeld` = not reported; neither flag =
none registered.
`rechtspraak_judge_rulings`: the judge name must match exactly one judge (former judges included); an ambiguous name
errors with the candidates' ids: call again with the id.
`rechtspraak_values`: `filter` is a case- and accent-insensitive substring on any field (`"amsterdam"`, `"gerechtshof"`,
`"cassatie"`). `let` = a note to pass on.

## What can't be queried

No full-text search, and no filter on party, procedure, wetsartikel or outcome. Narrow server-side with
court + area + date + type, then summaryRegex filters the summaries client-side (3 000 hits scanned by default,
scanPages up to 5). For a topic over many years, use `rechtspraak_count` per year or narrow the court instead of
scanning. Judges only through `rechtspraak_judges` / `rechtspraak_judge_rulings` (Open Rechtspraak): there is no judge
filter combined with court/area/date.

- Service details, parameters, quirks: [references/api.md](references/api.md)
- Parsing a ruling's XML yourself with `rechtspraak_raw` (elements, live usage, where the tech doc is wrong; official
  RNC schema in `references/schema/`): [references/schema.md](references/schema.md)
- Judges API, fields and caveats: [references/openrechtspraak.md](references/openrechtspraak.md)

## Answering

- Cite ECLI, court, uitspraakdatum and the `url` (uitspraken.rechtspraak.nl / deeplink).
- Only a fraction of rulings is published (selection by the courts). Caseload figures: `cbs-data`.
- `datum` = uitspraakdatum; `publicatiedatum` can be weeks later. Recent months fill up over time.
- Tuchtrecht (gezondheidszorg, advocatuur, notariaat …) ECLIs are indexed without text: use includeWithoutText; the
  text is on tuchtrecht.overheid.nl (the document's `url`). A search or count with 0 hits says so in `let`.
- Courts were merged in 2013: "Rechtbank Utrecht" (RBUTR, until 2012) ≠ Rechtbank Midden-Nederland (RBMNE). A place
  (`Utrecht`) or group (`rechtbanken`, `gerechtshoven`) counts the abolished courts too when `date` reaches back before
  2013 or is absent, and leaves out rechtbanken and hoven that did not exist in the period (`hof Arnhem` covers both);
  `filters.instanties` lists what was counted, `filters.let` says when Oost-Nederland (early 2013) covers more than the place. A code or full name is that one court (except
  `Rechtbank Den Haag` and `Gerechtshof Den Haag`, which count their old codes RBSGR and GHSGR too): add the old one
  (`rechtspraak_values` list `"courts"`, includeHistorical true).
- Rulings are pseudonymised (`[appellant]`, `[verdachte]`): never try to identify parties.

## Related skills

- **Law text** behind a `verwijzingen` entry: open it with `wetten_text` (wet = the entry's Juriconnect `id`
  `jci1.31:c:BWBR…&artikel=…`, or its `url`; the date in the id is the version the ruling cited). Searching laws and
  versions: `wetten`.
- **Parliamentary history** of the law a ruling applies (wetsvoorstel, moties, Kamerdebat): `tweede-kamer`.
- **Crime and caseload statistics**: registered crime per gemeente/buurt → `politie-data`; suspects, prosecution and
  trial outcomes → `cbs-data`.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Public, no key, XML. **At most 10 requests per second,
no bulk downloads** (the service's terms); avoid parallel requests. Full parameter list:
[references/api.md](references/api.md); XML fields: [references/schema.md](references/schema.md).

| Need | Request |
|---|---|
| Search rulings (Atom feed; `<id>` = ECLI) | `https://data.rechtspraak.nl/uitspraken/zoeken?type=Uitspraak&creator=http://standaarden.overheid.nl/owms/terms/Hoge_Raad_der_Nederlanden&date=2025-01-01&date=2025-01-31&max=20&return=DOC` |
| Count only | the same with `max=0` (the count is in the feed's `<subtitle>`) |
| A ruling: metadata and full text | `https://data.rechtspraak.nl/uitspraken/content?id=ECLI:NL:HR:2019:2007` (`&return=META` for metadata only) |
| Court and legal-area URIs | `https://data.rechtspraak.nl/Waardelijst/Instanties`, `…/Waardelijst/Rechtsgebieden` |
| Judges and their side jobs | `https://openrechtspraak.nl/api/v1/person?q=jansen` |

- There is no full-text search: filter by court (`creator`), legal area (`subject`, encode `#` as `%23`), type and
  date (one `date` = that day, two = inclusive range), then read the candidates.
- `max` ≤ 1000, page with `from` (0-based); keep offsets shallow.
- Link the public page `https://uitspraken.rechtspraak.nl/details?id=<ECLI>` and cite the ECLI.
