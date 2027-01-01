---
name: kiesraad
description: "Official Dutch election and referendum results from the Kiesraad (kiesraad_* tools): Tweede Kamer, Eerste Kamer, Provinciale Staten, gemeenteraad, waterschap and European elections since 1918, per gemeente, provincie or waterschap, with turnout, votes, seats and candidate votes, a party over the years or compared across gemeenten, and votes per polling station (stembureau). Use whenever the user asks how people voted at an election, even when the Kiesraad isn't named (\"wat stemde Enschede in 2025\", \"hoeveel procent haalde de VVD\", \"opkomst gemeenteraadsverkiezingen\", \"in welke gemeente was de PVV het grootst\", \"voorkeurstemmen\", \"uitslag per stembureau\", \"referendum uitslag\"). Not for seats or members in the Tweede Kamer today and votes in parliament (tweede-kamer), votes in a gemeenteraad or Provinciale Staten (raadsinformatie), opinion polls (no source) or population figures (cbs-data)."
---

# Election results (Kiesraad)

Sources: the Databank Verkiezingsuitslagen (`verkiezingsuitslagen.nl`, run by the Kiesraad) and, per polling station,
the Kiesraad's files on data.overheid.nl. CC0, no key. The result routes of the databank are undocumented
(experimental): they can change.

Never quote election figures from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** the Kiesraad's datasets on data.overheid.nl (EML files per election) via
   `overheid_search_datasets` and `overheid_dataset` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/kiesraad.md

## When to use

- What an election gave, nationally or in a gemeente, provincie, waterschap or openbaar lichaam → `kiesraad_results`
- A party or all big lists over the years → `kiesraad_trend`
- Which gemeenten voted most or least for a party, turnout per gemeente → `kiesraad_municipalities`
- Where a party was the biggest, and in how many gemeenten → `kiesraad_municipalities` with `grootste`; without
  `partij` the answer counts gemeenten per biggest list (`grootsteLijsten`)
- Where in a gemeente people voted what → `kiesraad_polling_stations`
- Which elections there were (dates, turnout history, herindeling, station files) → `kiesraad_elections`. Not needed
  before the other tools: they take `"TK2025"` or `"waterschap 2023"`.
- Not this source: seats and members of the Tweede Kamer today (`tk_parties`), votes on motions and bills →
  `tweede-kamer`; votes in a council → `raadsinformatie`; opinion polls (no source here); forming a coalition.

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Which elections | `kiesraad_elections` | `soort`, `van`, `tot`, `herindeling`, `max` |
| One result, candidates | `kiesraad_results` | `verkiezing`, `gemeente`, `provincie`, `waterschap`, `openbaarLichaam`, `kandidaten`, `max` |
| Over the years | `kiesraad_trend` | `soort`, `gemeente`, `provincie`, `openbaarLichaam`, `partijen`, `van`, `tot` |
| All gemeenten | `kiesraad_municipalities` | `verkiezing`, `partij`, `grootste`, `provincie`, `volgorde`, `top` |
| Polling stations | `kiesraad_polling_stations` | `gemeente`, `verkiezing`, `partij`, `zoek`, `minStemmen`, `volgorde`, `top` |

## Workflow

1. Name the election as the user does: `"TK2025"`, `"gemeenteraad 2026"`, `"PS"` (the newest), `"Tweede Kamer 29 oktober 2025"`.
   A year alone is the Tweede Kamer, else what was held that year. A code is the kind
   plus the date (`TK20251029`). Kinds: TK, PS, GR, EP, EK, WS (waterschap), NR (referendum), ER (eilandsraad), KC
   (kiescollege).
2. Areas go by name or CBS code (`"Den Haag"`, `GM0153`). Where two gemeenten share a name (Bergen, Hengelo until
   2004), add the provincie (`"Bergen (L)"`) or use the code; the error lists both.
3. A vague question ("how did Enschede vote") means the newest Tweede Kamer election; say which one you used.

## Interpreting results

- Cite the election code and date, the `url` and "Kiesraad, CC0".
- **A joint list (GROENLINKS / Partij van de Arbeid) is one list.** Its votes cannot be split between the parties.
  `GroenLinks-PvdA` finds the lists that hold both, in any spelling. A list of one party with or under a local name
  ("Gemeentebelangen-VVD", "PGA/PvdA") counts for that party, the whole of it: say so. Short names that can be
  words or other initials (SP, LP, DENK, Volt) count only as a part of their own. In a trend, say when a party stood alone and when it shared a list: the change is not the party's own gain or loss.
- Old elections have numbered lists of one party ("CHU 1", "CHU 2"): a trend, a ranking and the biggest list add them
  and say so. In the biggest list a name loses its number only when two or more numbers of it ran in the election, so a
  local "Samen 1" keeps its name.
- `grootsteLijsten` counts per list name as on the ballot, so one party can appear under several names; under
  `provincie` it counts that provincie's gemeenten only. A tie counts for each list, is named in a note, and `grootste`
  finds it by either.
- Gemeenteraad elections are dominated by local parties; the national total groups them as "Lokale partijen".
- **Gemeenten merge.** A former gemeente has its own name and code; a merged one has no results before the merger.
  `ontbreekt` in a trend lists the elections without that gemeente.
- A year can have several GR elections: the general one (March) and herindeling elections for merged gemeenten
  only (`andere`, or `kiesraad_elections` with `herindeling`).
- `procent` is the share of the votes of all lists. In some old elections the site's valid-vote figure differs; the
  result then says so.
- **Eilandsraad and Kiescollege have no national result**: each openbaar lichaam is its own election. Without a body
  `kiesraad_results` shows the one the databank puts first, by name; `kiesraad_trend` needs `openbaarLichaam`.
- Postal votes (Briefstemmen, NBSB) are no gemeente: left out of rankings and named in a note.
- **Seats belong to the body elected**: the country (Tweede Kamer, Eerste Kamer, European Parliament), a provincie
  (PS), waterschap (WS), gemeente (GR) or openbaar lichaam (eilandsraad, kiescollege). `zetels` is null for any other
  area. National `zetels` of GR, PS and WS add all councils up.
- Per gemeente the export has no turnout, blank or invalid counts.
- **Polling-station figures are research data, not the official result.** A station code is not unique: cite it with
  the name. Some files leave gemeenten out (TK2017 lacks 109, among them Amsterdam, Rotterdam and Den Haag); the
  error says so, and `kiesraad_results` has the total.
- Candidate results give name, votes and whether elected. Do not look further into a person.

## Gotchas

- Eerste Kamer: the members of Provinciale Staten vote. `stemmen` are votes cast, `gewogen` the weighted votes that
  decide the seats. 2003 and 2007 publish only weighted votes, 2011 and 2015 only votes cast: never compare the two
  columns with each other.
- The voters of a gemeente can be split over two waterschappen: without `waterschap` its votes are added up, with it
  you get that part and its turnout.
- Referendum answers are lists ("Voor", "Tegen", "Blanco").
- Before 1918 there are no party results here.
- Results are cached for an hour in the first two months after an election, then a day, after a year 30 days:
  preliminary figures can still change.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://www.verkiezingsuitslagen.nl`, no key, no
published rate limit: keep to 4 requests per second. The site omits an intermediate certificate: a client that reports
"unable to verify the first certificate" needs that intermediate (the certificate's AIA URL). Never switch
verification off.

| Need | Request |
|---|---|
| National result, region ids | `https://www.verkiezingsuitslagen.nl/verkiezingen/detailJson/TK20251029` (numbers are Dutch strings) |
| One region | `https://www.verkiezingsuitslagen.nl/verkiezingen/detailJson/TK20251029/<StemregioId>` |
| Votes per gemeente (CSV, `;`) | `https://www.verkiezingsuitslagen.nl/uitslag/verkiezing/TK20251029/gemeenten` |
| Candidates of one list | `https://www.verkiezingsuitslagen.nl/verkiezingen/KandidaatJson/TK20251029?stemregioId=<id>&kandidatenLijst=<KandidatenlijstId>` |
| Station files (ZIP per election) | `https://data.overheid.nl/data/api/3/action/package_search?fq=authority:*Kiesraad&rows=200` |

- An unknown election or region answers HTTP 500 with an empty body.
- A region page repeats the seats of the whole body: `AantalZetels` of a gemeente in a Tweede Kamer election is the
  national figure, not the gemeente's.
- The routes `detailJson` and `KandidaatJson` are what the site's own page calls: undocumented.
