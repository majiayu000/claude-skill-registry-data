---
name: bekendmakingen
description: "Official announcements (officiële bekendmakingen, KOOP; bekendmakingen_* tools): Gemeenteblad, Provinciaal blad, Waterschapsblad, Blad gemeenschappelijke regeling, Staatscourant, Staatsblad and Tractatenblad. Find permits and decisions (omgevingsvergunning, evenementenvergunning, verkeersbesluit, verordening) per gemeente, provincie, waterschap or ministerie, by topic, activiteit or period, or near an address; count them per gemeente or soort; read one publication. Use whenever the user asks what a government published or permitted, even when bekendmakingen isn't named (\"welke omgevingsvergunningen zijn aangevraagd in mijn straat\", \"wat publiceerde gemeente Utrecht in het Gemeenteblad over parkeren\", \"Staatscourant regeling subsidie\", \"evenementenvergunning\", \"kapvergunning\", \"verkeersbesluit\", \"bekendmaking\", \"permits near my address\"). Not for Kamerstukken, Handelingen or Kamervragen (tweede-kamer), laws in force (wetten), Woo-besluiten and other datasets (overheid-data) or court rulings (rechtspraak)."
---

# Officiële bekendmakingen (bekendmakingen)

Source: officielebekendmakingen.nl (KOOP), searched through the SRU service on `repository.overheid.nl`. Seven bladen:
Gemeenteblad, Provinciaal blad, Waterschapsblad, Blad gemeenschappelijke regeling, Staatscourant, Staatsblad,
Tractatenblad. Permit announcements (aanvragen, verleende en geweigerde vergunningen, ontwerpbesluiten) are in the
Gemeenteblad, with the permit kind as `soort`. Licence CC0 1.0, no key. Refreshed continuously (tens of thousands of
publications a month).

Never quote publications from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `repository.overheid.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/bekendmakingen.md

## When to use

- Permits or decisions near an address or street (omgevingsvergunning, kapvergunning, evenementenvergunning) → `bekendmakingen_search` with `bij`
- What a gemeente, provincie or waterschap published on a topic or in a period → `bekendmakingen_search` with `organisatie` and `zoek`
- A Staatscourant regeling, a verordening or a verkeersbesluit by title or subject → `bekendmakingen_search` (`alleenTitel` for a known title)
- How many permits per gemeente, soort, blad or activiteit → `bekendmakingen_search` with `groepeerOp`
- Read one publication → `bekendmakingen_text` with its id
- Council process (agenda, moties, amendementen, debates, what was said) rather than the published result → `raadsinformatie` (`raad_search`, `raad_document`)
- Not this source: Kamerstukken, Handelingen, Kamervragen, the Kamer agenda → `tweede-kamer`; the text of a law in force → `wetten`; what the omgevingsplan or bestemmingsplan allows at an address → `omgevingswet`; Woo-besluiten → `woo`; other datasets (including local regulations in CVDR) → `overheid-data`; court rulings → `rechtspraak`

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find publications, or count them per value | `bekendmakingen_search` | `zoek`, `alleenTitel`, `blad`, `organisatie`, `organisatietype`, `soort`, `activiteit`, `van`, `tot`, `bij` (+ `straalM`), `limit`, `start`, `relevantie`, `groepeerOp` (+ `top`) |
| Text of one publication | `bekendmakingen_text` | `id` (for example `gmb-2026-594713`), `max`, `offset` |

There is no raw tool: for other SRU queries use `overheid_get` on `repository.overheid.nl` (skill `overheid-data`; it
shares the rate limit of these tools).

## Workflow

1. An address or street: `bekendmakingen_search` with `bij` (address, postcode or street; `straalM` default 500) and
   `soort` (for example `omgevingsvergunning`) or `activiteit` (bouwen, kappen, slopen). Newest first.
2. A gemeente and a topic: `organisatie` + `zoek` (add `blad` gemeenteblad, and `van`/`tot` for a period).
3. A known regeling or besluit: `zoek` with `alleenTitel` true, `blad` staatscourant (or the blad it is in).
4. Counts or "which gemeenten": `groepeerOp` (blad, soort, organisatie, organisatietype, activiteit) with the same
   filters; it returns counts per value and no items. Use it to learn the real `soort` values too.
5. Details of a hit: `bekendmakingen_text` with the `id`. Use `max` and `offset` for long texts.
6. Answer with the id, date, organisation and the `url`; say that the search shows publications, not the decision's
   current legal status (an appeal period is in `reactieTot`).

## Interpreting results

- `totaal` is the number of matches (the server's estimate); `getoond` the items returned; `volgende` is the `start`
  for the next page, absent on the last page (fewer items than `limit`, or no more hits). Items have `id`, `blad`, `datum`, `titel`, `organisatie`, `soort`,
  `activiteit`, `locatie`, `reactieTot`, `url` and, with `bij`, `afstandM`.
- `soort` is the rubriek as published (the permit kind or document kind), not the blad. Older records have two types:
  rows show the rubriek. `groepeerOp=soort` counts such a record under its old label and under its rubriek, so the
  groups can add up to more than `totaal`.
- `groepeerOp` returns at most `top` groups (default 20, max 100). A note says when there may be more: raise `top`
  before you call a list complete or add up its counts.
- `groepeerOp` ignores `limit`, `start` and `relevantie`; `alleenTitel` needs `zoek`; `straalM` only works with `bij`.
  `bij` can also be a coordinate ("52.09,5.12"), which is matched by point only.
- With `bij` the answer names the place used (`bij`); `benadering: true` means its name differs from the question (an
  unknown or misspelled street): check it before you answer.
- `bron` and the licence are in the result; keep the `url` in the answer.

## Gotchas

- **Exact organisation names:** the tool resolves `organisatie` ("Den Haag" → 's-Gravenhage, case-insensitive). An
  ambiguous or unknown name is an error that lists the candidates ("Bergen (NH)", "Bergen (L)"): pick one.
- **Gemeente and provincie Utrecht (and similar pairs) share a name:** add `blad` gemeenteblad or provinciaalblad, or
  `organisatietype`, or write "gemeente Utrecht" / "provincie Utrecht"; otherwise both are counted (a note says so). `organisatie` in the result is the published name
  when it differs from what you gave.
- **A prefix is a type:** "gemeente …" or "provincie …" in `organisatie` also sets `organisatietype`. With 0 hits a note
  says so: retry without the prefix if that body may not be meant ("gemeente Limburg" is a provincie).
- **Geo coverage is partial:** `bij` finds publications that have a point location within `straalM` plus those whose
  location text names the street and place. Publications that only mark an area (polygon) elsewhere on the street, or
  have no location, are missed. For complete coverage of a gemeente use `organisatie` + `soort` without `bij`.
  `bij` must be an address, street, postcode or coordinate, not a gemeente, place, wijk or buurt (use `organisatie` for a whole gemeente).
- **Only the first 10 000 hits can be paged** (`start` at most 9 999): narrow with `van` and `tot`.
- **Private persons:** notices about individuals (BRP uitschrijving, curatele, faillissement, schuldsanering,
  echtscheiding, nalatenschappen, ongewenstverklaring, tuchtrecht, …) are excluded from search, grouped counts and
  text, also under their old Staatscourant labels ("Gerechtelijke aankondigingen | …", "Oproepingen | …"). Do not compile profiles of persons from the publications that remain (names of
  applicants in permits included): answer about the permit, the address and the decision.
- `soort` and `activiteit` are exact values (current rubrieken are lowercase; Staatsblad, Tractatenblad and
  older Staatscourant records use capitalised labels such as "Wet", "Verdrag" or "Verkeersbesluiten"); an unknown value is an
  error with the closest ones, and a value that differs only in case or punctuation is retried in the published spelling.
- `zoek` matches title and text and needs all words; `alleenTitel` restricts it to the title, which is the right
  choice for a known title.
- Kamerstukken and the other parliamentary types are not here (`tweede-kamer`); `tk_fulltext_search` also reaches the
  Staatsblad.
- The service is occasionally down for minutes: retry later or say so. Recent results can be a few days late.
- Titles containing "gerechtelijke aankondiging(en)" are always left out, also regelingen about that system: an
  empty result for such a title search is the privacy filter, not missing data.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://repository.overheid.nl/sru` (SRU 2.0,
CQL), XML, no key, no published rate limit: keep to a few requests per second, `maximumRecords` at most 1000 (about
5 MB), `startRecord` at most 9 999. Errors are HTTP 200 with a diagnostic element. Cite the request URL and
`gzd:preferredUrl` of a record (licence CC0 1.0, https://data.overheid.nl/dataset/officiele-bekendmakingen).
Always restrict to the bladen (`w.publicatienaam==Gemeenteblad`, …): the index also holds Kamerstukken.
`==` is exact and case-sensitive (`dt.creator=="Utrecht"`); `dt.type` is the rubriek, not the blad.

| Need | Request |
|---|---|
| Omgevingsvergunningen of gemeente Utrecht since 1 December (newest first: add ` sortBy dt.date/sort.descending` at the very end) | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&maximumRecords=20&query=dt.type=="omgevingsvergunning" AND w.publicatienaam==Gemeenteblad AND dt.creator=="Utrecht" AND dt.date>=2026-12-01 NOT dt.type=="uitschrijving basisregistratie personen" NOT dt.type=="ondercuratelestelling of handlichting" NOT dt.type=="faillissement, surseance van betaling of schuldsanering" NOT dt.type=="deurwaardersexploot of betekening Belastingdienst" NOT dt.type=="echtscheiding of ontbinding" NOT dt.type=="schuldeisers of vereffening nalatenschap" NOT dt.type=="ongewenstverklaring vreemdeling" NOT dt.type=="gerechtelijke oproeping belanghebbenden" NOT dt.type=="tuchtrechtelijke uitspraak" NOT dt.type=="oproeping onbetaalde boetes" NOT dt.type=="register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.type adj "Gerechtelijke aankondigingen" NOT dt.type adj "Oproepingen" NOT dt.type adj "Tuchtrecht" NOT dt.type adj "Ongewenstverklaring vreemdelingen" NOT dt.type adj "Registermutaties | Register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.title adj "gerechtelijke aankondiging"` |
| Counts per rubriek (no records, facets) | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&maximumRecords=0&facetLimit=10:dt.type&query=w.publicatienaam==Gemeenteblad AND dt.date>=2026-12-01 NOT dt.type=="uitschrijving basisregistratie personen" NOT dt.type=="ondercuratelestelling of handlichting" NOT dt.type=="faillissement, surseance van betaling of schuldsanering" NOT dt.type=="deurwaardersexploot of betekening Belastingdienst" NOT dt.type=="echtscheiding of ontbinding" NOT dt.type=="schuldeisers of vereffening nalatenschap" NOT dt.type=="ongewenstverklaring vreemdeling" NOT dt.type=="gerechtelijke oproeping belanghebbenden" NOT dt.type=="tuchtrechtelijke uitspraak" NOT dt.type=="oproeping onbetaalde boetes" NOT dt.type=="register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.type adj "Gerechtelijke aankondigingen" NOT dt.type adj "Oproepingen" NOT dt.type adj "Tuchtrecht" NOT dt.type adj "Ongewenstverklaring vreemdelingen" NOT dt.type adj "Registermutaties | Register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.title adj "gerechtelijke aankondiging"` |
| Near a point (lat lon km) or on a street | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&maximumRecords=20&query=w.publicatienaam==Gemeenteblad AND dt.date>=2026-12-01 AND (w.locatiepunt within/etrs89 "52.0905 5.1205 0.250" OR (w.geometrielabel="Oudegracht" AND w.geometrielabel="Utrecht")) NOT dt.type=="uitschrijving basisregistratie personen" NOT dt.type=="ondercuratelestelling of handlichting" NOT dt.type=="faillissement, surseance van betaling of schuldsanering" NOT dt.type=="deurwaardersexploot of betekening Belastingdienst" NOT dt.type=="echtscheiding of ontbinding" NOT dt.type=="schuldeisers of vereffening nalatenschap" NOT dt.type=="ongewenstverklaring vreemdeling" NOT dt.type=="gerechtelijke oproeping belanghebbenden" NOT dt.type=="tuchtrechtelijke uitspraak" NOT dt.type=="oproeping onbetaalde boetes" NOT dt.type=="register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.type adj "Gerechtelijke aankondigingen" NOT dt.type adj "Oproepingen" NOT dt.type adj "Tuchtrecht" NOT dt.type adj "Ongewenstverklaring vreemdelingen" NOT dt.type adj "Registermutaties | Register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.title adj "gerechtelijke aankondiging"` |
| Topic in text, one gemeente | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&maximumRecords=20&query=cql.textAndIndexes="parkeren" AND w.publicatienaam==Gemeenteblad AND dt.creator=="Amsterdam" NOT dt.type=="uitschrijving basisregistratie personen" NOT dt.type=="ondercuratelestelling of handlichting" NOT dt.type=="faillissement, surseance van betaling of schuldsanering" NOT dt.type=="deurwaardersexploot of betekening Belastingdienst" NOT dt.type=="echtscheiding of ontbinding" NOT dt.type=="schuldeisers of vereffening nalatenschap" NOT dt.type=="ongewenstverklaring vreemdeling" NOT dt.type=="gerechtelijke oproeping belanghebbenden" NOT dt.type=="tuchtrechtelijke uitspraak" NOT dt.type=="oproeping onbetaalde boetes" NOT dt.type=="register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.type adj "Gerechtelijke aankondigingen" NOT dt.type adj "Oproepingen" NOT dt.type adj "Tuchtrecht" NOT dt.type adj "Ongewenstverklaring vreemdelingen" NOT dt.type adj "Registermutaties | Register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.title adj "gerechtelijke aankondiging"` |
| Regeling by title in the Staatscourant | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&maximumRecords=20&query=dt.title all "Wet langdurige zorg" AND w.publicatienaam==Staatscourant NOT dt.type=="uitschrijving basisregistratie personen" NOT dt.type=="ondercuratelestelling of handlichting" NOT dt.type=="faillissement, surseance van betaling of schuldsanering" NOT dt.type=="deurwaardersexploot of betekening Belastingdienst" NOT dt.type=="echtscheiding of ontbinding" NOT dt.type=="schuldeisers of vereffening nalatenschap" NOT dt.type=="ongewenstverklaring vreemdeling" NOT dt.type=="gerechtelijke oproeping belanghebbenden" NOT dt.type=="tuchtrechtelijke uitspraak" NOT dt.type=="oproeping onbetaalde boetes" NOT dt.type=="register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.type adj "Gerechtelijke aankondigingen" NOT dt.type adj "Oproepingen" NOT dt.type adj "Tuchtrecht" NOT dt.type adj "Ongewenstverklaring vreemdelingen" NOT dt.type adj "Registermutaties | Register beroepsbeoefenaren individuele gezondheidszorg" NOT dt.title adj "gerechtelijke aankondiging"` |
| One publication's metadata (refuse it when a `dcterms:type` starts with an `adj` label below or the title has "gerechtelijke aankondiging": see "Keep the NOT clauses") | `https://repository.overheid.nl/sru?version=2.0&operation=searchRetrieve&query=dt.identifier=="gmb-2026-594713"` |
| Its text (XML: the `gzd:itemUrl manifestation="xml"` URL; `gzd:url` of older records is the PDF) | `https://repository.overheid.nl/frbr/officielepublicaties/gmb/2026/gmb-2026-594713/1/xml/gmb-2026-594713.xml` |

- **Keep the NOT clauses** in every request that returns records or counts: they leave out notices about private
  persons (the tools add the same ones). Older Staatscourant records carry two `dcterms:type` values (an old label
  such as "Gerechtelijke aankondigingen | …" and the rubriek, sometimes only "overige overheidsinformatie"), hence the
  `adj` clauses. Do not open or quote a record that has one of these types or a title "gerechtelijke aankondiging | …".
- URL-encode the query when your client does not. Other indexes: `w.activiteit=="bouwen"`, `w.organisatietype=="provincie"`,
  `dt.date<=`, `w.ligtInGemeente=="Utrecht"`. Unsupported: `dt.publisher`, `w.locatiegebied`.
- A record's `gzd:preferredUrl` is the public page `https://zoek.officielebekendmakingen.nl/<id>.html`.
- Point search only finds publications with a point (`Punt`); polygons are missed, so combine it with the street clause.
- Do not compile profiles of private persons from notices (see Gotchas).
