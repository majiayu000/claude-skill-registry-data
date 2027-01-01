---
name: tenderned
description: "Dutch public procurement from TenderNed (tenderned_* tools): search aanbestedingen and notices by buyer, keyword, CPV code, procedure, type (werken, diensten, leveringen), province, period and closing date, list tenders still open for bids, read one notice (CPV codes, documents, related notices, eForms winners and amounts), count publications per year, procedure or CPV, and find a buyer (aanbestedende dienst). Use whenever the user asks about public tenders, even when TenderNed isn't named (\"openstaande aanbestedingen ICT\", \"aanbestedingen van gemeente Utrecht\", \"hoeveel Europese aanbestedingen in 2025\", \"wie won de opdracht\", \"welke CPV-code hoort bij software\", \"which municipalities tender road works\"). Not for procurement statistics from CBS (cbs-data), bulk dataset downloads (overheid-data), or Woo and other government publications (overheid-data)."
---

# TenderNed (public tenders)

Source: TenderNed (PIANOo, Ministry of Economic Affairs), the Dutch platform where public buyers publish tender
announcements and award notices. The tools use TenderNed's keyless JSON API (`papi/tenderned-rs-tns/v2`), the one the
website itself uses. It is **experimental and undocumented**: TenderNed may change it without notice. Licence CC0 1.0
(data.overheid.nl dataset `aankondigingen-van-overheidsopdrachten---tenderned`). Cite "TenderNed" and the
publication id or its URL.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/tenderned.md

## When to use

- Find tenders or notices by keyword, buyer, CPV code, procedure, type, province, period → `tenderned_search`
- Tenders still open for bids ("openstaande aanbestedingen", "waar kan ik nu op inschrijven") → `tenderned_search` with `open` true
- One publication in full: description, CPV codes, place, dates, documents with download links, related notices of the
  same procedure, winners and amounts (eForms) → `tenderned_tender`
- How many publications, per year, month, procedure, type, level, province, CPV code or buyer → `tenderned_count`
- A buyer's exact name or "which buyers match X" → `tenderned_buyers`
- Not this source: procurement statistics (spend, share of SMEs) → `cbs-data`; bulk analysis of winners and contract
  values over years → the half-yearly dataset files (see Gotchas); other government datasets and publications
  → `overheid-data`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Search tenders and notices | `tenderned_search` | `zoek`, `opdrachtgever`, `cpv`, `publicatieType`, `open`, `van`, `tot`, `sortering`, `limit`, `pagina` |
| One publication in full | `tenderned_tender` | `publicatieId`, `tekst`, `chars`, `offset` |
| Count, optionally grouped | `tenderned_count` | same filters as search, `groupBy` |
| Find a buyer | `tenderned_buyers` | `naam`, `limit` |

Filters shared by `tenderned_search` and `tenderned_count`: `zoek` (full text), `opdrachtgever` (names or ids),
`soortOpdrachtgever`, `publicatieType`, `procedure`, `typeOpdracht` (werken, diensten, leveringen), `niveau` (EU or
NL), `aard`, `cpv`, `regio`, `van`/`tot` (publication date), `sluitingVan`/`sluitingTot` (closing date), `open`.
Dates are `YYYY`, `YYYY-MM` or `YYYY-MM-DD`, `tot` inclusive.

## Workflow

1. A buyer is named: pass the name in `opdrachtgever`; the tool resolves it and echoes who it used. An exact name wins;
   "Utrecht" picks Gemeente Utrecht (and notes the Provincie); "Gelderland" picks Provincie Gelderland. 1 to 25 hits whose
   names start with the words: one is picked, several are counted together (OR; Rijkswaterstaat is split in many units,
   all "Rijkswaterstaat …"); a note names them and says how many other buyers that merely mention the name were left out.
   None: refused with candidates ("Den Bosch" also matches museums and schools): pick one by exact name or id, or look
   them up with `tenderned_buyers`. An exact name counts that body only: a note says when other buyers have a name that
   starts with it ("Gemeente Amsterdam, …"); pass their ids (max 5 values) to include them, or say they are left out.
2. Search with the filters you have. Newest first by default; `sortering` relevantie only together with `zoek`.
3. Open tenders: `open` true (closing date in the future), usually with `publicatieType` AAO or a `cpv`. `totaal`
   then counts publications, not tenders, and includes rectifications and terminated procedures (a note names those
   on the page): do not report it as a number of open tenders. A later notice can move or end a closing date: before
   saying one tender is open or when it closes, read it with `tenderned_tender` and follow `actueel`.
   A published award does not always end it: with the closing date still ahead, a tender per lot or a dynamic
   purchasing system (`aardCode` IDA or IDY, one award per mini-competition) can still take bids. A termination
   (VBE) does end it. Report what the note says.
4. Details of a hit: `tenderned_tender` with its `publicatieId`. Winners and amounts: see below.
5. Counts: `tenderned_count`, with `groupBy` for a breakdown (max 12 groups): `jaar`, `maand` (at most 24 months, default
   the last 12), `publicatieType`, `procedure`, `typeOpdracht`, `niveau`, `soortOpdrachtgever`, `regio`, `aard`, `cpv`,
   `opdrachtgever`. Name the groups you want for CPV and buyers (`cpv` or `opdrachtgever` lists, 2 to 10 and 2 to 5
   values, become the groups): TenderNed has no facet endpoint. Groups of `typeOpdracht` and `cpv` can overlap, so read
   `totaal` and not the sum.
6. Answer with the publication id or URL, the date and the buyer.

## Interpreting results

- `publicatieType`: MAC marktconsultatie, VAK vooraankondiging, AAO aankondiging opdracht, REC rectificatie, AGO
  aankondiging gegunde opdracht, AAW aankondiging van een wijziging, VBE vroegtijdige beëindiging (no filter of its own:
  TenderNed ignores a filter on it; AGO returns them too). One procedure has several publications.
- **AAO vs AGO counting:** count AAO for "tenders started". An AGO count includes early terminations (VBE),
  so it is not a number of awards: say so. Counting all types double-counts procedures.
- CPV codes are 8 digits (`72000000`; an optional check digit `-5` is accepted). A code includes its sub-codes:
  `72000000` (IT services) covers `72200000` (software) and below. Give the most specific code that fits; several codes
  are OR'ed.
- `regio` is the place of performance (NUTS province or code), not the buyer's seat. Utrecht (NL35, older NL31) and
  Zuid-Holland (NL36, older NL33) were renumbered, as were some sub-regions elsewhere (NL32A, NL415, …): the tools
  search old and new codes.
- `typeOpdracht` W werken, D diensten, L leveringen. `niveau` EU (European procedure) or NL (national).
- Winners (winnaars) and amounts (bedragen) come only from eForms notices (2023 onwards). For older notices set
  `tekst` true and read the text; the result says which layout the notice has. Amounts are best-effort: say that they
  come from the notice.
- Notice text has personal contact details removed. Documents are links to TenderNed (not fetched).
- Sluitingsdatum is Amsterdam local time; null means no closing date (e.g. a vooraankondiging).

## Gotchas

- At most 10 000 rows are reachable per filter set (`pagina` × `limit`); totals stay exact. Narrow the filters or split
  by period.
- Coverage is complete from about mid-2021 (2021-07-01); older years are only partly kept (2017 982, 2020 2 695, 2021 15 017
  publications, then 22 000 to 28 000 a year). Do not read counts of earlier periods as market size or trend; the tools add
  a note when a period starts before then or has no start.
- A name filter on buyers matches TenderNed's registered entities, not the real-world organisation structure.
- Bulk analysis (all winners, contract values over years): the half-yearly dataset files at
  https://www.tenderned.nl/cms/aanbesteden-in-cijfers/datasets-aanbestedingen. Not available through the tools; point the
  user there.
- The documented TenderNed XML API needs credentials by e-mail and is not used.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Keyless GET, JSON. No documented rate limit: keep to a
few requests per second. Unknown query parameters are silently ignored (check totals), repeated keys mean OR
(`typeOpdracht=D&typeOpdracht=W`), `page` 0-99, `size` 1-100. Invalid codes answer 422 with a `message`.
Base `https://www.tenderned.nl/papi/tenderned-rs-tns/v2`.

| Need | Request |
|---|---|
| Newest publications | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=10` |
| AAO count in 2025 (`totalElements`) | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=1&publicatieType=AAO&publicatieDatumVanaf=2025-01-01&publicatieDatumTot=2025-12-31` |
| Open tenders, CPV 72000000 (with sub-codes) | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=10&sluitingsDatumPreset=TKM&cpvCodes=72000000-0` |
| Free text plus province (NUTS) | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=10&search=software&nutsCodes=NL35&nutsCodes=NL31` |
| Find a buyer id | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/aanbestedendediensten?page=0&size=10&search=Utrecht` |
| Publications of one buyer, diensten or werken | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?page=0&size=10&aanbestedendeDienstId=bc92f1f7ef587563dcb1295f3d23420d&typeOpdracht=D&typeOpdracht=W` |
| One publication | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties/454829` |
| Its documents / related notices | `…/publicaties/454829/documenten` · `…/publicaties/454829/gerelateerd` |

- `cpvCodes` needs the `12345678-9` format (the check digit is not validated). Amounts and winners are not in the JSON:
  they sit in `…/publicaties/<id>/html`.
- Cite the URL and "TenderNed" (CC0).
