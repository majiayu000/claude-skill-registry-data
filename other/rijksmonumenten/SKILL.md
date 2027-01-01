---
name: rijksmonumenten
description: "Dutch national monuments (rijksmonumenten) from the register of the Rijksdienst voor het Cultureel Erfgoed (rce_* tools): whether an address or number is protected, with function, building period, architect, style, description and complex; search by gemeente, woonplaats, provincie, original use, words, architect, construction year or near a point; counts per gemeente, provincie or function. Use whenever the user asks about a monument, listed building or protected heritage in the Netherlands, or about the history of a protected building, even when RCE isn't named (\"is dit pand een monument\", \"wie was de architect\", \"monumenten in de buurt\", \"hoeveel molens zijn beschermd\", \"listed building\"). Not for the bouwjaar or size of an ordinary building (pdok), permits for work on a monument (bekendmakingen), the text of the Erfgoedwet (wetten), subsidies (rijksfinancien), or gemeentelijke and provinciale monuments and museums (not in this register)."
---

# National monuments (RCE)

Source: the rijksmonumentenregister of the Rijksdienst voor het Cultureel Erfgoed (RCE), read as linked data.
CC BY 4.0, no key, updated daily.

Never say from memory that a building is or is not a monument — query it.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** fetch a SPARQL request of "Direct API fallback" below with
   `overheid_get` (skill `overheid-data`), if the server offers it (`RAW_TOOLS` can switch it off).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/rce.md

## When to use

- Is this building a monument; who designed it, when, what for → `rce_monument`
- Which monuments are in a place, of a kind, by an architect, or near a point → `rce_search`
- How many, and where the most are → `rce_count`
- Not this source: bouwjaar, size or use of an ordinary building → `pdok`; permits for work on a monument →
  `bekendmakingen`; the Erfgoedwet → `wetten`; subsidies → `rijksfinancien`. Gemeentelijke and provinciale
  monuments, protected townscapes, museums and opening times are not in this register.

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| One monument | `rce_monument` | `adres` or `nummer`, `maxTekens`, `maxOnderdelen` |
| A list | `rce_search` | `gemeente`, `woonplaats`, `provincie`, `functie`, `tekst`, `architect`, `bouwjaarVan`, `bouwjaarTot`, `aard`, `bij`, `straalM`, `limit` |
| Counts | `rce_count` | `per` (gemeente, provincie, functie, aard), the same filters, `top` |

## Workflow

1. An address, a monument number or a complex number goes straight to `rce_monument` (`"Dam 9 Amsterdam"`,
   `"1012JS 9"`, `518422`).
2. A building by name ("het stadhuis van …"): `rce_search` with `tekst` and `gemeente` or `woonplaats`, then
   `rce_monument` with the number.
3. A kind of building: `functie` (`"molens"`, `"kerk"`, `"kasteel"`). It matches the **original** use. `tekst`
   matches words in the name and description.
4. Around a place: `bij` with an address, postcode + number or `"lat,lon"`, and `straalM`.

## Interpreting results

- Cite "Rijksdienst voor het Cultureel Erfgoed (RCE), CC BY 4.0" and the monument's register page (`pagina`).
- `rijksmonument` is `true`, `false` or `null`. `false` only when the register itself says so (status "geen
  rijksmonument" or "voorbeschermd"). `null` is **not** a no: nothing is registered under that address or number.
- **4,901 of the 63,132 monuments have no BAG address** (2026-12-22), so an address lookup cannot find them.
  `kandidaten` lists up to 10 of those within 75 m, nearest first, and `aantalKandidaten` how many there are: compare
  them with the building (the Anne Frank House, Prinsengracht 263, is one) before saying anything. They also come
  with an address whose only monument is "geen rijksmonument". Without a candidate an unmatched address is most
  likely not a rijksmonument.
- **Only rijksmonumenten (national).** A building can still be a gemeentelijk or provinciaal monument, which this
  register does not contain. Say that.
- A complex number answers `complex`: its parts with their own status and the `complexen/<nr>` page. A monument
  in a complex lists it under `complexen`.
- An address result can name other additions at the same house number (`ookOpDitHuisnummer`): they are not
  registered under the asked address, but in a split house they can be the same building: compare them. A `melding` that a monument is registered at the plain number means the letter or toevoeging
  may not be part of it.
- **Built year is known for 16,514 of the 63,132 monuments** (2026-12-22). A `bouwjaarVan`/`bouwjaarTot` result is
  never a full list or count; say so.
- **339 monuments have no gemeente** (2026-12-22): they cannot match `gemeente` and are in no row per gemeente.
  `zonderGemeente` in `rce_count` gives the number for the filters used.
- A monument with several original functions counts in each: rows per function add up to more than the total.
- A search around a point misses the few monuments without coordinates.
- Lists show one address per monument (`meerAdressen` says how many more); one monument shows the first 20.

## Gotchas

- Gemeenten go by their current name. A former gemeente is often a `woonplaats`.
- Two gemeenten are called Bergen: give `"Bergen (L)"` or `"Bergen (NH)"`.
- Some woonplaats names occur in several gemeenten (Laren): they are counted together and `notities` gives the
  number per gemeente. Add `gemeente` for one of them.
- `tekst` and `architect` take at most 4 words together; put a phrase in quotes.
- The description is the text written at listing, often decades old: the present use can differ.
- `architect` is a text match on the name of a person with the architect role, and only about 5,600 monuments (9%)
  have one (2026-12-22). Search the name with `tekst` too: the Rietveld Schröder House names Rietveld only in its
  description. A name that matches nothing is retried on the surname (before a comma, else the last word), as a
  whole word; after a slow search it is only suggested. `architecten` shows who matched (several people can share a
  surname).

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). SPARQL over HTTP GET, no key, at
`https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/cho/services/cho/sparql?query=<URL-encoded query>` with
`Accept: application/sparql-results+json`. Start every query with these prefixes:

```sparql
PREFIX ceo: <https://linkeddata.cultureelerfgoed.nl/def/ceo#>
PREFIX rm: <https://data.cultureelerfgoed.nl/term/id/rn/2/>
```

Name, status and address point of one number:

```sparql
SELECT DISTINCT ?naam ?status ?wkt WHERE {
  ?s ceo:rijksmonumentnummer "518422" ; ceo:heeftJuridischeStatus ?status .
  OPTIONAL { ?s ceo:heeftNaam/ceo:naam ?naam }
  OPTIONAL { ?s ceo:heeftGeometrie/<http://www.opengis.net/ont/geosparql#asWKT> ?wkt }
} LIMIT 10
```

The numbers at a postcode and house number, with their status:

```sparql
SELECT DISTINCT ?nr ?status WHERE {
  ?x ceo:postcode "1012JS" ; ceo:huisnummer ?h . FILTER(REGEX(STR(?h), "^9([^0-9]|$)"))
  ?r ceo:heeftBAGRelatie ?x . ?s ceo:heeftBasisregistratieRelatie ?r ;
  ceo:rijksmonumentnummer ?nr ; ceo:heeftJuridischeStatus ?status
} LIMIT 20
```

The number of rijksmonumenten in a gemeente:

```sparql
SELECT (COUNT(DISTINCT ?s) AS ?aantal) WHERE {
  ?s ceo:heeftJuridischeStatus rm:b2d9a59a-fe1e-4552-9a05-3c2acddff864 ;
     ceo:heeftBasisregistratieRelatie/ceo:gemeentenaam "Enschede"
} LIMIT 1
```

- Protected means status `rm:b2d9a59a-fe1e-4552-9a05-3c2acddff864`. Other statuses are not rijksmonumenten.
- Always `DISTINCT` (the data repeats triples) and a `LIMIT`.
- Never put unescaped user text in a query.
- Cite the number and `https://monumentenregister.cultureelerfgoed.nl/monumenten/<nummer>`.
