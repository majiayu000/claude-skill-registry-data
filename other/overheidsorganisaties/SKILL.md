---
name: overheidsorganisaties
description: "Dutch government organisations from the Register van Overheidsorganisaties (roo_* tools): gemeenten, provincies, waterschappen, ministries, zbo's, agencies and joint bodies, with visiting and postal address, general phone, e-mail and website, KvK, OIN, RSIN and register codes, web domains, Woo index and WNT/Woo classification, whether a body still exists, and mergers, splits and renames, announced ones too. Use whenever the user asks who or where a government body is, what its number or address is, which bodies of a kind there are, or what was merged or abolished, even when the register isn't named (\"adres van het ministerie\", \"KvK van een gemeente\", \"herindelingsplannen\"). Not for names of officials (no people; MPs: tweede-kamer), figures or gemeenten per region (cbs-data), algorithms (algoritmeregister), tenders (tenderned), schools (duo) or police stations (politie-data)."
---

# Government organisations (ROO)

Source: the Register van Overheidsorganisaties, kept by Logius (organisaties.overheid.nl). CC0, no key.

Never say from memory that a body exists, was merged or has an address — query it.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** fetch a GET request of "Direct API fallback" below with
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/roo.md

## When to use

- One body: address, phone, website, KvK/OIN/RSIN, whether it still exists → `roo_organisation`
- Which bodies there are, and how many: by type, words in the name, provincie, legal class → `roo_search`
- Mergers, splits, renames, new and abolished bodies, past and announced → `roo_changes`
- Not this source: inhabitants, areas and which gemeenten lie in a COROP or GGD region → `cbs-data`; MPs →
  `tweede-kamer`; schools → `duo`; police stations → `politie-data`; what a body published → `bekendmakingen` or
  `woo`.

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| One body | `roo_organisation` | `organisatie` (name, abbreviation, code, KvK, OIN, RSIN or web domain), `onderdelen` (`beschrijving`, `regelingen`, `woo`, `classificaties`, `domeinen`), `max` |
| A list | `roo_search` | `soort`, `zoek`, `provincie` (gemeenten), `onder` (`Woo`, `WNT`, `overheidswerkgever`), `status`, `max` |
| Changes | `roo_changes` | `organisatie`, `type`, `soort`, `van`, `tot`, `max` |

## Workflow

1. A name or number goes straight to `roo_organisation`. Several matches give a list with codes: ask again with the
   code (`gm0153`, `mnre1034`).
2. To list or count, use `roo_search`. `aantal` is the total; `organisaties` can be cut off (`opmerkingen` says so).
3. "Which merge in 2027": `roo_changes` with `van` and `tot`, `type` `gemeente`. "What became of X": `roo_changes`
   with `organisatie`.

## Interpreting results

- Cite "Register van Overheidsorganisaties (Logius), publiek domein" and `bron`, the body's register page. Former
  bodies and some others have no page of their own: `bron` is then the register's home page.
- **`opgeheven` means the body no longer exists**; `tot` is its last day. Never present it as existing. Its address
  and phone number are not asked for. `tot` on a body that still exists is an announced end. `nog niet opgericht` starts
  later.
- `status` `onbekend` means it was not checked, not that the body exists. `roo_organisation` checks one.
- Former bodies are left out of `roo_search` unless `status` is `opgeheven` or `alle`.
- A zbo (and some other bodies) comes with `ministerie`, the responsible ministry, and `kaderwetZbo` (`ja` or `nee`:
  whether the Kaderwet zelfstandige bestuursorganen applies), when the register has it. A missing value is not `nee`.
  The register can still name an abolished ministry: `opmerkingen` then names it and its successor.
- Domains and classifications with a `tot` end on that day; running ones are listed first.
- Read `opmerkingen`: it says what was cut off, not checked or matched on part of the name.
- When a part is "niet opgehaald (storing)", the rest of the answer holds; say what is missing. If the change events
  could not be fetched, the answer gives the date they are from.
- An announced change can still move or be dropped. One dated after the seed's check date is asked again, and the
  body's own record has the last word.
- Change rows use the names of that date: a ministry can have had another name than today.

## Gotchas

- **No people.** This source gives no ministers, mayors, officials or contact persons. MPs: `tweede-kamer`.
- GET only: the register's change forms are not reachable from these tools.
- Abbreviations resolve when the register records them (or they are a common ministry short name); many bodies have
  none. "Not found under the name" never means the body does not exist: try the full name or the web domain.
- zbo clusters (groups such as the Notarissen) are under `soort` `overig`, not `zbo`.
- A general e-mail address or mobile number that may be a person's is left out, and that is said.
- Most change events carry no legal basis in the register, and some founding events have no date. No basis given does
  not mean there is none: look it up with `bekendmakingen` (Staatsblad).
- A gemeente's `provincie` is in the record; `roo_search` by `provincie` uses CBS's current division.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Keyless HTTP GET, JSON, base
`https://api-organisaties.overheid.nl/v1` (specification: `/openapi.json`). Use GET only.

A body by number (also `oin=`, `rsin=`, `organisatiecode=`):

```
GET https://api-organisaties.overheid.nl/v1/overheidsorganisaties/identificatie?organisatiecode=gm0153
```

One body by its identifier, URL-encoded (`gemeente`, `provincie`, `waterschap`, `ministerie`, `zbo`, `so`, `oorg`,
`col` + code), then `/adressen`, `/contact` or `/identificatie`:

```
GET https://api-organisaties.overheid.nl/v1/overheidsorganisaties/https%3A%2F%2Fidentifier.overheid.nl%2Ftooi%2Fid%2Fgemeente%2Fgm0153
GET https://api-organisaties.overheid.nl/v1/overheidsorganisaties/https%3A%2F%2Fidentifier.overheid.nl%2Ftooi%2Fid%2Fgemeente%2Fgm0153/adressen
```

Change events (a list of identifiers, then one event):

```
GET https://api-organisaties.overheid.nl/v1/wijzigingsgebeurtenissen
```

- The full list `/overheidsorganisaties` holds former and current bodies and gives no end date: check a record's
  `einddatum` and the change events before saying a body exists.
- `/contact` and `/woo` answers name contact persons: leave them out.
