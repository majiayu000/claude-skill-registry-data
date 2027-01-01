---
name: rijksfinancien
description: "Dutch national budget and subsidy recipients from Rijksfinanciën (rijksfin_* tools): amounts per hoofdstuk (ministerie or fonds), artikel and deeper from the begrotingsstaten, ontwerpbegroting (OWB) next to jaarverslag (JV), and financiële instrumenten (realisatie): who received how much in subsidies, bijdragen, bekostiging, leningen and garanties, per ontvanger, regeling, hoofdstuk or artikel. Use whenever the user asks about the rijksbegroting, rijksuitgaven or rijkssubsidies, even when Rijksfinanciën isn't named (\"hoeveel geeft Defensie uit in 2025\", \"begroting Onderwijs per artikel\", \"ontwerpbegroting versus jaarverslag\", \"hoeveel subsidie kreeg de Universiteit Utrecht\", \"grootste subsidieontvangers\", \"how much does the Netherlands spend on…\"). Not for begrotingsdebatten, suppletoire begrotingen or Kamerstukken (tweede-kamer), gemeentelijke begrotingen, fiscale regelingen or zbo's (overheid-data), or macro figures and the staatsschuld (cbs-data)."
---

# Rijksfinanciën (rijksbegroting and subsidies)

Source: the open-data API of rijksfinancien.nl (Ministry of Finance), keyless, licence CC0 1.0. Cite "Rijksfinanciën",
the year, the fase and the `bron` URL a result returns.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rijksfin.md

## When to use

- Amounts per ministry or fund (hoofdstuk), per artikel or deeper; planned (OWB) against realised (JV) → `rijksfin_budget`
- Who received how much from the Rijk (subsidies, bijdragen, bekostiging, leningen, garanties), per ontvanger,
  regeling, hoofdstuk or artikel → `rijksfin_instruments`
- Debates about the begroting, motions, Kamerstukken, suppletoire begrotingen → `tweede-kamer`
- Not this source: a gemeente's or provincie's own budget, fiscale regelingen, zbo's → `overheid-data`; macro figures
  (staatsschuld, bbp, inflation) → `cbs-data`; applying for a subsidie → not data

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Every hoofdstuk with its code | `rijksfin_budget` | `jaar` |
| Artikelen of one hoofdstuk | `rijksfin_budget` | `jaar`, `hoofdstuk` (code `X` or name `Defensie`) |
| Deeper: artikelonderdeel, instrument, regeling | `rijksfin_budget` | `jaar`, `hoofdstuk`, `artikel`, `niveau` |
| Find an artikel or regeling by name | `rijksfin_budget` | `jaar`, `hoofdstuk`, `niveau`, `zoek` |
| A hoofdstuk over several years | `rijksfin_budget` | `jaar`, `totJaar`, `hoofdstuk`, `fase` |
| Biggest ontvangers of a year | `rijksfin_instruments` | `jaar` |
| Regelingen one ontvanger gets | `rijksfin_instruments` | `jaar`, `ontvanger` |
| Ontvangers of a regeling, hoofdstuk or artikel | `rijksfin_instruments` | `jaar`, `regeling`, `hoofdstuk` or `artikel` |
| Find an ontvanger or regeling by name | `rijksfin_instruments` | `jaar`, `lijst`, `zoek` |

## Workflow

1. Budget question: `rijksfin_budget` with only `jaar` to get the hoofdstuk codes (I, VII, X, A…), then `hoofdstuk`
   for its artikelen, then `artikel` or `niveau` + `zoek` to go deeper. Leave `fase` out to see OWB and JV side by side.
2. Subsidy question: `rijksfin_instruments` with `jaar` for the biggest ontvangers; filter on one name (exact, as the
   list shows it) to drill down. A name that matches nothing returns candidates.
3. Answer with the unit, the fase and the year. Say which of the two numbers you quote (OWB or JV).

## Interpreting results

- **Units.** `rijksfin_budget` amounts are x € 1 000 (`eenheid`: 12 244 137 means about € 12.2 bn). `rijksfin_instruments`
  amounts are whole euros and are realisatie (what was actually paid), not a plan.
- **Fases.** `OWB` is the ontwerpbegroting presented on Prinsjesdag (the September before the year); `JV` is the
  jaarverslag with the realisation, published in May after the year. Without `fase` both are returned with `verschil`
  (JV minus OWB). Other fases do not exist in the data: the suppletoire begrotingen (1e/2e suppletoire) are not served.
  For those, use `tweede-kamer`: the Kamerstukken of a begroting are dossier `<nummer>-<hoofdstuk>` (e.g. `36600-X`).
- **Years.** Budget tables: 2015 up to next year (next year is only OWB; JV runs up to last year; a JV that is not
  published yet comes back as a note). Instruments: 2017 up to last year.
- **`vuo`.** U uitgaven (default), O ontvangsten, V verplichtingen (complete for 2015 to 2017, partial for 2018 to
  2022, absent after that). Never add them together.
- **Regelingen have another number in each fase.** At niveau `regeling` OWB and JV are joined on name; `code` is the OWB one.
- **No grand total over hoofdstukken.** The fondsen (A, B, C, H, J, K, L…) pass contributions on to ministries, so adding
  all hoofdstukken counts money twice. Quote totals per hoofdstuk, or per artikel inside it.
- **Totals differ slightly** from the official begrotingsstaat: the tables are the source of truth here, say so.
- **Amounts can be negative** (corrections); rows are sorted on the signed amount, biggest first.
- **Privacy.** `rijksfin_instruments` does not list or look up ontvangers whose name looks like a person's; the result
  counts them in `nietGetoond`. The check goes by the shape of the name, so some organisations are hidden or refused too
  (say so when an expected one is missing). A name search returns totals only when nothing was hidden. Do not try to
  work around this (`overheid_get`, spelling variants) and do not name private persons from this data.
- **Names are cut** at about 40 characters by the source: one name can cover several ontvangers, and the same
  organisation can appear under spellings that differ.

## Gotchas

- `hoofdstuk` accepts the code (`VII`, `X`, `A`) or part of a name; an ambiguous name returns candidates as `code: naam`.
- Several years need `hoofdstuk`; more than 5 years need `fase`; at most 10 years.
- Hoofdstukken change between years (ministries are renamed, split or merged), and once between fases: Financiën is IXA and
  IXB in the OWB of 2025 and IX in its JV. A note names the code the other table uses; ask for that one too.
- Subsidies per ontvanger are realisatie of the instruments the Rijk itself pays; not what a gemeente or provincie
  pays out, and not toeslagen to citizens.
- `zoek` matches names, not meaning: try the word the begroting uses ("Programmauitgaven", "Bijdrage aan ZBO's"). In
  `rijksfin_budget` it finds any part of a name; in `rijksfin_instruments` only the start of a word ("praktijkleren", not
  "kleren"), and several words must all match.
- A big `verschil` is not always over- or underspending: in some years (2020, 2025) the OWB of XVI (VWS) counts
  premium-funded care (Zvw, Wlz) that the JV leaves out. A note warns when much of the money is in one phase only.
- An ontvanger or regeling with double quotes in its name cannot be drilled down: the source does not answer for it.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Keyless GET, JSON, 50 requests per second per client,
CC0. Base `https://www.rijksfinancien.nl/open-data/api/json`. Send a generic `User-Agent` and few requests: one hoofdstuk
and fase is about 50 to 250 KB, a whole year about 2 MB.

| Need | Request |
|---|---|
| One hoofdstuk (X = Defensie), OWB 2025 | `https://www.rijksfinancien.nl/open-data/api/json/budgettaire_tabellen?year=2025&phase=OWB&chapter=X` |
| The same, jaarverslag | `https://www.rijksfinancien.nl/open-data/api/json/budgettaire_tabellen?year=2024&phase=JV&chapter=X` |
| Years with instrument data | `https://www.rijksfinancien.nl/open-data/api/json/v2/financiele_instrumenten/available_years` |
| Biggest regelingen 2024 | `https://www.rijksfinancien.nl/open-data/api/json/v2/financiele_instrumenten/regelingen?jaar=2024&sort=amount%20desc&limit=25` |
| Search regelingen by name | `https://www.rijksfinancien.nl/open-data/api/json/v2/financiele_instrumenten/regelingen?jaar=2024&search=studie&sort=amount%20desc` |
| Regelingen of one ontvanger | `https://www.rijksfinancien.nl/open-data/api/json/v2/financiele_instrumenten?referrer=ontvanger&referrer_id=universiteit%20utrecht&type=regeling&jaar=2024` |

- `budgettaire_tabellen` rows: `jaar`, `fase`, `hoofdstuk_nummer`, `artikel_nummer`, `vuo`, `bedrag` (x € 1 000) and
  names per level. `year` and `phase` are required; an unknown `phase` is silently ignored (filter on `fase` yourself);
  a missing year answers 404 with `[]`. Sum `bedrag` for `vuo` U only, per hoofdstuk.
- The v2 year parameter is `jaar` (`year` is ignored); `limit` under 25 is ignored. Answers
  `{total, total_results, result:[{id, titel, bedrag}]}`, whole euros; the drill-down uses `title` and `amount`.
- The `ontvangers` list is not in this table on purpose: it holds private persons and the API does not mark them. Do not
  search or list them.
- Cite the URL and "Rijksfinanciën" (CC0).
