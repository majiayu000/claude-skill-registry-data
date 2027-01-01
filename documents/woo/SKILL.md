---
name: woo
description: "Published Dutch government documents from open.overheid.nl (Wet open overheid; woo_* tools): Woo-besluiten on information requests with the released documents, beslisnota's, reports, advice, convenanten and letters of ministries, gemeenten, provincies, waterschappen and agencies. Search by words, publisher, category, document type, theme and date, count them per value, and read the PDF text. Use whenever the user asks what a government body disclosed or published, even when open.overheid.nl isn't named (\"Woo-besluiten van gemeente Utrecht over warmtenetten\", \"welk Woo-verzoek ging over Schiphol\", \"beslisnota bij die Kamerbrief\", \"onderzoeksrapporten van het ministerie van VWS\", \"documents released under the Dutch freedom of information act\"). Not for Kamerstukken, votes or debates (tweede-kamer), law text (wetten), Gemeenteblad and Staatscourant notices or permits (bekendmakingen), council papers (raadsinformatie), or how to write a Woo request."
---

# Woo documents (open.overheid.nl)

Source: open.overheid.nl, the national platform for documents that government bodies publish under the Wet open
overheid (Woo), run by KOOP (Ministerie van BZK). CC0 1.0 unless a document states otherwise
(https://www.open-overheid.nl/copyright), no key.

Publication is still being phased in: not every body publishes here, and many publish Woo decisions on their own site
only. No hit does not mean nothing was disclosed. Say so when the answer depends on absence.

Never quote documents from memory — search and read them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `open.overheid.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/woo.md

## When to use

- What a body disclosed or published about a subject → `woo_search` with `zoek` and `organisatie`
- Woo decisions on information requests → `woo_search` with `soort` "Woo-besluit"
- How many per publisher, category, type or theme → `woo_search` with `groepeerOp`
- What a document says, its date, reference numbers and files → `woo_document`
- Not this source: Kamerstukken, votes, debates → `tweede-kamer`; the text of a law → `wetten`; Gemeenteblad,
  Staatscourant and permits → `bekendmakingen`; raadsvoorstellen, moties and agendas → `raadsinformatie`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find documents, or count them per value | `woo_search` | `zoek`, `organisatie`, `categorie`, `soort`, `thema`, `van`, `tot`, `sorteer`, `groepeerOp`, `top`, `limit`, `offset` |
| Read one document | `woo_document` | `id`, `max`, `offset`, `zoek`, `bestand` |

There is no raw tool: for other requests use `overheid_get` on `open.overheid.nl` (skill `overheid-data`).

## Workflow

1. `woo_search` with the fewest filters that answer the question. `organisatie` and `categorie` narrow best.
2. Counts or "who published most": `groepeerOp` with the same filters. It returns counts per value and no rows.
3. Read `gefilterd` in the result: it shows which publisher, category, type or theme your name was taken as.
4. `woo_document` with the `id` of a row. Long document: first `zoek` for the passages, then `offset` at the hit.
5. Answer with title, publisher, date and `link`; name open.overheid.nl as the source.

## Filters recipe

- **`zoek` needs all words**; there are no phrases and no OR. A trailing `*` matches prefixes (`warmte*`).
- **Woo decisions: use `soort`, not `categorie`.** `soort` "Woo-besluit" is the document type "beslissing op
  Wob-/Woo-verzoek". The category "Woo-besluiten" is filled for only part of them (none of 2022).
- **`organisatie`** takes the name as published ("gemeente Utrecht", "Rijkswaterstaat") or an abbreviation (BZK, VWS,
  OCW, NVWA). It matches the responsible body. A plain "Utrecht" is taken as gemeente Utrecht, and `notes` names the
  other bodies with that name: query "provincie Utrecht" when the question means the province.
- **Provinciaal blad of Utrecht, Groningen and Limburg** is filed under gemeente Utrecht, gemeente Groningen and
  waterschap Limburg: add `soort` "Provinciaal blad" there. `notes` says so.
- **Renamed ministries file under their own name** (Economische Zaken, Economische Zaken en Klimaat, Klimaat en
  Groene Groei). `notes` names the sibling names with their counts: query those too before you give a total.
- **Names are resolved against the live list.** An unknown name is an error with the nearest values, never an empty
  result: take one of those.
- **`van` / `tot`** filter on the publication date, not on the date of the request or decision. For periods before July
  2024 the tool starts a day earlier (see "Gotchas"): check the dates at the edges with `woo_document` before you give
  an exact count or list for the period.

## Interpreting results

- Search: `totaal`, `getoond`, `volgende` (pass it as `offset`), `documenten` (`id`, `titel`, `publisher`, `datum`,
  `aanbieder`, `fragment`, `link`). `publisher` is who published the record, which can differ from the responsible
  body that `organisatie` filters and counts on (`woo_document` shows that one). With `groepeerOp`: `groepen` (`naam`, `aantal`) and no rows.
- `notes` says when many matches are parliamentary papers, laws or gazette items. They stay in the results; the tools of
  `tweede-kamer`, `wetten` and `bekendmakingen` read them with more structure.
- Document: metadata, `bestanden`, then `tekens` (length of the text), `tekst` and, when cut, `volgende`. With `zoek`:
  `treffers` with an `offset` and a `fragment`.
- `aanbieder` says who supplied the record (Aanleverloket, officielebekendmakingen.nl, a harvester). `bronUrl` is the
  body's own page, when registered.

## Gotchas

- A scanned PDF has no text: the result says so. Give the user the `link`.
- Speeches, press releases and circulars often have no file: you get the metadata, `omschrijving` and the `link`.
- One Woo request can be split over several records (the decision, the inventory, each batch of documents): search on
  the reference number (`kenmerk`) or subject to find the others.
- A date is the publication date on the platform, which can be long after the document was written.
- **Search dates before July 2024 can be one day early**, and the upstream date filter works on the same shifted day.
  `woo_document` has the right date: cite that one.
- Blacked-out passages are the body's own: they are not in the text.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base
`https://open.overheid.nl/overheid/openbaarmakingen/api/v0`, JSON, no key, no published rate limit: keep to a few
requests per second.

| Need | Request |
|---|---|
| Search (rows and `filters` with counts per value) | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/zoek?zoektekst=warmtenet&aantalResultaten=10&start=0` |
| One publisher, newest first | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/zoek?organisatie=gemeente+Utrecht&sort=publicatiedatum&aantalResultaten=10` |
| A name with a comma (encode it twice, `%252C`) | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/zoek?organisatie=ministerie+van+Onderwijs%252C+Cultuur+en+Wetenschap&aantalResultaten=10` |
| Woo decisions published in a period (dates dd-mm-yyyy) | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/zoek?documentsoort=beslissing+op+Wob-%2FWoo-verzoek&publicatiedatumVan=01-01-2026&publicatiedatumTot=30-06-2026&aantalResultaten=10` |
| One record with its files | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/zoek/739388a0-ed19-4dd3-be9f-6b90fed10d98` |
| The PDF of a record | `https://open.overheid.nl/documenten/739388a0-ed19-4dd3-be9f-6b90fed10d98` |

- Before July 2024, `openbaarmakingsdatum` in `/zoek` and the date filter can be one day early: start
  `publicatiedatumVan` a day earlier and take the date from the record (`/zoek/<id>`).
- The search words go in `zoektekst`; unknown parameters such as `q` are ignored and you get everything.
- `aantalResultaten` is 10, 20 or 50 (anything else: 400); page with `start`. `informatiecategorie`, `documentsoort`,
  `thema` and `organisatie` take the exact value from `filters`.
- For officielebekendmakingen.nl records (`oep-…`) the download route returns an HTML page: use
  `versies[].bestanden[].url` of the record instead.
- Cite the title and `https://open.overheid.nl/documenten/<id>`.
