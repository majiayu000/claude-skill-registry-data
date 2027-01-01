---
name: raadsinformatie
description: "Council documents of gemeenteraden, Provinciale Staten and waterschappen (OpenBesluitvorming, successor of Open Raadsinformatie; raad_* tools): raadsvoorstellen, agendas, moties, amendementen, minutes, raadsvragen, commissievergaderingen, votes per fractie and what was said in recorded meetings. Use whenever the user asks what a council discussed, proposed or voted, even when raadsinformatie isn't named (\"wat besloot de gemeenteraad van Utrecht over warmtenet\", \"motie over stikstof in Houten\", \"hoe stemde de fractie in de raad\", \"agenda raadsvergadering\", \"welke raden spraken over …\", \"Provinciale Staten\", \"waterschap\", \"gemeenteraad meeting minutes\"). Also: which councils take part and how current they are. Not for published besluiten, verordeningen and permits (bekendmakingen), national parliament (tweede-kamer), laws in force (wetten) or other datasets (overheid-data)."
---

# Raadsinformatie (OpenBesluitvorming)

Source: openbesluitvorming.nl, run by Ontola; successor of Open Raadsinformatie (Open State Foundation / VNG). It
collects the council records that gemeenten, provincies and waterschappen publish in their own council information
systems (iBabs, Notubiz, GemeenteOplossingen, …): meetings, agendas, documents with extracted text, moties with
votes, and speech-recognition transcripts of recordings. No key. Licence CC0 1.0 covers the metadata and the extracted
text; the documents remain the public body's, and the official version is at the source (`bronUrl`).

Never quote council decisions or votes from memory — query them.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** `overheid_get` on `openbesluitvorming.nl` (skill `overheid-data`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/raad.md

## When to use

- What a council discussed, proposed or decided on a topic → `raad_search` with `organisatie` and `zoek`
- A motie or amendement, its outcome and votes per fractie → `raad_search` with `soort` motie (or "motie" in `zoek`), then `raad_document`
- The agenda of a meeting, its documents and moties → `raad_document` with the meeting id
- When a word was said in a recorded meeting → `raad_search` with `soort` opname, then `raad_document` with `zoek`
- Read a raadsvoorstel, raadsbrief or minutes → `raad_document` with the document id
- Is a council covered, since when, how current → `raad_sources`
- Not this source: what was officially published with legal force (verordeningen, besluiten, permits in the Gemeenteblad) → `bekendmakingen`; the national parliament (Tweede Kamer, Kamerstukken, Handelingen) → `tweede-kamer`; other datasets → `overheid-data`

Boundary with bekendmakingen: this source is the council process (voorstellen, agendas, moties, minutes, debates);
bekendmakingen is the published result. "What did the raad decide about X" starts here; "which verordening applies" or
"which permits were granted" starts in bekendmakingen.

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Find documents, meetings, moties, recordings | `raad_search` | `zoek`, `organisatie`, `soort`, `van`, `tot`, `sorteer`, `limit`, `offset` |
| Read one hit | `raad_document` | `id`, `max`, `offset`, `zoek`, `perLid` |
| Which councils, since when, how current | `raad_sources` | `organisatie`, `type`, `status`, `limit` |

There is no raw tool: for other requests use `overheid_get` on `openbesluitvorming.nl` (skill `overheid-data`; it
shares the rate limit of these tools).

## Workflow

1. Name the council in `organisatie` ("Utrecht", "provincie Utrecht", "waterschap Limburg", "GM0344"). The answer's
   `organisatie` object shows what it resolved to and the import status. Gemeente beats provincie when a name is shared; say
   `provincie …` for the Staten. There is no need to call `raad_sources` first.
2. `raad_search` with `zoek` (plain words, all must occur) and, for a period, `van`/`tot`. Newest first.
3. Read the best hits with `raad_document`: a document gives text in windows (`volgende` is the next `offset`;
   `zoek` lists the passages); a motion gives outcome, `voor`/`tegen` and a count per fractie; a meeting gives its
   agenda, moties and recordings.
4. For an empty result, check coverage before concluding anything: `organisatie.status` in the search answer, or
   `raad_sources`.
5. Answer with the id, the date, the council and the `bronUrl` or `pdf` link; say what the data cannot show.

## Interpreting results

- `datum` is the date of the meeting where the item was (last) discussed, not the date it was written.
- `totaal` is an estimate when `totaalIsSchatting` is true. `meer` true: page on with `offset` = `volgende`.
- `soort` is vergadering, document or motie. A recording hit comes back as its meeting; the spoken text is in `fragment`.
- A motion has `voor` and `tegen` only: abstention and absence are not distinguished. Votes per member (`perLid`)
  exist only for some councils, and not for every motion there; without them the answer says so and gives the outcome.
- Transcripts are speech recognition without speaker names: not a quote of a named member.
- `zoek` on a meeting finds all words close together (neighbouring segments). Without such a moment it lists moments
  with any of the words, the most telling (rare, several) first, leaving out words said in most segments ("de") when a rarer one occurs,
  and says so: do not read those as the words being said together.
- Only about the first 40 pages of a long document are indexed and returned as text; the `pdf` link has all pages. A
  `zoek` without a hit says nothing about the rest.
- `bron` names the operator and the licence; keep `bronUrl` in the answer.

## Gotchas

- **Not every council takes part, and freshness differs.** `status` failing means imports fail now: newer documents may
  be missing (check `laatsteImport` and `nieuwsteVergadering`). A discontinued council names its successor. An empty
  result is not "nothing happened".
- **Long result lists.** Page on while `meer` is true; for a broad query paging ends somewhere past 1 000 hits, before
  `totaal` (a note says so). Slice by month with `van`/`tot`, or use rarer words. Pages can overlap: count by unique `id`.
- **`soort` opname needs `organisatie`** or a period of a few weeks: over every council a transcript search times out.
- **"Which councils discussed X"** gives a sample of the newest hits across councils, not a complete list. Say so, or
  slice by month and by council.
- **`soort` motie only for councils that register moties** as entities (mostly iBabs). Elsewhere search documents with
  "motie" in `zoek` (the zero-hit note says so).
- **Quotes** (`"a phrase"`, at most 5 words) are slower and cost more of the rate limit; prefer plain words. `~N` proximity is refused.
- **Names:** `organisatie` accepts labels, official names ("'s-Gravenhage"), keys and GM codes. Amsterdam's stadsdelen
  are separate councils. The same name can exist as gemeente and provincie (Groningen, Utrecht): add the prefix.
- **Privacy.** These are public records, used as the body published them. Answer about decisions, moties and
  fracties; do not extract or compile information about private persons (speakers in inspraak, people named in
  documents). An item the source removed answers with an error: honour it, do not look for another copy.
- The rate limit is 60 units a minute; wait on a rate-limit error.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Base `https://openbesluitvorming.nl/api`, JSON, no
key, CC0 1.0 for metadata and extracted text. Rate limit: 60 units a minute (a search of at most 24 rows is 1 unit;
each quoted word costs 1 more). Cite the entity id and the `sourceUrl`. Full API: https://openbesluitvorming.nl/docs/api.

| Need | Request |
|---|---|
| Search documents of one council since a date | `https://openbesluitvorming.nl/api/search?query=warmtenet&organization=utrecht&sort=date_desc&dateFrom=2026-01-01&limit=10` |
| Moties of one council | `https://openbesluitvorming.nl/api/search?query=motie&organization=houten&entityType=Motion&limit=10` |
| One item (colons as `%3A`): text, motion result and votes, meeting agenda | `https://openbesluitvorming.nl/api/entities/motion%3Aibabs%3Agemeente%3Ahouten%3Aa80c794b-0607-4daa-9c85-04261a4706f4` |
| Council keys (use as `organization`) | `https://openbesluitvorming.nl/api/sources?implemented=true` |
| Freshness per council (state ok/stale/failing, `lastSuccessAt`; large) | `https://openbesluitvorming.nl/api/status` |

- `organization` is a case-sensitive key (`utrecht`, `provincie-utrecht`, `den_haag`), not a name: take it from `/api/sources`.
- `entityType` is Meeting, Document, Motion or Recording; `sort` is date_desc, date_asc, title_asc or relevance; dates are
  YYYY-MM-DD and inclusive. Page with `offset` while `hasMore` is true; a broad query ends somewhere past 1 000 hits: slice by date. A
  Recording search without `organization` often answers 502.
- Errors are JSON `{code, error, hint}`: branch on `code`; 410 `entity_removed` means taken down, do not look for a copy.
- Do not extract or compile information about private persons from the documents.
