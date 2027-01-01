---
name: pdok
description: "Dutch addresses, buildings and parcels from PDOK / Kadaster (pdok_* tools): the BAG facts of an address (bouwjaar, oppervlakte, gebruiksdoel, status), kadastrale percelen with their size, which gemeente, wijk, buurt, woonplaats or waterschap a point or address lies in, and the panden or objects around a point. Use whenever the user asks about one address, building or parcel, even when PDOK isn't named (\"bouwjaar van mijn huis\", \"oppervlakte Dam 1\", \"hoe groot is het perceel\", \"welk kadastraal perceel is dit\", \"in welke buurt ligt deze coördinaat\", \"panden rond dit adres\", \"BAG gegevens\", \"kadastrale grootte\", \"what year was this house built\", \"which parcel is this address on\"). Not for crime or safety of an area (politie-data), statistics of a buurt (cbs-data), boundary map files (dutch_data_map), counts per gemeente, the height of a building or the ground (bodem), map values at an address such as heat or noise (overheid-data), or BGT, BRT and other PDOK datasets (overheid-data)."
---

# PDOK (addresses, buildings, parcels)

Source: PDOK, the Kadaster platform. Locatieserver (addresses, areas, parcels), the BAG OGC API (addresses and
buildings from the Basisregistratie Adressen en Gebouwen) and the BRK kadastrale kaart (parcels). Public, no key.
Licence: BAG Public Domain Mark 1.0; kadastrale kaart CC BY 4.0, attribution "Kadaster".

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/pdok.md

## When to use

- Bouwjaar, oppervlakte, gebruiksdoel or status of one address → `pdok_address` `adres`
- Which perceel an address, a point or an aanduiding ("ASD04 F 6417") is, and its size → `pdok_parcel` `locatie`
- Which gemeente, wijk, buurt, woonplaats, waterschap a coordinate or address lies in → `pdok_locate` `locatie`
- Buildings, flats, berths or parcels around a point, or all pre-1900 panden in a small box → `pdok_features`
  `collectie`, `bij`/`bbox`
- Not this source: crime or safety of an address or buurt, police units → `politie-data` (`politie_address`); figures
  of a buurt (inwoners, WOZ, income) → `cbs-data` (`cbs_neighbourhood`); a boundary file for a map →
  `dutch_data_map`; counts or groups over a whole gemeente (how many panden per bouwjaar) → `overheid-data`
  (`overheid_query`); BGT, BRT, WFS or other PDOK datasets → `overheid-data`; a place name, not an address →
  `cbs_region` or `politie_area`
- How high a building is: the BAG has no heights → the `bodem` skill (`bodem_place`, `oppervlak`).
- Whether a building is a rijksmonument, its architect and history → the `rijksmonumenten` skill (`rce_monument`).

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| One address with its building (BAG) | `pdok_address` | `adres` (street number place, postcode number, or 16-digit BAG id), `geometrie` |
| Areas that contain a point or address | `pdok_locate` | `locatie` (address, `lat,lon`, RD `x,y`) |
| Kadastrale percelen | `pdok_parcel` | `locatie` (address, point or aanduiding), `geometrie` |
| Objects in a small area | `pdok_features` | `collectie` (pand, verblijfsobject, ligplaats, standplaats, perceel), `bij` + `straalM` or `bbox`, `bouwjaar`, `gebruiksdoel`, `minOppervlakte`, `limit`, `geometrie`, `crs` |

## Workflow

1. One address, one fact → `pdok_address`. Give street, number, place (`"Dam 1, Amsterdam"`) or postcode and number
   (`"1012JS 1"`). Add the letter or toevoeging when there is one (`"Oudegracht 10A, Utrecht"`, `"Nieuwegracht 56C-1, Utrecht"`).
2. The area or parcel of that address → read `gebied` and `percelen` from the same result; ask `pdok_parcel` only for
   size and point of the parcels.
3. A coordinate → `pdok_locate`, or `pdok_parcel` for its perceel. Both accept `lat,lon`, `lon,lat` (swapped input is
   recognised and said in a note) and RD `x,y`.
4. What stands around → `pdok_features` with `bij` (an address with number, or a point) and a small `straalM` (default
   50 m, max 250), narrowed with
   `bouwjaar` (`"1900-1950"`, `"<1900"`, `">=2000"`) or `gebruiksdoel`. Never list a whole area: it is capped. A
   landmark, street or place is no `bij`: it is refused. Take a real address near it, or its coordinates.
5. Answer with the id (BAG `identificatie`, perceel id) and `bron`, name the licence, and say the figure is BAG data.

## Interpreting results

- `crs` says the coordinate systems: `punt` has `lat`/`lon` (WGS84) and `x`/`y` (RD, EPSG:28992, metres). With
  `pdok_features` the `crs` argument (`wgs84` or `rd`) picks the system of `punt` and `geometrie`. Geometry is only in
  the result with `geometrie: true` (GeoJSON, lon/lat).
- `bouwjaar` is the year the pand was built. `null` means unknown: the BAG stores 1005 as placeholder and a note
  says so. Never report 1005 as a year.
- `oppervlakteM2` is the gebruiksoppervlakte of the object in m², not the size of the pand or the parcel. A shop or
  office can be large; a flat is its own object.
- `gebruiksdoelen` is a list (woonfunctie, winkelfunctie, kantoorfunctie, …): one object can have several.
  `status` is the BAG status text ("Pand in gebruik", "Bouwvergunning verleend", "Verblijfsobject in gebruik").
- `panden` of an address: usually one; `aantalVerblijfsobjecten` says how many objects share the pand (flats).
  `meerPanden` counts the ones not shown.
- Parcel: `grootteM2` is the kadastrale grootte in m² (the registered size, not a measurement), `soortGrootte` when
  known. `meerPercelen` or `meer` counts what the cap of 10 cut. An aanduiding without the kadastrale gemeente code
  (`"Amsterdam F 6417"`) can match several kadastrale gemeenten: all matches are listed and a note says so. Choose
  nothing silently.
- `onvolledig: true` in `pdok_features`: more objects exist than were returned. Shrink `straalM` or the bbox, or add
  a filter. With `bbox` the items are in server order, not sorted. `bij` items are sorted nearest first: `afstandM` is
  the distance to the object's outline (0 = the point lies inside it).
- `pdok_features` leaves out BAG objects that do not exist (any more): status "Pand gesloopt", "Niet gerealiseerd
  pand", "Pand ten onrechte opgevoerd", "Verblijfsobject ingetrokken" and the like. A note says so. `pdok_address`
  shows the status of its own object as it is.
- `percelen` of `pdok_locate` are the perceel(s) linked to an address, or the one that contains a point: a note says
  which. Results with perceel ids carry the kadastrale kaart licence next to the BAG one.
- `benadering: true`: no exact match, the nearest look-alike is shown (`pdok_locate`); check `weergavenaam` against the
  question. `pdok_address` and `pdok_parcel` never show an object of another number: a free-text hit counts only with
  the asked huisnummer, otherwise they say "address not found". An input that matches several addresses (the same
  number in several places, or a number with letters or toevoegingen) is refused with the candidates.
- `gebied` codes: provincie `PV27`, gemeente `GM0363`, wijk `WK0363AE`, buurt `BU0363AE02`, woonplaats and waterschap
  plain numbers. Each is `{code, naam}` or null.

## Gotchas

- **No owner, no price.** Eigenaar and WOZ or sale prices are not open data (the Kadaster sells them). Say that
  instead of guessing. WOZ-waarde per buurt is a CBS figure (`cbs-data`).
- **Letters and toevoegingen** match exactly: `10` is not `10A`. Write `"Oudegracht 10A, Utrecht"`, a toevoeging as
  `"Nieuwegracht 56C-1, Utrecht"`. A letter that does not exist is an error that names the number without it
  (`"Oudegracht 99A"` → "there is no 99A; existing: Oudegracht 99"). The place may follow without a comma
  (`"Dam 1 Amsterdam"`).
- **A place or street is not an address.** `pdok_address` refuses it with a hint; for a place use `cbs_region`, for the
  area of a point `pdok_locate`.
- **Indeling year.** The codes come from today's Locatieserver. A wijk or buurt in an older `cbs_neighbourhood` year
  may have another code or name: join on the year of the CBS table, not on today's code.
- **Containing area, not nearest address.** `pdok_locate` on a point gives the buurt the point lies in, which can
  differ from the buurt of the nearest address near a border. A point outside the Netherlands is refused.
- **Police units.** Which politie eenheid, district or team covers an address is `politie_address`; PDOK only gives
  gemeente, wijk and buurt.
- **Not a counter.** `pdok_features` lists at most 100 items near one point. "How many panden before 1900 in
  Utrecht?" is `overheid_query` on the BAG dataset with `gebied` and `count`, not a loop over this tool. It counts
  after the boundary check when the scan is complete, else it gives only a lower bound, so keep `gebied` and filters
  narrow. `group` with `gebied` is refused.
- **Daily data.** BAG and BRK update daily; a brand-new address can be missing for a day or two.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Keyless, JSON. Keep requests small (`rows`, `limit`).

| Need | Request |
|---|---|
| Address → ids, codes, parcels, point | `https://api.pdok.nl/bzk/locatieserver/search/v3_1/free?q=Dam%201%20Amsterdam&fq=type:adres&rows=1&fl=weergavenaam,adresseerbaarobject_id,gemeentecode,wijkcode,buurtcode,gekoppeld_perceel,centroide_ll` |
| Areas that contain a point | `https://api.pdok.nl/bzk/locatieserver/search/v3_1/reverse?lat=52.3731&lon=4.8926&type=gemeente&type=wijk&type=buurt&type=perceel&distance=0&rows=10&fl=type,identificatie,weergavenaam,afstand` (RD: `X=121317&Y=487361`) |
| Object facts (oppervlakte, gebruiksdoel) | `https://api.pdok.nl/kadaster/bag/ogc/v2/collections/verblijfsobject/items?f=json&identificatie=0363010003761571` (the pand is `pand.href`) |
| Panden in a box, filtered | `https://api.pdok.nl/kadaster/bag/ogc/v2/collections/pand/items?f=json&limit=5&bbox=4.8920,52.3720,4.8950,52.3740&filter=bouwjaar%20%3C%201950` |
| Parcels in a box | `https://api.pdok.nl/kadaster/brk-kadastrale-kaart/ogc/v1/collections/perceel/items?f=json&limit=3&bbox=4.8935,52.3735,4.8945,52.3740` |

- Locatieserver `gemeentecode` has no `GM` prefix. `distance=0` on `reverse` returns only the areas that contain the
  point; without it the nearest one is returned, also far outside the country.
- OGC API items: coordinates are lon/lat (CRS84) unless you add `crs=http://www.opengis.net/def/crs/EPSG/0/28992`;
  there is no match count, page with the `next` link. `bouwjaar` 1005 is the BAG placeholder for unknown;
  `gebruiksdoel` is a comma-joined string.
- Cite the BAG `identificatie` or the perceel id, PDOK and the licence (BAG Public Domain Mark 1.0; kadastrale kaart
  CC BY 4.0, "Kadaster").
