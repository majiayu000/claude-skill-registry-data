---
name: algoritmeregister
description: "Algoritmeregister (algoritmes.overheid.nl, Ministerie van BZK; algoritmes_* tools): the ~1 700 algorithms and AI systems that Dutch government bodies registered, per gemeente, provincie, waterschap, ministerie, uitvoeringsorganisatie. Find them by organisation, topic, policy area, supplier or impact assessment (IAMA, DPIA, DEDA, FRAIA), count them per organisation or type, read one with purpose, legal basis, risks and human oversight. Use whenever the user asks which algorithms or AI the government uses, even when the register isn't named (\"welke algoritmes gebruikt de Belastingdienst\", \"welke gemeenten gebruiken fraudedetectie of risicoprofilering\", \"hoog-risico AI-systemen van de overheid\", \"is er een IAMA gedaan voor dit algoritme\", \"AI-systemen bij gemeente Utrecht\", \"government algorithms registry\"). Not for algorithm or AI statistics (cbs-data), AI legislation (wetten) or other datasets (overheid-data)."
---

# Algoritmeregister (algoritmes)

Source: algoritmes.overheid.nl, run by the Ministerie van Binnenlandse Zaken en Koninkrijksrelaties (BZK). About 1 700
algoritmebeschrijvingen (1 718 on 2026-12-21) of algorithms and AI systems that government bodies registered: gemeenten,
provincies, waterschappen, ministeries, agentschappen, zelfstandige bestuursorganen. Free reuse of texts (Copyright
page), no key. New records appear continuously.

Registration is partly voluntary and incomplete: no hit for a body does not mean it uses no algorithm. Say so when
the answer depends on absence.

Never quote records from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `algoritmes.overheid.nl` (a POST with `body`, skill
   `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/algoritmes.md

## When to use

- Which algorithms a body registered → `algoritmes_search` with `organisatie`
- Which bodies use an algorithm kind (fraudedetectie, risicoprofiel, chatbot) → `algoritmes_search` with `zoek` and `groepeerOp`
- How many per organisation type, ministry, policy area, supplier or impact assessment → `algoritmes_search` with `groepeerOp`
- Purpose, legal basis, impact assessments, data, risks and human oversight of one algorithm → `algoritmes_detail`
- Not this source: AI or algorithm statistics (CBS) → `cbs-data`; the text of AI laws → `wetten`; Woo-besluiten → `woo`; other datasets → `overheid-data`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find algorithms, or count them per value | `algoritmes_search` | `zoek`, `organisatie`, `organisatietype`, `ministerie`, `categorie`, `status`, `publicatiecategorie`, `impacttoets`, `leverancier`, `groepeerOp`, `limit`, `top`, `pagina` |
| One algorithm in full | `algoritmes_detail` | `lars` |

There is no raw tool: for other requests use `overheid_get` on `algoritmes.overheid.nl` (skill `overheid-data`).

## Workflow

1. A body: `algoritmes_search` with `organisatie` (name or org id). Rows are newest registered first.
2. A topic: `zoek`. Read the filters recipe below before you trust the count.
3. Counts or "which bodies": `groepeerOp` with the same filters. It returns counts per value and no rows.
4. One algorithm: `algoritmes_detail` with the `lars` of a row.
5. Answer with `lars`, name, organisation and `url`; name the register as the source and say it is incomplete.

## Filters recipe

- **`zoek` is full text over every field**, including the risk, data and legal-basis sections. All words must occur in
  one record, in any form ("parkeren" also finds "parkeer"). Use one or two common words: `fraude`, `chatbot`,
  `kenteken`, `risicoprofiel`. It over-matches on names: "Utrecht" finds both Gemeente and Provincie Utrecht. For one
  body use `organisatie`, not `zoek`. Short words can match another word
  ("mest" finds "meest", "SyRI" finds "Syrië"): check that the rows hold your word before you call a body a user of it.
- **`NO EXACT MATCH` in `notities`:** when no record has the words, the register silently returns records with similar
  words ("bijstandsfraude": 64 records, none with that word). Those rows and counts are not evidence: never report
  them as users of X. Search again with one shorter, more common word (`fraude`, `bijstand`).
- **Which gemeenten use X:** `zoek` + `organisatietype` gemeente + `groepeerOp` organisatie. Each group is a
  gemeente with the number of matching records; read some rows of the top groups before you name them.
- **`organisatie` vs `ministerie`:** `organisatie` takes a name or org id and includes sub-organisations. Only
  Economische Zaken en Klimaat, Financiën, Justitie en Veiligheid and Volksgezondheid, Welzijn en Sport have
  sub-organisations (the Belastingdienst under Financiën), so a ministry named in `organisatie` covers
  its own tree. `ministerie` is something else: the bodies related to a ministry (UWV and the SVB under
  Sociale Zaken en Werkgelegenheid). To cover both, run both.
- **`organisatietype`** separates look-alikes (gemeente vs provincie vs waterschap). Values: gemeente, provincie,
  waterschap, ministerie, agentschap, zelfstandig_bestuursorgaan, organisatieonderdeel, … The error lists them all.
  Omgevingsdiensten, GGD's and veiligheidsregio's all sit under `veiligheidsregio` ("Regionaal samenwerkingsorgaan");
  the UWV and the SVB are zelfstandig_bestuursorgaan.
- **`leverancier`:** every spelling is its own value ("Xxllnc" 70, "xxllnc" 10; "Centric" 5, "Centric Netherlands BV"
  79). The tool takes one and names the others with their counts in `notities`: query those too before you give a total.
- **Impact assessments:** `impacttoets` takes the short form (IAMA, DPIA, DEDA, FRAIA, AIIA, …). `publicatiecategorie`
  is one of "Impactvolle algoritmes", "Hoog-risico AI-systeem", "Overige algoritmes".
- **Groups overlap or add up to more than `totaal`:** categorie and impacttoets are multi-valued; organisatie groups
  of a parent count their whole tree (`heeftOnderdelen`), also when `organisatietype` is set. A filtered field lists only
  the selected value, but with categorie and impacttoets also the other values of the same records. The result says so
  in `notities`.
- **Gemeente org ids are CBS codes** (`gm0344` = Utrecht): join with `cbs_*` to compare per inwoner.

## Interpreting results

- Search: `totaal`, `pagina`, `getoond`, `algoritmes` (rows with `lars`, `naam`, `organisatie`, `orgId`, `status`,
  `publicatiecategorie`, `categorie`, `impacttoetsen`, `begin`, `geregistreerd`, `samenvatting`, `url`). More pages:
  `pagina`. With `groepeerOp`: `groepen` (`waarde`, `label`, `aantal`) and no rows.
- Detail: identity plus plain-text sections (`doel`, `proportionaliteit`, `wettelijkeGrondslag`, `impacttoetsen`,
  `bronnen`, `methodenEnModellen`, `menselijkeTussenkomst`, `risicobeheer`, …), and when registered the body's own page
  (`eigenPagina`), source code (`broncode`) and processing register (`verwerkingsregister`). Long texts are cut and
  `notities` names the cut fields. A missing section is empty in the register, not "no".
- `begin` is the start of use (a month, as the body wrote it), `geregistreerd` when the record was registered.
- `organisatie` shows which organisation a name was taken as: check it. Abbreviations (UWV, RVO, BZK) work. An
  ambiguous name is an error with candidates. A name that is not found gives an empty result with the nearest names: it
  may be registered under another name, so try the full official name or `groepeerOp` organisatie before you say a body
  registered nothing.

## Gotchas

- An absent IAMA or DPIA in a record means none is registered, not that none was done: read `impacttoetsen` text.
- A record describes the algorithm as the body wrote it; it is not an audit.
- Bulk: the whole register is a CSV, `https://algoritmes.overheid.nl/api/downloads/NLD?filetype=csv` (about 1 700
  rows, all fields). No tool fetches it: use it only when a question needs every record, and only on request.
- Always cite `lars` and `url`.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://algoritmes.overheid.nl/api`, JSON, no
key, no published rate limit: keep to a few requests per second. Not a documented third-party API (OpenAPI at
`/api/openapi.json`); use only the register routes below. Cite the `lars` and
`https://algoritmes.overheid.nl/nl/algoritme/<lars>`.

| Need | Request |
|---|---|
| Search (one page of full records, plus `filter_data` with counts) | `curl -s -X POST https://algoritmes.overheid.nl/api/algoritme/NLD -H 'content-type: application/json' -d '{"page":1,"limit":10,"searchtext":"fraude","organisationtype":"gemeente"}'` |
| Counts for a filter set without rows (read `filter_data`) | `curl -s -X POST https://algoritmes.overheid.nl/api/algoritme/NLD -H 'content-type: application/json' -d '{"page":1,"limit":1,"organisationtype":"gemeente"}'` |
| One organisation with its sub-organisations (Financiën: 150 records) | `curl -s -X POST https://algoritmes.overheid.nl/api/algoritme/NLD -H 'content-type: application/json' -d '{"page":1,"limit":10,"organisation":"mnre1090","include_children":true}'` |
| High-risk AI systems | `curl -s -X POST https://algoritmes.overheid.nl/api/algoritme/NLD -H 'content-type: application/json' -d '{"page":1,"limit":10,"publicationcategory":"Hoog-risico AI-systeem"}'` |
| One record by LARS code (unknown → 404 `{"detail":"Kan algoritme niet vinden."}`) | `https://algoritmes.overheid.nl/api/algoritme/NLD/91425951` |
| Whole register as CSV | `https://algoritmes.overheid.nl/api/downloads/NLD?filetype=csv` |

- Filter values match exactly and case-sensitively: `organisation` is an org id (`gm0344`, `pv26`, `mnre1090`, a
  number; a name gives 0 hits), `organisationtype` a key (`gemeente`, `zelfstandig_bestuursorgaan`), `status` and
  `publicationcategory` the exact label. Find keys in `filter_data` (`organisation[].key`, `organisationtype[].key`).
- `searchtext` is full text over all fields: use `organisation` for a body. When no record has all the words, the answer
  holds records with similar words, without a sign of it: check that the results contain your words before you use
  them or their counts. Answers are newest registered first
  (`sort_option` is ignored); `limit` is at most 100. Results are full records of about 12 KB each: keep `limit` low.
- `organisation` + `include_children` covers only the sub-organisations of a ministry; `relatie_ministerie` (e.g.
  `"Financiën"`) is the related bodies.
- Texts are HTML strings; the record `url` field is the body's own page or null: build the register page from the `lars`.
