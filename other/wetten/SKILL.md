---
name: wetten
description: "Find and read Dutch national legislation (Basiswettenbestand, wetten.overheid.nl): wetten, AMvB's, ministeriële regelingen, koninklijke besluiten and rijkswetten, as in force on a date. Look up a law by name, afkorting or subject, read one artikel (with lid and sub), list a law's inhoud, find the artikelen that contain a word, and read the version of a past date (peildatum). Use whenever the user asks what a Dutch law or artikel says or whether a rule exists, even when wetten.overheid.nl isn't named (\"wat zegt artikel 6:162 BW\", \"tekst van de Awb\", \"is artikel 3:4 Awb gewijzigd\", \"welke wet regelt kinderopvang\", \"wat gold op 1 januari 2020\", \"geef de link naar artikel 7 Grondwet\", \"BW boek 6\"). Concept questions (\"wat zegt de wet over zorgplicht\") also start in tweede-kamer and rechtspraak."
---

# Wetten (Basiswettenbestand)

Source: `https://wetten.overheid.nl` (KOOP), the Basiswettenbestand (BWB): ~22 000 regelingen in force, each in versions
per date. Public, no key. Search by the SRU at `zoekservice.overheid.nl`, text from the repository XML.

Never quote a law from memory: read it with `wetten_text` and cite the `bwb_id`, the artikel, its `url`, the `versie` and
`opgehaald_op`.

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/wetten.md

## When to use

- A law by name, afkorting or subject ("kinderopvang", "Awb", "Wet op de kansspelen") → `wetten_search`
- What an artikel says, one lid, or a whole law's inhoud → `wetten_text`
- What was in force on a past date (peildatum) → `wetten_text` with `peildatum`
- The text of a law that a ruling or Kamerstuk cites (a `jci1.31:c:BWBR…&artikel=…` id) → `wetten_text` with that id as `wet`
- Not this source: bills being debated and their votes → `tweede-kamer`; rulings → `rechtspraak`; the omgevingsplan or
  bestemmingsplan at an address → `omgevingswet`; local regulations
  (CVDR), treaties, other datasets → `overheid-data`

## Tools

| Need | Tool call |
|---|---|
| Find a law | `wetten_search` query `"kinderopvang"` · query `"Awb"` · type `"wet"`, rechtsgebied `"Bestuursrecht"`, max 10 |
| A law as it was on a date | `wetten_search` query `"Wet kinderopvang"`, peildatum `"2020-01-01"` |
| One artikel | `wetten_text` wet `"Awb"`, artikel `"3:4"` · wet `"BW boek 6"`, artikel `"162"` or wet `"BW"`, artikel `"6:162"` |
| One lid / sub | `wetten_text` wet `"BWBR0005289"`, artikel `"6:162 lid 2 sub b"` |
| Table of contents | `wetten_text` wet `"Sr"` (no artikel, no zoekterm): `inhoud` plus the start of the text |
| Artikelen with a word | `wetten_text` wet `"Awb"`, zoekterm `"zorgvuldigheid"` (every word must occur) |
| Paste a JCI id | `wetten_text` wet `"jci1.3:c:BWBR0005537&artikel=3:4&g=2024-01-01"` (`jci1.31` is accepted too; the `&g=` date in the id is the peildatum, its `&z=` keeps the version a link was made from, and another `peildatum` replaces both) |
| Past version | `wetten_text` … peildatum `"2019-07-01"` |
| More text per artikel | `chars` up to 20 000 (default 4 000; `ingekort` says the text was cut) · read on with `artikel` and `offset` = its `volgende` (a zoekterm row with `vanaf` starts near the word) |
| Own CQL on the SRU | `wetten_raw` query `overheidbwb.titel all "kinderopvang" and overheidbwb.geldigheidsdatum=2026-12-18` |

## Workflow

1. **Know the law?** `wetten_text` takes a name, afkorting, BWB id or JCI id directly. Otherwise `wetten_search` first,
   then `wetten_text` with the `bwb_id`.
2. **Ambiguous name** (`Ow`, a short word): pick one of the `kandidaten` and call again with its `bwb_id` as `wet`.
   Never guess.
3. **Artikel notation:** `3:4` (hoofdstuk:artikel, as in Awb and BW), `1a` (letter suffix), `6:162 lid 2 sub b`, `2.3.5`
   (three parts, as written) and Roman `II`. A `sub` of an artikel with leden needs its lid. The
   Burgerlijk Wetboek is split in boeken: `BW boek 6` + artikel `162`, or `BW` + `6:162`. A bijlage (the lists of the
   Opiumwet, tariffs, tables) is read by its label as artikel: `Lijst I`, `Bijlage 2`. An artikel of a bijlage is
   `Bijlage 2 artikel 5`; a bare number that only a bijlage has gets a note, so do not present it as the law's own.
   Unnumbered bijlagen are `Bijlage (1)`, `Bijlage (2)`.
   Pass `artikel` values back as `inhoud`, `zoekterm` and `in_tekst` give them (`Lijst I artikel 9`).
4. **Missing artikel:** the answer has `artikelen: []` and `suggesties`, or a note with the nearest artikelen. Report
   that it isn't in that version; check the `peildatum` (the artikel may be vervallen or not yet in force).
5. **Cite:** `bwb_id`, regeling title, artikel, `versie`, `versie_geldig_vanaf`, the artikel's `url` and `opgehaald_op`.

## Interpreting results

- `in_tekst` (`wetten_search`) are artikelen of laws that were read before; `versie` marks a hit whose stored version
  could not be confirmed as the one in force on the peildatum, so read the artikel with `wetten_text` before you cite
  it. Its link opens the version in `versie`; a link without `&z=` opens the newest correction of the version
  that started on its `&g=` date.
- `wetten_text`: `versie` is the version that was read (`2026-12-17_0`; `_1` and higher are later corrections of the same
  date) and `opgehaald_op` is the last moment that version was checked at the source (Europe/Amsterdam; from the cache it
  is the moment of that earlier answer, not of your call). `status` says whether the artikel is in force on the peildatum;
  `gewijzigd_bij` names the amending law (null if unchanged since the original).
  Without an artikel: `artikelen_totaal`, `inhoud [{artikel, titel, pad}]` (bijlagen have `pad: bijlage`), `begin`.
  `zoekterm` searches bijlagen too.
- `totaal` (or `meer: true` when it is not known) says `max` cut the `regelingen` list: raise `max` or narrow the query.
- A `peildatum` after today gets today's text, with a note: changes that take effect later are not visible here.
- `url` is a wetten.overheid.nl deep link (Juriconnect, `jci1.3:c:<BWBR>&artikel=<nr>&z=<date>&g=<date>`, `&bijlage=<nr>`
  for a bijlage). It is fixed to the version you read: `g` is the day that version took effect (not your peildatum) and
  `z` the day it is seen from, so a later amendment or correction does not change what the link shows.
- `let` = notes to pass on. The ones that matter:
  - "de lokale index wordt op de achtergrond opgebouwd": search runs live on title words only and isn't ranked. It
    improves by itself once the index is built (a full metadata listing, about 23 sequential SRU requests, once per
    30 days, in the background); ask the same question again later.
  - "lokale index uitgeschakeld (WETTEN_INDEX=off)" or "cache uitgeschakeld (CACHE_DISABLED)": always live, same caveat.
  - "in_tekst: alleen artikelen van eerder gelezen wetten": content search only covers laws already downloaded, see below.
  - "versie niet live te controleren": the SRU was down, the version comes from the index and may be outdated; the note
    and `opgehaald_op` give the age of the index.
  - "de versie zoals zichtbaar op <date> is niet gevonden": the version a pasted link names could not be read; the
    answer is the current reading of it, so say that it may differ from what the link shows.

## Topic questions: "wat zegt de wet over X"

The tools find laws by name and subject, not by words inside all law texts. For a concept that lives in article text
("zorgplicht", "redelijke termijn", "bestuurlijke boete"):

1. Find which law is meant: `tk_fulltext_search` (Kamerstukken and debates that discuss it) and `rechtspraak_search`
   with summaryRegex (rulings that apply it; their `verwijzingen` often name the wetsartikel), see `tweede-kamer`
   and `rechtspraak`.
2. Read the law with `wetten_text`: the named artikel, or zoekterm `"zorgplicht"` inside that one law.
3. `wetten_search` also reports `in_tekst` hits for laws read before, but that is not a search over all laws: say so
   when you rely on a "not found".

## Answering

- Only Staatsblad and Staatscourant publications are authentic. The tool returns KOOP's consolidated text
  (geconsolideerde tekst): fine for explaining, but name it as such when the exact wording matters legally. Not legal advice.
- Always give the `peildatum` and the version: "artikel 3:4 Awb, geldend op 2026-12-18, versie 2026-12-11_0, opgehaald op
  2026-12-18", with the `url`.
- A result with `status` other than in force (vervallen, nog niet in werking) is not the current rule: say so.
- Law text isn't policy or application: for how courts read an artikel, use `rechtspraak`; for the parliamentary
  history of a change, use `tweede-kamer`.

## Related skills

- **Parliamentary history** of a law (wetsvoorstel, moties, debate): `tweede-kamer`.
- **Case law** applying an artikel; a ruling's `verwijzingen` carry JCI ids you can paste into `wetten_text`: `rechtspraak`.
- **Other legislation** (local regulations CVDR, treaties): `overheid-data`; Woo documents: `woo`.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Public, no key, XML. Be gentle: small pages, no bulk
downloads. A law's text is one XML file per version (the Awb is ~3.4 MB), so read it only for the law you need.

| Need | Request |
|---|---|
| Law in force on a date, by afkorting | `https://zoekservice.overheid.nl/sru/Search?x-connection=BWB&operation=searchRetrieve&version=1.2&maximumRecords=5&query=overheidbwb.afkorting="Awb" and overheidbwb.geldigheidsdatum=2026-12-18` |
| By title words | `https://zoekservice.overheid.nl/sru/Search?x-connection=BWB&operation=searchRetrieve&version=1.2&maximumRecords=10&query=overheidbwb.titel all "kinderopvang" and overheidbwb.geldigheidsdatum=2026-12-18` |
| The law's text | the record's `overheidbwb:toestand` / `locatie_toestand` URL (XML on `repository.officiele-overheidspublicaties.nl/bwb/…`) |
| Human page of an artikel | `https://wetten.overheid.nl/jci1.3:c:BWBR0005537&artikel=3:4` (to keep it on one version add `&z=<date>&g=<date>`: `g` is the record's `geldigheidsperiode_startdatum`, `z` its `zichtperiode_startdatum`, or `g` again when that is earlier) |

- One date can give several records of one law: later corrections of the same version. The one with the latest
  `zichtperiode_startdatum` is the current text.
- The SRU has no free-text index (it refuses it as "Unsupported index"): search `overheidbwb.titel`, `afkorting`,
  `rechtsgebied`, `dcterms.identifier`, `type`. Without `overheidbwb.geldigheidsdatum` a title query returns every old
  version, oldest first.
- Encode the CQL (`curl -G --data-urlencode`); `maximumRecords` ≤ 1000, `startRecord` is 1-based.
- Cite the BWB id, the artikel and the wetten.overheid.nl link.
