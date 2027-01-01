---
name: dutch-data
description: Entry point for Dutch public data — routes a question to the right source. Use whenever the user asks about the Netherlands with a factual/data angle (statistics, population, municipalities, neighbourhoods, crime, police, parliament, votes, motions, laws in progress and in force, court rulings, water levels, traffic jams, roadworks and matrix signs now, kenteken, APK, addresses, buildings, percelen, zoning (omgevingsplan, bestemmingsplan), soil and groundwater, air quality, KNMI weather history, aanbestedingen, bekendmakingen (Gemeenteblad, vergunningen), council documents, rijksbegroting, subsidies, algorithms, Woo documents, schools (DUO), health, registered medicines, elections, monuments, government organisations, datasets/APIs, "volgens CBS", "hoeveel …in Nederland", "welke partij stemde …", "uitspraak van de rechtbank …", "is er open data over …"), even when no source is named. Then load the source skill its routing table names.
---

# Dutch public data

Live access to Dutch government open data through the tools of the `dutch-data` MCP server.

**Never quote Dutch figures, votes or rulings from memory — query them, and cite the source id the tool returns**
(CBS table id, Politie table id, ECLI, Kamerstuk/document id, dataset URL).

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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/README.md

## Start

Pick the source from the routing table, then load that source's skill for workflow, parameters and gotchas.

`dutch_data_sources` is about this server, not a step towards data. Call it to see which sources are enabled or why a
tool is missing (`details: true` adds licence, homepage, keys and cache stats). A tool that needs an API key is hidden
until the key is set: `keysNotSet` says what it unlocks and where to request it. Raw tools are off when `RAW_TOOLS` is
false. Never ask the user to paste a key into the chat.

## Routing

| Question is about … | Source skill | Start with |
|---|---|---|
| Official statistics on anything: population, age, origin (herkomst), migration, births/deaths, income, labour, housing, prices, economy, health, education; per gemeente/provincie/wijk/buurt; region membership (provincie, GGD, veiligheidsregio, COROP) | `cbs-data` | `cbs_search_tables`, or a shortcut such as `cbs_population`, `cbs_neighbourhood`, `cbs_region` |
| Registered crime, aangiften, overlast, police response times, clearance rates per region; neighbourhood safety profile for an address; wanted/missing persons, police news, wijkagent, police stations | `politie-data` | `politie_crimes`, `politie_neighbourhood_profile`, `politie_wanted` |
| Tweede Kamer: members, parties (fracties), committees, votes and voting behaviour, moties/amendementen, kamerstukken and dossiers, schriftelijke vragen, debates, transcripts, words spoken per fractie, debate video (watch/clip links), agenda, toezeggingen | `tweede-kamer` | `tk_motions`, `tk_votes`, `tk_search`, `tk_members`, `tk_video` |
| Published court rulings (uitspraken, conclusies): search by court/area/date/topic, counts, full text by ECLI, appeal chains, judges and their side jobs | `rechtspraak` | `rechtspraak_search`, `rechtspraak_ruling` |
| Dutch laws and regulations in force: what an artikel says ("artikel 6:162 BW", "Awb"), find a law by name or subject, the text on a past date (peildatum), links to wetten.overheid.nl. For "wat zegt de wet over X" find the law first via `tk_fulltext_search` / `rechtspraak_search` | `wetten` | `wetten_search`, `wetten_text` |
| Water levels, discharge, water/air temperature, waves, wind per measuring location (now, over a period, forecast, tide; yearly max/min/percentiles and threshold exceedance); registered road accidents 2022-2024 (exact counts by gemeente, provincie, outcome, kind, also per 100 000 inhabitants; lists with place and circumstances); older accident years via the yearly BRON downloads; A/N roads (managers, km posts, speed limits); Rijkswaterstaat bridges, tunnels, viaducts, locks; waterway bridges, locks and berths with operating hours; waterway closures (experimental) | `rws` | `rws_water_now`, `rws_water_series`, `rws_accident_count`, `rws_road`, `rws_assets`, `rws_waterway_objects`, `rws_closures` |
| Road traffic now: traffic jams (delay, queue length), accidents and roadworks on A/N roads by road, provincie or place; matrix signs above the lanes; bridge openings now and planned; planned roadworks and travel times (CLI only); electric car charging points (laadpalen): where, free now, power, per gemeente, wijk or near an address | `ndw` | `ndw_traffic_now`, `ndw_matrix_signs`, `ndw_bridge_openings`, `ndw_charging`; CLI `dutch-data ndw roadworks-planned`, `travel-times` |
| Vehicles and parking: what a kenteken (licence plate) belongs to, APK expiry and inspection history, recalls, counts of registered vehicles by make, model, year, colour or fuel (electric, diesel, hybrid), parking garages and P+R, their free spaces right now (vrije parkeerplaatsen), where paid parking and permit zones are (betaald parkeren, vergunninghouders) | `rdw` | `rdw_vehicle`, `rdw_fleet_count`, `rdw_apk`, `rdw_parking`, `rdw_parking_now` |
| Addresses and buildings: bouwjaar, oppervlakte, gebruiksdoel of an address (BAG); kadastrale percelen and their size; which gemeente, wijk, buurt or waterschap a point or address lies in; panden and objects around a point | `pdok` | `pdok_address`, `pdok_locate`, `pdok_parcel`, `pdok_features` |
| Building and planning rules at an address: omgevingsplan articles, which omgevingsvisie or verordening covers it, bestemming and maximum height in the old bestemmingsplan, drafts ter inzage (needs a free key). No permits | `omgevingswet` | `dso_documents`, `dso_rules`, `dso_zoning`, `dso_text` |
| Air quality: NO2, PM10, PM2.5 (fijnstof), ozon and the luchtkwaliteitsindex (LKI) now at a station or near an address, hourly series of a station, which stations measure what, modelled air quality at an address for the next hours | `luchtmeetnet` | `lucht_now`, `lucht_series`, `lucht_stations`, `lucht_forecast` |
| Weather history: temperature, rain, sunshine, wind per KNMI weather station, daily (De Bilt since 1901), hourly, per month/year/season (ijsdagen, tropische dagen, regensom, warmest/coldest); rain in a town from the ~310 rain gauges; nearest station to a place | `knmi` | `knmi_summary`, `knmi_daily`, `knmi_hourly`, `knmi_rain`, `knmi_stations` |
| Public tenders (aanbestedingen): search by buyer, keyword, CPV code, procedure, type, province, period; tenders still open for bids; one notice with documents, winners and amounts (eForms); counts per year, procedure or CPV; find a buyer | `tenderned` | `tenderned_search`, `tenderned_tender`, `tenderned_count`, `tenderned_buyers` |
| Official announcements: what a gemeente, provincie, waterschap or ministerie published in the Gemeenteblad, Provinciaal blad, Waterschapsblad, Blad gemeenschappelijke regeling, Staatscourant, Staatsblad or Tractatenblad; permits and decisions (omgevingsvergunning, evenementenvergunning, kapvergunning, verkeersbesluit, verordening) near an address, per gemeente or topic; counts per gemeente or soort; text of one publication | `bekendmakingen` | `bekendmakingen_search`, `bekendmakingen_text` |
| Council documents of a gemeente, provincie (Staten) or waterschap: raadsvoorstellen, agendas, moties and amendementen with outcome and votes per fractie, minutes, what was said in recorded meetings; which councils are covered and how current | `raadsinformatie` | `raad_search`, `raad_document`, `raad_sources` |
| Algorithms and AI systems that government bodies registered (Algoritmeregister): which algorithms a gemeente, ministerie or uitvoeringsorganisatie (Belastingdienst, UWV) uses; which gemeenten use fraudedetectie or a risicoprofiel; hoog-risico AI-systemen; counts per organisation type, policy area or supplier; purpose, legal basis, IAMA/DPIA and risks of one algorithm | `algoritmeregister` | `algoritmes_search`, `algoritmes_detail` |
| Rijksbegroting: amounts per ministry (hoofdstuk) and artikel, ontwerpbegroting vs jaarverslag (x € 1 000); who received how much subsidy, bijdrage or lening per ontvanger, regeling, hoofdstuk, artikel (realisatie, 2017+) | `rijksfinancien` | `rijksfin_budget`, `rijksfin_instruments` |
| Documents government bodies published on open.overheid.nl (Wet open overheid): Woo-besluiten with released documents, beslisnota's, reports, advice, convenanten; counts per publisher, category, type or theme; the PDF text | `woo` | `woo_search`, `woo_document` |
| Schools and education figures: find schools (address, board, BRIN); per school pupils, advice, doorstroomtoets, exam results; exam pass rates per school or gemeente; mbo, hbo and university students and graduates | `duo` | `duo_schools`, `duo_school`, `duo_exams`, `duo_students`, `duo_query` |
| Boundary map of the Netherlands as GeoJSON/TopoJSON (gemeenten, provincies, wijken, buurten, COROP, veiligheids-/GGD-/arbeidsmarktregio's; for a choropleth or map app): the file URL and the join key | (none, the tool is always available) | `dutch_data_map` |
| Health per gemeente, wijk or buurt (health, loneliness, smoking, weight, noise, money worries), vaccination uptake, causes of death, life expectancy, care costs | `rivm` | `rivm_health`, `rivm_vaccination`, `rivm_mortality`, `rivm_care_costs` |
| Elections and referendums since 1918: results per gemeente, provincie or waterschap, turnout, seats, candidate votes, a party over the years or per gemeente, votes per polling station | `kiesraad` | `kiesraad_results`, `kiesraad_trend`, `kiesraad_municipalities`, `kiesraad_polling_stations`, `kiesraad_elections` |
| National monuments (rijksmonumenten): is an address or number protected, its architect and history; monuments by place, function, architect or near a point; counts. No gemeentelijke monuments or museums | `rijksmonumenten` | `rce_monument`, `rce_search`, `rce_count` |
| Government bodies themselves: address, phone, website, KvK/OIN, whether a gemeente, waterschap, ministerie or zbo still exists, lists of them, mergers (herindeling), splits and renames. No people | `overheidsorganisaties` | `roo_organisation`, `roo_search`, `roo_changes` |
| Registered medicines (geneesmiddelen): which exist with a substance, what one contains (excipients, allergens), holder, prescription or free sale, RVG/EU number, leaflet link. No medical advice, prices or shortages | `geneesmiddelen` | `cbg_search`, `cbg_medicine` |
| Soil and subsurface at a place: soil type, groundwater depth and measured levels, ground height (NAP), how high a building or tree is, soil drillings, CPTs (sonderingen), modelled layers (GeoTOP), AHN point cloud links (LAZ). No pollution or foundation advice | `bodem` | `bodem_place`, `bodem_nearby`, `bodem_groundwater`, `bodem_drilling`, `bodem_geotop`, `bodem_pointcloud` |
| Anything else from government: which dataset or API answers a need (maps/BGT/BRT and other PDOK datasets, fiscale regelingen and zbo finances, other RDW datasets, KNMI forecasts and radar (key needed), bulk TenderNed dataset files, local regulations (CVDR), local datasets); querying Socrata/ArcGIS/OGC API/WFS/CSV datasets; the value of a map layer at an address (heat, noise, flood depth) | `overheid-data` | `overheid_route`, `overheid_query` |

Overlaps:
- Address to area: exact containing gemeente, wijk, buurt, waterschap and perceel of a point or address → `pdok_locate`;
  the police units (eenheid, district, team) and a safety profile of an address → `politie_address`. Boundary
  files for a map → `dutch_data_map`, not `pdok`.
- A place: what may be built or done there → `omgevingswet`; bouwjaar, size and parcel → `pdok`; a permit that was asked or granted → `bekendmakingen`; the Omgevingswet itself and national building rules (Bbl) → `wetten`.
- A map value at a place (heat, noise, flood depth) → `overheid-data`; bouwjaar, size or parcel → `pdok`; how many people report noise nuisance → `rivm`; air quality now → `luchtmeetnet`; what may be built → `omgevingswet`.
- Crime: registered crime → `politie-data`; victim survey (incl. unreported crime) and suspects → `cbs-data`.
- Laws: the text of a law in force → `wetten`; its parliamentary history (wetsvoorstel, moties, debate) → `tweede-kamer`;
  how courts apply it → `rechtspraak`.
- Official announcements: permits, decisions and regelingen in the Gemeenteblad, Staatscourant etc. → `bekendmakingen`; Kamerstukken, Handelingen and Kamervragen → `tweede-kamer` (`tk_fulltext_search`); laws in force → `wetten`.
- Council process (gemeenteraad, Provinciale Staten, waterschap: raadsvoorstellen, agendas, moties, votes, what was said) → `raadsinformatie`; what the council officially published → `bekendmakingen`.
- Algorithms and AI of government bodies → `algoritmeregister`; statistics about AI use by companies → `cbs-data`; the text of AI laws → `wetten`.
- Woo and disclosure: documents a body published (Woo-besluiten, beslisnota's, reports) → `woo`; how to write a Woo request is not a data question.
- Education: a school, exam results or student numbers per institution → `duo`; national education statistics and the education level of residents → `cbs-data`.
- Money: the rijksbegroting and subsidy recipients → `rijksfinancien`; the debate and Kamerstukken about a begroting (incl. suppletoire begrotingen) → `tweede-kamer`; macro figures (staatsschuld, bbp) → `cbs-data`.
- Health: local figures, vaccination, causes of death and care costs → `rivm`; national health surveys, hospital care and population → `cbs-data`; measured air quality → `luchtmeetnet`; police nuisance reports → `politie-data`.
- Elections: results at the polls → `kiesraad`; seats in the Tweede Kamer today → `tk_parties`; votes in parliament → `tweede-kamer`; votes in a council → `raadsinformatie`; no opinion polls in any source.
- Monuments: protected status, architect or history of a building → `rijksmonumenten`; bouwjaar and size of an ordinary building → `pdok`; permits for work on a monument → `bekendmakingen`.
- Medicines: a registered product and what is in it → `geneesmiddelen`; how many people use medicines → `cbs-data`; costs per region and vaccination coverage → `rivm`; the Geneesmiddelenwet → `wetten`.
- Government bodies: one body's address, codes, existence and mergers → `overheidsorganisaties`; gemeenten per provincie or region with figures → `cbs-data`; what a body published → `bekendmakingen` or `woo`.
- Water and ground: groundwater, soil, ground height (NAP), the subsurface and the height of a building or tree → `bodem`; river, lake and sea levels → `rws`; facts of the building or parcel on it → `pdok`.
- Court case *counts* are CBS statistics (`cbs-data`); individual rulings are `rechtspraak`.
- Per-inhabitant rates: `politie-data` adds CBS population itself, `cbs_query` with perInhabitant true for a CBS count table (bijstand, bedrijfsvestigingen, …); for other sources divide by `cbs_population`.
- Totals per veiligheidsregio, GGD-regio, arbeidsmarktregio or COROP from a gemeente table: `cbs_query` with aggregateTo (counts only).

## Answering

- Cite: source name, the id the tool returned, period and region. Mention provisional figures (`voorlopig`).
- Cite `bron` or `url` from the result, and say how recent the data is from `gewijzigd` where a result has it.
- Compare regions with rates or shares, not absolute counts.
- `null` means unknown/secret/not applicable — never 0.

## Direct API fallback

Without the tools, each source skill ends with ready-to-run requests. The public bases:

| Source | Base | Skill |
|---|---|---|
| CBS StatLine | `https://datasets.cbs.nl/odata/v1/CBS/` (v4), `https://opendata.cbs.nl/ODataApi/OData/` (v3) | `cbs-data` |
| Politie (on CBS) | `https://dataderden.cbs.nl/ODataApi/OData/` (tables `47…NED`), `https://api.politie.nl/` | `politie-data` |
| Tweede Kamer | `https://gegevensmagazijn.tweedekamer.nl/OData/v5/` | `tweede-kamer` |
| Rechtspraak | `https://data.rechtspraak.nl/uitspraken/` (≤ 10 requests/s) | `rechtspraak` |
| Wetten (BWB) | `https://zoekservice.overheid.nl/sru/Search?x-connection=BWB`, text on `https://repository.officiele-overheidspublicaties.nl/bwb/` | `wetten` |
| Rijkswaterstaat | `https://ddapi20-waterwebservices.rijkswaterstaat.nl/` (POST JSON), BRON WFS `https://geo.rijkswaterstaat.nl/services/ogc/gdr/verkeersongevallen_nederland/ows`, GDR `https://geo.rijkswaterstaat.nl/arcgis/rest/services/GDR`, FIS `https://www.vaarweginformatie.nl/wfswms/dataservice/1.4` | `rws` |
| NDW | `https://opendata.ndw.nu/actueel_beeld.xml.gz`, `https://opendata.ndw.nu/planningsfeed_brugopeningen.xml.gz` (gzip, DATEX II v3); charging points `https://dotnl.ndw.nu/api/rest/geojson/dynamic-road-status/charge-point-data/v1/features?bbox=…` | `ndw` |
| PDOK (BAG, BRK) | `https://api.pdok.nl/bzk/locatieserver/search/v3_1/`, `https://api.pdok.nl/kadaster/bag/ogc/v2/` | `pdok` |
| Luchtmeetnet | `https://api.luchtmeetnet.nl/open_api/` (≤ 100 requests per 5 minutes, unvalidated) | `luchtmeetnet` |
| KNMI klimatologie | `https://www.daggegevens.knmi.nl/klimatologie/daggegevens`, `…/uurgegevens`, `…/monv/reeksen` (rain gauges) | `knmi` |
| TenderNed (experimental) | `https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties` (keyless JSON, CC0) | `tenderned` |
| Omgevingswet (DSO), with a key | `https://service.omgevingswet.overheid.nl/publiek/omgevingsdocumenten/api/presenteren/v8`, old plans `https://ruimte.omgevingswet.overheid.nl/ruimtelijke-plannen/api/opvragen/v4` | `omgevingswet` |
| Officiële bekendmakingen | `https://repository.overheid.nl/sru` (SRU 2.0, CQL; also the text of Kamerstukken) | `bekendmakingen` |
| Algoritmeregister | `https://algoritmes.overheid.nl/api/algoritme/NLD` (keyless JSON, POST to search; free reuse of texts) | `algoritmeregister` |
| Rijksfinanciën | `https://www.rijksfinancien.nl/open-data/api/json/` (keyless JSON, CC0) | `rijksfinancien` |
| Woo documents | `https://open.overheid.nl/overheid/openbaarmakingen/api/v0/` (keyless JSON, CC0) | `woo` |
| DUO education | `https://onderwijsdata.duo.nl/api/3/action/` (CKAN datastore, keyless, CC BY) | `duo` |
| RIVM (StatLine) | `https://dataderden.cbs.nl/ODataApi/OData/` (keyless, CC BY 4.0; tables `50…NED`) | `rivm` |
| Kiesraad | `https://www.verkiezingsuitslagen.nl` (CSV per election, CC0; station files on data.overheid.nl) | `kiesraad` |
| Rijksmonumenten (RCE) | `https://api.linkeddata.cultureelerfgoed.nl/datasets/rce/cho/services/cho/sparql` (keyless SPARQL, CC BY 4.0) | `rijksmonumenten` |
| Register van Overheidsorganisaties | `https://api-organisaties.overheid.nl/v1/` (keyless JSON, CC0) | `overheidsorganisaties` |
| CBG medicines | `https://www.geneesmiddeleninformatiebank.nl/metadata.csv` (one CSV, about 16 MB, CC0) | `geneesmiddelen` |
| BRO (soil, groundwater) | `https://publiek.broservices.nl/`, `https://api.pdok.nl/tno/`, `https://service.pdok.nl/tno/` | `bodem` |
| data.overheid.nl | `https://data.overheid.nl/data/api/3/action/` (CKAN) | `overheid-data` |
