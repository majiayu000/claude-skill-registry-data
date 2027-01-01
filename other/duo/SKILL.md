---
name: duo
description: "Dutch schools and education figures from DUO Onderwijsdata (duo_* tools): find primary, secondary, special, mbo and hbo/wo schools with address, board and BRIN code; per school pupils, advice to secondary school, doorstroomtoets, reference levels, prognosis (exam results on request); exam pass rates per school, gemeente and province; mbo, hbo and university students, first-years and graduates. Use whenever the user asks about a Dutch school or student numbers, even when DUO isn't named (\"basisscholen in Enschede\", \"slagingspercentage havo per school\", \"hoeveel leerlingen heeft deze school\", \"hoeveel studenten heeft Saxion\", \"welk schooladvies krijgen leerlingen\", \"secondary school exam results\"). Not for national education statistics or education level of the population (cbs-data), school buildings on a map (pdok), or DUO student loans and diplomas of a person."
---

# DUO Onderwijsdata (schools, pupils, exams, students)

Source: DUO (Dienst Uitvoering Onderwijs), https://onderwijsdata.duo.nl. Licence CC BY: name DUO in the answer. No key.

Never quote school figures from memory.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `duo_query` reads any other DUO table.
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/duo.md

## When to use

- Which schools are in a place, or a school's address, board, BRIN → `duo_schools`
- One school (pupils per year, advice, final test, reference levels) → `duo_school`
- Exam pass rates, comparing schools or municipalities → `duo_exams`
- mbo, hbo and university students, first-years, graduates → `duo_students`
- Kwaliteitsoordelen (inspection ratings), pupils by age or home postcode, funding, forecasts, other tables → `duo_query`
- Not this source: national education statistics, education level of residents → `cbs-data`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find schools | `duo_schools` | `zoek`, `gemeente`, `plaats`, `postcode`, `niveau`, `denominatie`, `bestuur`, `limit`, `offset` |
| One school | `duo_school` | `school`, `niveau`, `jaren`, `examens` |
| Exam results | `duo_exams` | `school`, `gemeente`, `provincie`, `onderwijstype`, `profiel`, `jaar`, `geslacht`, `per`, `minKandidaten`, `volgorde`, `limit` |
| Students | `duo_students` | `onderwijs`, `maat`, `per`, `instelling`, `gemeente`, `provincie`, `onderdeel`, `opleiding`, `geslacht`, `jaar`, `limit` |
| Any table | `duo_query` | `dataset`, `tabel`, `schema`, `filter`, `zoek`, `kolommen`, `sorteer`, `limit`, `offset` |

## Workflow

1. A named school: `duo_school` with the name; if it lists several locations, take the BRIN6 code.
   Exam results are one file download from duo.nl: only when the user asks about them, `examens: true` on
   `duo_school`, or `duo_exams`.
2. "Best schools": `duo_exams` with `per` "school" and an `onderwijstype`; keep the minimum number of candidates and say
   that small groups swing from year to year. Pass rates say little about school quality on their own.
3. Always give the school year with a figure, and name DUO.

## Small groups

DUO hides groups of 1 to 4 people: `<5` (-1 in the data). Never add or average them as numbers. The tools give totals
as a range ("93-96") when one is included; quote the range. A pass rate can be a single number or a narrower range
than the counts suggest: DUO publishes the percentage of each cell, also where it hides the counts. Rankings with
`volgorde` "hoog" sort on the lowest possible rate, "laag" on the highest possible one.

## Gotchas

- A BRIN code has 4 characters (the school, `00AH`); 6 characters name one location (`00AH00`).
- `jaar` is the first year of a school year: 2024 = 2024-2025. Graduates (hbo/wo) are per diploma year.
- Numeric codes: DUO publishes no code list. The names below were derived by comparing DUO's data with its own files,
  so say so when it matters.
  - `ADVIES` (schooladviezen): 1 VSO, 2 PRO, 3 VMBO-B, 4 VMBO-B/K, 5 VMBO-K, 6 VMBO-K/GT, 7 VMBO-GT, 8 VMBO-GT/HAVO,
    9 HAVO, 10 HAVO/VWO, 11 VWO, 12 unknown. Checked for 2021-2022 to 2024-2025; older years are assumed the same.
  - `DOORSTROOMTOETS_PO` (reference levels): 0011 CET, 0012 ROUTE 8, 0013 IEP, 0014 DIA, 0016 AMN, 0017 DOE, 0018 LIB.
- One school's test rows are per `leerjaar` (group 7 and 8); `gemiddeldeScore` null means DUO gives none.
- `instelling` in `duo_students` must be one institution: a name that matches several is an error listing the codes.
- Secondary school pupil counts in `duo_school` come from a table that ends in an old school year.
- zittenblijvers are only pupils of 12 or older still in group 8.
- mbo gemeente and provincie are the institution's, not where students live or are taught.
- hbo/wo: no table combines sex with programme or study form. `inschrijvingen` counts second enrolments too.
- Former municipalities and villages: give the current gemeente, or `plaats`.
- The exam file can keep a gemeente name from before a merger. `duo_exams` cannot place those rows under a current
  gemeente: a note counts them and names the old gemeente.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). CKAN datastore, JSON, no key, no published rate limit:
keep to a few requests per second.

| Need | Request |
|---|---|
| All datasets with their resource ids | `https://onderwijsdata.duo.nl/api/3/action/package_search?rows=200` |
| Pupils of one primary school per year | `https://onderwijsdata.duo.nl/api/3/action/datastore_search?resource_id=9278ae97-4014-49f4-91fc-8cc255c2595d&filters=%7B%22INSTELLINGSCODE%22%3A%2200AP%22%7D&limit=100` |
| Secondary school locations in a gemeente | `https://onderwijsdata.duo.nl/api/3/action/datastore_search?resource_id=5187f8d5-ff9c-4284-8e06-4311f0354956&filters=%7B%22GEMEENTENAAM%22%3A%22ENSCHEDE%22%7D&limit=100` |
| Exam results, five school years (CSV, `;`, about 4 MB) | `https://duo.nl/open_onderwijsdata/images/examenkandidaten-en-geslaagden-2020-2025.csv` |

- Resource ids can change: take them from `package_search`. `filters` matches exactly (gemeente names in upper case);
  an unknown value gives `total` 0, not an error. `datastore_search_sql` is blocked and `distinct=true` is incomplete.
- `-1` in a count column means 1 to 4 people.
- Text values are padded in some years ("LIB       "): an exact filter must send every spelling.
