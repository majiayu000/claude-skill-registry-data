---
name: tweede-kamer
description: Dutch House of Representatives (Tweede Kamer) open data — Kamerleden/MPs, fracties/parties and seats, commissies, composition on a past date, stemmingen/votes and voting behaviour (per fractie, agreement between parties, members voting against their party), moties, amendementen, wetsvoorstellen and Kamerstukdossiers, documents and their full text, schriftelijke vragen and answers, the Kamer agenda, debates and stenograms (who said what), toezeggingen of ministers, nevenfuncties, reizen and geschenken, and full-text search in Tweede and Eerste Kamer publications since 1995. Use whenever the user asks about Dutch parliament even when the Tweede Kamer isn't named ("how did PVV vote on…", "wie zit er in de commissie Digitale Zaken", "welke moties over stikstof zijn aangenomen", "agenda Tweede Kamer morgen", "wat zei de SGP over mantelzorg in het debat", "hoeveel zetels had de VVD in 2024", "is de wet betaalbare huur aangenomen", "welke Kamerleden stelden de meeste vragen").
---

# Tweede Kamer open data

Source: the Tweede Kamer gegevensmagazijn, `https://gegevensmagazijn.tweedekamer.nl/OData/v5` (public OData v5,
no key), plus full-text search in officiële publicaties (KOOP SRU, `repository.overheid.nl/sru`). Data is live and
reflects the current Kamer (post-2025-election fracties such as PRO, Groep Markuszower, Lid Keijzer): **never assume
members, fracties, seat counts or votes from memory — query them.**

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/tk.md

## Tools

| Question | Tool call (requests) |
|---|---|
| Who sits in the Kamer / fractie X | `tk_members` party `"SGP"` (1) |
| Composition on a past date (seats, fractievoorzitters; one fractie's or commissie's members) | `tk_composition` date `"2024-03-01"` [party `"PVV"` \| committee `"DiZa"` \| includeMembers; party with committee: that fractie's members of it] (1–2; seats should sum to 150) |
| Person profile (fracties, commissies, contact, loopbaan, nevenfuncties, reizen, geschenken) | `tk_person` name `"van der plas"`, details true (1) |
| Fracties, seats, chair, members | `tk_parties` [includeMembers] [includeInactive] (1) |
| Commissies and members | `tk_committees` committee `"DiZa"` or `"digitale zaken"` (2 parallel) |
| Moties/amendementen with outcome (period, fractie, lid, onderwerp, uitslag) | `tk_motions` since `"2026-11-01"`, party `"SGP"`, query `"stikstof"`, outcome `"aangenomen"` [kind `"Amendement"`] (1; outcome = the deciding vote, `totaal` counts "ever voted so", reads up to 3 pages to fill `top`, `let_op` says what was dropped or not looked at; one row per motie: `uitslag`, `voor`, `tegen`, `voorFracties`/`tegenFracties` of the last vote, earlier votes under `eerder`) |
| Exact vote on one item (hoofdelijk: per member, split fracties under `verdeeld`, absent members under `afwezigeLeden`) | `tk_vote` reference `"2026Z26558"` / `"2026D61434"` / `"37020-XIV nr 87"` (1) |
| Everything voted on a day, narrowed server-side (e.g. adopted moties SGP opposed) | `tk_votes` [date `"2026-12-10"`] party `"SGP"`, vote `"Tegen"`, kind `"Motie"`, outcome `"aangenomen"` (default: last vote day; only until: the last vote day on or before it) (1 count + 1–4) |
| A fractie's vote counts / agreement of two fracties | `tk_voting_behaviour` party `"PVV"`, since `"2026-09-01"`, compareWith `"VVD"` (3 counts + 1 hoofdelijk) |
| Agreement matrix of all fracties + "voted with the result" % + participation (% niet deelgenomen) per fractie | `tk_agreement_matrix` since `"2026-09-01"` [table true] [parties `["PVV","VVD"]`] (1 count + ~12 parallel, 5–20 s) |
| Members voting against their fractie (hoofdelijk only) | `tk_dissenters` since `"2026-01-01"` (1) |
| Adoption rate of moties/amendementen per fractie or lid | `tk_success_rate` [kind `"Amendement"`] [per `"lid"`] (3 aggregates; an outcome is "ever voted so") |
| Most active members (moties, schriftelijke vragen, …) | `tk_ranking` kind `"Schriftelijke vragen"` [per `"fractie"`] (1 aggregate), then e.g. `tk_questions` member for that person's open ones |
| Zaak with documents, besluiten, activiteiten | `tk_case` zaak `"2026Z26558"` (1; besluiten dated, oldest first) |
| Bill / dossier history and outcomes | `tk_dossier` dossier `"37097"` / `"36600-VII"` (4 parallel; documents newest volgnummer first: 100, all: up to 2 000, older ones with offset, `documentenTotaal`/`documentenMeer` say how many; every wetsvoorstel, counts the newest 2 000 moties and amendementen, a bigger dossier gets an `opmerking` saying the counts are a lower bound: narrow with a toevoeging) |
| Written questions, answered or not | `tk_questions` [open true: unanswered and not withdrawn] [member] [party] [addressedTo `"financiën"`] (1) |
| Answer times of written questions per ministry, fractie or lid (which ministry answers slowest, share within 3 weeks) | `tk_questions` groupBy `"gerichtAan"`\|`"fractie"`\|`"lid"` [since] [until] (default: the last year) [party] [member] [addressedTo] → per group `n`, `beantwoord`, `open`, `mediaanDagen`, `gemDagen`, `pctBinnen21`, `pctMetUitstel`, `langstOpen` (1 count + ≤ 12 parallel; max 4 000 questions, a year has ~2 000–3 100) |
| Find zaken/documents by title | `tk_search` query `"woningbouw"` [target `"document"`] [kind `"Motie"`] (1) |
| **Full-text search** in kamerstukken, Handelingen, Kamervragen of Tweede and Eerste Kamer (body text, back to 1995) | `tk_fulltext_search` query `"\"vaste lasten\" mantelzorg"` [chamber `"TK"`\|`"EK"`] [kind `"kamerstuk"`\|`"handelingen"`\|`"antwoorden"`\|`"vragen"`\|`"staatsblad"`] [subrubriek `"Motie"`] [dossier `"37020-XIV"`] [since] [relevance] → read a hit with `tk_text` reference = its `lezen` (1) |
| Document metadata + download URL | `tk_document` document `"2026D61434"` (1) |
| **Read** a motie/amendement/brief/kamerstuk/rapport (motie clauses split out) | `tk_text` reference `"37020-XIV nr 87"` / `"2026D61434"` / `"2026Z26558"` / `"kst-37020-XIV-87"` [maxChars] [offset] (2) |
| Attachments (beslisnota's, rapporten), optionally with text | `tk_attachments` reference `"2026D00766"` [includeText: the first 10, the rest listed under `nietGelezen`] (1 + 1 per bijlage read) |
| What was said in a debate (stenogram), by speaker/fractie/term | find the 2026A… with `tk_debate`, then `tk_transcript` activity `"2026A05563"` (only that debate out of the day's verslag; a Vergadering GUID gives the whole meeting) [speaker `"SGP"`] [query `"mantelzorg"`] [video true: per speech `van`/`tot`, `pagina` (Debat Direct, seeks to the speech) and `hls` clip] (2–4, video +2) |
| **Who spoke most** on a subject: words per fractie or lid over the debates (plenair + commissie) in a period | `tk_speaking_stats` onderwerp `"stikstof"` since `"2025-01-01"` until `"2025-12-31"` [per `"lid"`] → rows `{debatten, woorden, aandeelPct}`, plus `gebruikt`, `zonderVerslag`, `voorlopig`, `fout` (1 + per debate day 1 Vergadering query + 1 stenogram per vergadering, both cached; max 60 debates, more is refused: narrow the period or onderwerp; since defaults to 90 days, 14 without onderwerp) |
| Which meetings have a verslag | `tk_transcript` since `"2026-12-08"` [query (title word)] (1) |
| **Watch or clip a debate** (Debat Direct video): page link and HLS URL per segment; who spoke when, also before the stenogram is out | `tk_video` activity `"2026A00692"` (or a Debat Direct id) [speaker `"keijzer"` \| `"SGP"`: clips of their turns] · a day's filmed debates: `tk_video` date `"2026-12-16"` [query `"stikstof"`] (activity 3–10, day listing 1) |
| Agenda | `tk_agenda` [since] [days 7] [committee `"DiZa"`] [kind `"stemming"`] [details] [all] (1) |
| One debate: participants, ministers, agenda, zaken | `tk_debate` query `"2026A00692"` or `"sociale media"` (1) |
| Toezeggingen (ministers' commitments), overdue, with the debate where made + fulfilling letter | `tk_commitments` status `"Openstaand"` [overdue] [ministry `"financi"`] [member] (1) |
| Integrity registers | `tk_register` register `"nevenfuncties"` \| `"reizen"` \| `"geschenken"` [member] (1) |
| What changed since (sync check) | `tk_changes` since `"2026-12-14"` (13 parallel counts) |
| Counts / distributions / exact Soort values | `tk_count` entitySet `"Zaak"`, filter `"…"` · `tk_group_by` entitySet `"Activiteit"`, properties `"Soort"`, filter `"…"` → `{groepen, afgekapt, rows}` |
| Anything else | `tk_raw` path `"Zaak"`, filter, select, expand, orderby, apply, count, top — read [references/api.md](references/api.md) and [references/recipes.md](references/recipes.md) first |

Lists default to top 25 (`tk_agenda` and `tk_votes`: 100) and report `totaal`/`getoond`: say "showing 25 of 1968".
Too many besluiten for `tk_votes` or `tk_agreement_matrix`: narrow the period, or use `tk_voting_behaviour` for one
fractie's totals.

`tk_questions` groupBy counts days from the start date (`Zaak.Datum`) to the first "Antwoord schriftelijke vragen" document. Open
questions are censored: they count in `open` and enter the median at their current age, so `mediaanDagen` is a lower
bound when `mediaanOndergrens` is true (say "at least"). `gemDagen` covers answered ones only. `pctBinnen21` and
`pctMetUitstel` (share with a "Mededeling (uitstel antwoord)") count answered questions plus open ones older than 21
days. `zonderDagen`: questions without a usable date (in `n`, not in the day figures). Withdrawn questions are left out
(`ingetrokken`); `open` true is refused with groupBy. `gerichtAan` groups by the portfolio in the bewindspersoon's
Functie (minister and staatssecretaris of one ministry together; a "minister voor …" keeps its own row; renamed
ministries, e.g. Economische Zaken en Klimaat vs Economische Zaken, are separate rows); a question to two ministries
counts in both, and with addressedTo only the matching ministries get a row. `fractie`/`lid` take the indiener (first
signer) only, not the medeindieners; `lid` is one row per person, listing both fracties after a switch.

Hoofdelijke stemmingen record one row per member, no fractie rows. Every vote tool derives a fractie's position from
the majority of its present members: `tk_vote`/`tk_motions` list a fractie on one side only, put split fracties under
`verdeeld` (with their voor/tegen counts), declared mistakes under `vergissing` (also a `tk_votes` column; `tk_voting_behaviour` and the matrix note how many) and absent members under `afwezigeLeden` (`nietDeelgenomen` holds only
fracties with nobody present); `tk_votes` with party shows that majority (`"verdeeld"` on a tie) and `vote` matches
it. `tk_voting_behaviour` and `tk_agreement_matrix` count those majorities (exact ties left out and reported);
handRaiseOnly restores fractie-level votes only. Agreement (`percentageGelijk`, the matrix) leaves out votes where either
fractie did not take part (Niet deelgenomen). Per-member dissent: `tk_dissenters`.

Participation: `tk_agreement_matrix` gives per fractie `deelname` {`mogelijk`, `nietDeelgenomen`,
`nietDeelgenomenPct`} (table: the same three columns). `mogelijk` counts only the stemmingen in which the fractie
had a row, so a fractie that split off, merged or entered mid-period is measured over its own lifetime; compare
fracties by the %, not the counts. The highest `mogelijk` can be below `stemmingen`: a few besluiten (e.g. aangehouden)
have no vote rows at all. It is fractie-level: hoofdelijk counts a fractie as taking part when one member
voted (a tie too), so individual absent members (`afwezigeLeden` in `tk_vote`) are not in it. Fracties are not ranked
by it; fracties with no counted votes are listed last.

Gemeenteblad, Provinciaal blad, Waterschapsblad, Staatscourant and permit announcements (omgevingsvergunningen, verkeersbesluiten) are not parliamentary: use the `bekendmakingen` skill (`bekendmakingen_search`), not `tk_fulltext_search` with allGovernments.

`tk_fulltext_search` uses the official-publications SRU index (see
[references/documents.md](references/documents.md#full-text-search-sru)). It is occasionally slow or down for minutes
(timeouts are retried; then try again later rather than
looping).

## Inputs

- `party`: the fractie afkorting exactly as `tk_parties` returns it, case-sensitive (`PVV`, `GroenLinks-PvdA` in 2024,
  `PRO` now, `Groep Markuszower`). In votes the column is the fractie *name used at the vote* (`Keijzer` for fractie
  `Lid Keijzer`).
- A fractie that started or ended inside the period (merger, rename, split) is not merged with any other: the result's
  `let_op` gives the dates and, when the seats show it, `voorganger`/`opvolger` (`GroenLinks-PvdA` → `PRO`, June 2026).
  Ask that name too and report both.
- `party` (also in `tk_composition`) and `compareWith` also take the full name or a common variant (`Partij voor de Dieren`, `GL-PvdA`, `cu`): it is
  resolved only when the exact name finds nothing, and an unknown name is an error with suggestions. A known fractie without seats on the date: `zetels` 0 and a `let_op` with when it existed.
- Ids: zaak `2026Z12345`, document `2026D12345`, activiteit `2026A01234`, toezegging `TZ202612-072`, kamerstuk
  `"37020-XIV nr 87"` or `"36600-VII-12"` (dossier[-toevoeging] nr volgnummer), dossier `"36600-VII"`, publication
  `kst-37020-XIV-87`, `h-tk-20262027-34-5`, `ah-tk-20262027-512`, `blg-1285356`. A zaak number where a document is
  expected (`tk_text`, `tk_attachments`) resolves to the zaak's main document.
- `member` filters (and `tk_person` name) are case-insensitive; every word must occur in the roepnaam, tussenvoegsel
  or achternaam (`"plas"`, `"van der plas"`, `"caroline van der plas"`), at most 5 words; initials don't match. No
  match, or more than 50 people matching (`"de"`), is an error asking for more of the name. `tk_person` details
  profiles the best match and says `let_op` when the name matched more than one person.

## Writing your own queries (`tk_raw`, `tk_count`, `tk_group_by`)

Read [references/api.md](references/api.md) first (limits + gotchas), then
[references/recipes.md](references/recipes.md) (verified query patterns per domain),
[references/model.md](references/model.md) (entities, fields, relations),
[references/vocab.md](references/vocab.md) (exact `Soort`/`Status` values) and
[references/documents.md](references/documents.md) (publication XML, PDF/DOCX, stenograms, SRU).

Hard rules (each one is an HTTP 400 or wrong data otherwise):

- `$top` ≤ 250 (also with `$apply`); pages are 250 — `tk_raw` follows `@odata.nextLink` up to its `top`. Nested
  `$expand` lists are cut at 250 too, with a `<Nav>@odata.nextLink` that is not followed: `tk_raw` and `tk_case` then
  say `afgekapt` / `let_op`.
- `$expand` depth ≤ 5. Deeper → a second call, join yourself.
- `$filter` ≤ 100 nodes ("node count limit of '100'"): a few `contains(tolower(a/Persoon/…))` clauses inside a lambda
  already exceed it. Look ids up first, then `a/Persoon_Id in (<guid>,…)` (one node).
- `Verwijderd eq false` on the root **and** every expanded collection.
- `$search` is silently ignored → use `contains(tolower(Onderwerp),'…')`.
- Ask for the answer, not rows: `tk_count`, `tk_group_by` (`$apply=groupby` + `$orderby=n desc` + `$top`), `$it`
  lambdas for cross-row comparisons. Always `select`. No `$batch`, no gzip — parallel calls instead.
- Dates are local `DateTimeOffset`: `ge 2026-12-01T00:00:00+01:00`.
- OData v5 names: many properties were renamed (`Zaak.GestartOp` → `Datum`, `Document.DocumentNummer` → `Nummer`, `ZaakActor.Relatie` → `Rol`, `ActorFractie` → `FractieNaam`, …; full list in [references/model.md](references/model.md)). The raw tools reject a v4 name before any request, "<Entity>.<old> is now <new> (OData v5)". `Document.Kamer` is now text ("Tweede Kamer"), `Commissie.Soort` holds the old Inhoudsopgave ("Vaste commissies", …).
- A query that pages ends its `$orderby` with `Id` (v5 has no stable default row order).

## Domain cheatsheet

- **Current member**: `Persoon.Functie eq 'Tweede Kamerlid'`; fractie via `FractieZetelPersoon` with `TotEnMet eq null`.
- **Vote chain**: `Zaak` ⇄ `Besluit` (`Soort` `Stemmen - aangenomen|verworpen|aangehouden|uitstellen|…`; `Tekst` =
  Hoofdelijk / Met handopsteken) → `Stemming` rows. Handopsteken: one row per fractie, weight `FractieGrootte`. Hoofdelijk: one row per member, no
  fractie rows. Majority = 76 of 150. `Vergissing` = a fractie (hoofdelijk: a member) declared its vote a mistake; the
  official result does not change. A zaak can have several vote besluiten: `uitstellen` only postpones, the last
  real vote decides (`tk_vote` lists them oldest first with `datum`; `tk_dossier` reports the deciding one).
- **Motion filer**: `ZaakActor.Rol` `Indiener` / `Medeindiener`; `FractieNaam` holds the fractie name.
- **Kamerstuk citation**: `Kamerstukdossier.Nummer[-Toevoeging] nr. Document.Ondernummer` (e.g. 37020-XIV nr. 87).
- **Document text**: published kamerstukken have clean XML (`tk_text` uses it first, `bron` says so); fresh documents
  and bijlagen only have their PDF (~89%) or DOCX (~11%); `tk_text` reads both (PDF through `pdftotext` when the
  server has it, else a built-in reader). A scanned PDF has no text: then `tk_text` returns metadata, a `melding`
  and the file `url` — give the user the URL. Stenograms: VLOS XML per vergadering; `tk_transcript` cuts out one
  activiteit. `tk_speaking_stats` counts words (whitespace-separated, speaker header left out) per speaker in each
  debate's stenogram, over every part of a debate resumed later that day: the chair (voorzitter) and motion texts
  read out (plus "Zij krijgt nr. …") are not counted, ministers and staatssecretarissen form `kabinet`, other
  speakers without a fractie `overig`, an interruption counts for the interrupter; `aandeelPct` is over all counted
  words, kabinet included. Per lid a member is one row across a fractie switch (shown with the latest fractie).
  Debates are matched on the activiteit's onderwerp (title) only, accents included: "financiën", not "financien".
  A debate whose stenogram is not out yet is listed under `zonderVerslag`; one read from a Voor- or
  Tussenpublicatie (uncorrected, possibly incomplete) under `voorlopig`; one whose download failed under `fout`,
  and the shares then cover the debates that were read.
- **Vergaderjaar** runs September–September (`2026-2027`).
- **Video** (Debat Direct, experimental: an undocumented API of the Kamer's own apps, can change without notice): one
  HLS stream per room per day, back to at least 2012; an `hls` URL is that stream cut to a time range (plays in VLC or
  Safari; yt-dlp or ffmpeg download it, on the user's side). `tk_video` matches an activiteit by day, room, title and
  dossier (no shared id): check `zeker` and `reden`. Stemmingen, Regeling and other procedural items match on kind and
  time (`reden` `soort+tijd`). Cancelled, moved, undated and unmatched besloten activiteiten return an error, not a
  guess. A plenary debate can be several segments (split by the votes or a schorsing). Stenogram times match the video to the second, so `tk_transcript` video clips are exact.

## Answering

- Cite identifiers (zaaknummer, kamerstuk, document number, activiteit number, date) so the user can look them up on
  tweedekamer.nl or officielebekendmakingen.nl.
- When summarising a document, read it with `tk_text` first. Quote the dictum of a motie literally. Say when text was
  cut (`afgekapt`, continue with offset = `volgende`) or comes from an ongecorrigeerd verslag
  (`Tussenpublicatie/Ongecorrigeerd`).
- Say the period and filters you used, and the total vs shown count.
- Vote results: give uitslag, voor/tegen seats and which fracties voted each way; mention niet deelgenomen, and for a
  hoofdelijke stemming the split fracties (`verdeeld`) and absent members (`afwezigeLeden`).
- Data is live; the agenda can change (`Status` Verplaatst/Geannuleerd) — mention any status other than Gepland.
- Video: give the `pagina` link to watch. For a clip compilation collect the `hls` URLs per speech (`tk_transcript`
  speaker/query + video, or `tk_video` speaker before the stenogram exists). Mention the licence (`licentie`): use for
  journalism, freedom of expression, education or research only; show the Tweede Kamer as source, say the footage is
  edited, and delete raw downloads within a month.

## Beyond the Tweede Kamer

- **Eerste Kamer**: this API is the Tweede Kamer's. It knows senators only at the edges (checked 2026-12-15): 85
  `Persoon` rows with `Functie eq 'Eerste Kamerlid'`, without EK fractie seats, nevenfuncties or EK votes (their
  `Stemming` rows are from earlier Tweede Kamer membership), named "B.O. Dittrich (EK/D66)" as `ActiviteitActor` in
  joint activities (delegations); `Kamerstukdossier.Kamer` is `Eerste Kamer` (224) or `Eerste Kamer en Tweede Kamer`
  (498). EK votes, agenda and composition exist only as HTML on eerstekamer.nl (`/stemmingen_per_vergaderdag`,
  `/stemmingen_fractiegewijs` = votes per fractie, `/wetsvoorstel/<nr>_<titel>`). EK documents and Handelingen are in
  the SRU index: `tk_fulltext_search` chamber `"EK"`. Say that a bill's Eerste Kamer vote can't be queried here.
- **Enacted law** (after the Eerste Kamer): the Staatsblad publication — `tk_fulltext_search` kind `"staatsblad"`,
  query on the law's title (`"\"betaalbare huur\""`: 13 hits, newest first, incl. the act `stb-2024-197`; a dossier
  number also matches unrelated decrees), read it with `tk_text` reference `"stb-2024-197"` — then the current text
  with `wetten` (`wetten_text`).
- **Elections** (results per gemeente/stembureau): the `kiesraad` skill
  (`kiesraad_results`, `kiesraad_polling_stations`); seats now: `tk_parties`.
- **Gemeenteraad / Provinciale Staten / waterschap**: OpenBesluitvorming, via the `raadsinformatie`
  skill (`raad_search`, `raad_document`, `raad_sources`).
- **Woo documents** behind a debate: `woo` (`woo_search`).
- **Begroting amounts** behind a debate (per hoofdstuk and artikel, OWB vs JV, subsidy recipients): `rijksfinancien`
  (`rijksfin_budget`, `rijksfin_instruments`). The suppletoire begrotingen and the debates stay here: dossier
  `<nummer>-<hoofdstuk>`, e.g. `36600-X`.
- **Court rulings** on a law or a minister's policy: `rechtspraak`. Statistics for context: `cbs-data`. Crime figures
  behind a debate: `politie-data`.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). OData v5 at
`https://gegevensmagazijn.tweedekamer.nl/OData/v5` (`…` below): public, no key, JSON. Limits:
[references/api.md](references/api.md); entities and relations: [references/model.md](references/model.md).

| Need | Request |
|---|---|
| Seats per party | `…/Fractie?$filter=Verwijderd eq false and DatumInactief eq null&$select=Afkorting,NaamNL,AantalZetels&$orderby=AantalZetels desc,Id` |
| Find a person | `…/Persoon?$filter=contains(tolower(Achternaam),'omtzigt')&$select=Id,Roepnaam,Tussenvoegsel,Achternaam` |
| Latest motions | `…/Zaak?$filter=Soort eq 'Motie' and Verwijderd eq false&$orderby=Datum desc,Id&$top=10&$select=Nummer,Titel,Onderwerp,Datum` |
| How each party voted on a case | `…/Zaak?$filter=Nummer eq '2026Z28567'&$select=Nummer,Titel&$expand=Besluit($filter=Verwijderd eq false and Tekst ne null;$select=BesluitTekst;$expand=Stemming($select=FractieNaam,Soort,FractieGrootte;$filter=Verwijderd eq false))` |
| A document's file (PDF/DOCX) | `…/Document/<Id>/resource`; published kamerstukken as XML via `…/DocumentPublicatie/<Id>/resource` |
| Debate video (Debat Direct, experimental) | `https://cdn.debatdirect.tweedekamer.nl/api/agenda/2026-12-16` → `…/api/debates/<id>` → `video.catchup.vodUrl` plus `&start=<startedAt>&end=<endedAt>` (URL-encoded) |

- The hard rules under "Writing your own queries" apply (`Verwijderd eq false` everywhere, `$top` ≤ 250, `$expand` ≤ 5
  deep, no `$search`, no `$batch`); follow `@odata.nextLink`, also `<Nav>@odata.nextLink` inside expanded lists.
- Cite the Zaak/Kamerstuk number and the URL.
