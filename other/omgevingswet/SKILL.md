---
name: omgevingswet
description: "Building and planning rules at a Dutch address or point under the Omgevingswet (DSO and Ruimtelijke plannen, dso_* tools; each API needs a free key): which rules of the omgevingsplan apply, which omgevingsvisie, omgevingsverordening or waterschapsverordening covers a place, the bestemming and maximum building height in the old bestemmingsplan, drafts ter inzage, and the text of a plan. Use whenever the user asks what may be built or done on a place, even when the source isn't named (\"wat is de bestemming van dit pand\", \"hoe hoog mag ik hier bouwen\", \"welke regels van het omgevingsplan gelden op mijn adres\", \"ligt er een ontwerp van het omgevingsplan ter inzage\", \"what does the zoning plan allow here\"). Not for permits and omgevingsvergunningen (bekendmakingen), parcels and BAG facts (pdok), national laws such as the Omgevingswet itself (wetten), court rulings (rechtspraak) or council papers (raadsinformatie)."
---

# Omgevingswet: rules at a place (dso)

Source: the Omgevingsloket data (DSO-LV, Kadaster): the "Presenteren" API with the documents of the Omgevingswet
(omgevingsplan, verordeningen, visies, drafts) and the "Ruimtelijke plannen" API with the old plans
(bestemmingsplannen). Read only. Licence CC BY 4.0. **Each API needs its own free key.**

Never say what may be built from memory — query it.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** there is no raw tool for these two APIs: send the user to the viewer link
   of the answer (`kaart`).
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/dso.md

## Keys

| Variable | Unlocks |
|---|---|
| `DSO_API_KEY` | documents of the Omgevingswet: `dso_rules`, and `dso_documents` and `dso_text` for `/akn/…` documents |
| `DSO_PLANNEN_API_KEY` | old plans: `dso_zoning`, and `dso_documents` and `dso_text` for `NL.IMRO.…` plans |

Without a key its tools are hidden (see `keysNotSet` in `dutch_data_sources`). With one key `dso_documents` answers
for that half and names the other in `let_op`. Both are requested free at
https://developer.omgevingswet.overheid.nl/formulieren/api-key-aanvragen-0/. Never ask the user to paste a key into
the chat.

## When to use

- What covers this place: omgevingsplan, omgevingsvisie, omgevingsverordening, waterschapsverordening → `dso_documents`
  (`soort` `beleid` for visies and programma's)
- Which rules of the omgevingsplan (or a verordening) apply at this address → `dso_rules`
- Bestemming, bouwvlak, maximum height in the old bestemmingsplan → `dso_zoning`
- Is a new version of the omgevingsplan in ontwerp → `dso_documents` with `soort` `ontwerp`
- The text of an article, a chapter or an old plan → `dso_text`
- Not this source: permits, omgevingsvergunningen and published besluiten → `bekendmakingen`; parcels, bouwjaar and
  BAG → `pdok`; national law (the Omgevingswet itself, Bbl, Bal) → `wetten`; court rulings → `rechtspraak`; council
  papers and debates → `raadsinformatie`; protected monuments → `rijksmonumenten`; how high a building or tree is now →
  `bodem` (`bodem_place`)

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| Documents, old plans and drafts at a place | `dso_documents` | `locatie` (also `gemeente <name>`), `soort` (`regels`, `beleid`, `ontwerp`, `alles`) |
| Articles that apply at a point | `dso_rules` | `locatie`, `document` (`omgevingsplan`, `omgevingsverordening`, `waterschapsverordening` or an id), `zoek`, `max` |
| Bestemming and heights of the old plans | `dso_zoning` | `locatie`, `plan` (one `NL.IMRO.…` id) |
| Text of a document or old plan | `dso_text` | `document`, `onderdeel`, `zoek`, `vanaf` |

## Workflow

1. `dso_documents` with the address. It gives the document ids, the old plans, and whether a pons applies.
2. "May I build or use this here?" needs **both** `dso_rules` (omgevingsplan) and `dso_zoning` (old plans): the old
   plans are still part of the omgevingsplan until a pons replaces them.
3. The rules behind a bestemming: `dso_zoning` gives the artikel number and the plan id; read it with `dso_text`
   (`document` the plan id, `onderdeel` the artikel).
4. An article of the omgevingsplan: `dso_text` with the document id and `onderdeel` (`artikel 22.1`), or `zoek`.
5. Answer with the document or plan id, its version and date, and the link (`kaart` or `link`).

## What a place means

- An **address** is checked on its whole parcel by `dso_documents` and `dso_zoning`. `op` says where a hit lies:
  `adres` (at the address point), `heel perceel` or `deel van perceel`.
- **Coordinates** (`lat,lon` or RD `x,y`) are one point.
- `dso_rules` always checks the **address point** only, also for an address.

## Interpreting results

- `let_op` is part of the answer. **"Not checked: …" means that part was not looked at** (a key is missing, a key was
  refused or the API failed). Silence, or an empty list next to it, is never "nothing applies".
- An empty result is not permission. At sea or outside the Netherlands there is often nothing; a plan can also be
  missing from the data.
- **Pons:** the area where the omgevingsplan has replaced old plans. Replaced plans are in `vervangen_plannen` and no
  longer count there. Some plans, such as TAM plans, still count: check `dso_documents` and `dso_zoning`.
- **Plans in development** (`plannen_in_ontwikkeling`, `regel_status` `in ontwikkeling`) are not in force. Read one
  with `plan` only to say what is coming.
- **Decided, not in force yet:** `nog_niet_in_werking` (only with `soort` `ontwerp` or `alles`) holds what is there on
  one day, two years ahead; what applies only before that day is not seen. A document that is not in force today:
  `dso_text` reads it and says from when it applies; `dso_rules` does not answer for it.
- `nieuwe_versie` marks a new version of a document that is in force now. `dso_text` and `dso_rules` answer with
  **today's** version for that id: never present it as the coming one. The coming text is at the row's `link`.
- `tot` on a document is the day until which that version is valid. It is the change in `nog_niet_in_werking` only when
  it equals that row's `vanaf`.
- **Drafts** (`soort` `ontwerp`): `ter inzage`, `gesloten`, `nog niet begonnen` or `termijn onbekend`. The text of a
  draft is not read here: give its `publicatie` link.
- **Heights:** no bouwhoogte in the data does not mean there is no limit; the rules can set one. Plans can differ:
  report the value per plan, do not pick one.
- `dso_rules`: `hier_specifiek` (a location smaller than the gemeente), `hele_gebied` (rules for the whole area),
  `alleen_activiteit` (by its own location the rule does not apply here). `leden_niet_hier` names the leden that do not
  apply at this point.
- When `dso_text` says that the rules of an old plan were not recognised or not all read, the article can still exist:
  give the link of the plan, do not say that it is missing.
- An old plan that is only a PDF (`alleen_pdf`) says nothing about bestemming or height here: give the link. Its row
  in `dso_zoning` has no `bestemming`, `bouwvlak`, `maten` or `aanduidingen`: that is unknown, not "none".

## A whole document

`dso_text` returns at most 8 000 characters; continue with `vanaf`. For a long document of the Omgevingswet the
contents view adds `volledig_document`: a temporary download link on a server that has download links turned on. The
CLI and a stdio server give no link, and `--full` does not add text here (it lifts the size cap of raw tools): read on
with `vanaf`, `onderdeel` or `zoek`.

## Citing

- "Bron: DSO-LV / Ruimtelijke plannen (Kadaster), CC BY 4.0", with the document id and version or the plan id and
  date, and the link.
- **No legal advice.** Say that the official publication counts, and that the gemeente answers what is allowed.

## Gotchas

- "Omgevingsvergunning" is a permit (`bekendmakingen`), not a rule of this source.
- A municipality can switch off part of an old plan with a rule in the omgevingsplan, without a pons: check `dso_rules`.
- Plan ids keep the code of a former gemeente after a herindeling.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Without a key, use the public viewer
`https://omgevingswet.overheid.nl/regels-op-de-kaart/documenten?locatie-stelsel=RD&locatie-x=121000&locatie-y=487000`
(RD coordinates). With the user's own keys, send each as the header `x-api-key`, only to its own host. Coordinates are
RD with at most 3 decimals. POST only to paths that end in `_zoek`: they are searches.

Bases: `https://service.omgevingswet.overheid.nl/publiek/omgevingsdocumenten/api/presenteren/v8` (headers
`content-type: application/json`, `content-crs: http://www.opengis.net/def/crs/EPSG/0/28992`) and
`https://ruimte.omgevingswet.overheid.nl/ruimtelijke-plannen/api/opvragen/v4` (headers `content-crs: epsg:28992`,
`accept-crs: epsg:28992`).

| Need | Request |
|---|---|
| Documents at a point | `POST https://service.omgevingswet.overheid.nl/publiek/omgevingsdocumenten/api/presenteren/v8/regelingen/_zoek?size=200` with `{"geometrie":{"type":"Point","coordinates":[121000,487000]}}` |
| Text of one document | `GET https://service.omgevingswet.overheid.nl/publiek/omgevingsdocumenten/api/presenteren/v8/regelingen/_akn_nl_act_gm0344_2020_omgevingsplan/documentstructuur` |
| Old plans at a point | `POST https://ruimte.omgevingswet.overheid.nl/ruimtelijke-plannen/api/opvragen/v4/plannen/_zoek?regelStatus=geldend&pageSize=100` with `{"_geo":{"contains":{"type":"Point","coordinates":[121000,487000]}}}` |
| Bestemming of one plan | `POST https://ruimte.omgevingswet.overheid.nl/ruimtelijke-plannen/api/opvragen/v4/plannen/<plan id>/planobjecten/_zoek` with `{"_geo":{"intersects":{"type":"Point","coordinates":[121000,487000]}}}` |

- An id goes into a path with `_` for each `/` and each `-`. An RD y that is an exact multiple of 10 000 gets an empty
  answer: add 0.001.
- Lists are paged (by default 20 a page in Presenteren, 10 or 50 in Ruimtelijke plannen): ask `size=200` or
  `pageSize=100` as above and follow the next page.
- No bestemming at all for a plan can mean that the plan is only a PDF: that is not "no bestemming".
- Developer documentation: https://developer.omgevingswet.overheid.nl/
- Cite the document or plan id and the viewer link.
