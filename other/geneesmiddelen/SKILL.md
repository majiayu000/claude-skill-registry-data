---
name: geneesmiddelen
description: "Medicines registered in the Netherlands, from the Geneesmiddeleninformatiebank of the College ter Beoordeling van Geneesmiddelen (CBG; cbg_* tools): product names, active substances, excipients and allergens (lactose, gluten, soya), licence holder, prescription or free sale, form and route, ATC, parallel imports, additional monitoring, and links to the leaflet (bijsluiter) and SmPC. Use whenever the user asks which medicines exist with a substance, what is in one, who markets it, whether it needs a prescription or what an RVG, RVH or EU number is, even when the register isn't named (\"geneesmiddelen met metformine\", \"medicijn zonder voorschrift\", \"RVG-nummer opzoeken\"). Not for dose, interactions, safety or which medicine to take (leaflet, doctor, pharmacist), prices, shortages or reimbursement, medicine use statistics (cbs-data), care costs or vaccination coverage (rivm), the Geneesmiddelenwet (wetten) or tenders (tenderned)."
---

# Registered medicines (CBG)

Source: the Geneesmiddeleninformatiebank of the College ter Beoordeling van Geneesmiddelen (CBG), read from the one
file it publishes, renewed weekly. CC0, no key.

Never say from memory what a medicine contains or whether it needs a prescription — query it.

## Data access: MCP tools first, direct API as fallback

1. **Use the tools** of the `dutch-data` MCP server. The tools are named here as the server names them (for
   example `cbs_query`); your client may show them with its own prefix in front. They resolve regions and
   periods, page, cache, and keep results small.
2. **The tools don't cover the question:** open the product's own page (`pagina`) or its leaflet link. This source
   has no raw tool, and the register's file is too big for `overheid_get`.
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
- What this source offers, for people: https://github.com/j3lte/dutch-data/blob/main/docs/sources/cbg.md

## When to use

- Which medicines are registered with a substance, by a holder, without prescription, or where an excipient is not listed →
  `cbg_search`
- One medicine by RVG, RVH or EU number or by name: what is in it, who holds it, the leaflet → `cbg_medicine`
- Not this source: how many people use a medicine → `cbs-data`; care and medicine costs per region, vaccination
  coverage, causes of death → `rivm`; the law → `wetten`; tenders → `tenderned`.

## Rules

In this order of weight.

1. **No medical advice.** Give no dose, no interaction, no safety in pregnancy or breastfeeding and no choice between
   medicines, also not from general knowledge dressed up with a register link. Give the leaflet link (`bijsluiter`,
   or `productinformatie` for an EU registration) and send a personal question to a doctor or pharmacist.
2. **Say "not listed", never "without" or "free of".** `zonder` gives the registrations where the register does not
   list the ingredient (`nietVermeld`); that is no proof it is absent. The leaflet and the pharmacist decide. Report
   the counts that were set aside:
   - `onduidelijk`: a name that may hold it (starch for gluten, lecithin for soya or egg, gelatin for fish), a flavour,
     ink, coating or mixture of unnamed content, a substance of biological origin (for a food allergen), an extract,
     tincture or spagyric preparation whose solvent is not named, an oleoresin, a pressed juice or a homeopathic product without
     listed alcohol (for alcohol), or a name not judged yet. These count neither way. `toonOnduidelijk` lists them.
   - `hulpstoffenNietIngevuld`: no excipients filled in, so nobody can say.
   - `glucose` counts lactose. For `varkensgelatine` and `rundergelatine` most gelatine is unclear: the register
     does not always give the animal.
   - `zonder` answers for the ingredients it names in its error and refuses others: then say so and send the question
     to the leaflet or a pharmacist. `bevat` also takes free text (`alleenOpTekst`: only names holding it were found).
   - Manufacturing residues are not named.
3. **Registered is not available and not reimbursed.** This source knows no stock, shortages or prices.
4. **A count is of registrations, not of medicines.** One medicine has several: per strength, form and holder,
   parallel imports included.
5. **The file is weekly and runs behind.** Say its date (`bron.bestandVan`). Not found can mean a different spelling,
   withdrawn (those are removed) or newer than the file.

## Tools

| Need | Tool | Key arguments |
|---|---|---|
| A list or count | `cbg_search` | `tekst`, `stof`, `atc`, `houder`, `aflevering`, `vorm`, `toediening`, `zonder`, `bevat`, `toonOnduidelijk`, `extraMonitoring`, `sinds`, `per`, `max` |
| One medicine | `cbg_medicine` | `middel` (number or name) |

## Workflow

1. A number or a product name goes to `cbg_medicine`. A name that starts several products lists them: ask again with
   the number or the full name.
2. A question about a substance or a group goes to `cbg_search` with `stof` (Dutch names: `metformine`,
   `ethinylestradiol`) or `atc`. `per` (`stof`, `vorm`, `houder`, `aflevering`) gives the breakdown.
3. For an allergy, use `zonder` with the allergen and report all the counts, not only the rows. A strength that is
   not found under a name gives candidates with their strengths: an amount per ml or dose is another strength.
   `cbg_search` `tekst` with an amount finds only the names that write that strength.
   For a combination ("5/10 mg") the order follows the substances, and both orders are found: when a note says some
   names write another order, do not count or pick those as the asked strength without saying so.

## Interpreting results

- Cite "College ter Beoordeling van Geneesmiddelen (CBG), Geneesmiddeleninformatiebank", the number, the file date
  and the product's page (`pagina`).
- `aflevering` is the dispensing status: prescription only, pharmacy, pharmacy or drugstore, or general sale. One
  medicine can have several, by pack size. `zonder_recept` leaves out those that need a prescription for some pack
  sizes; if a note gives a number of them, report it.
- A number with `//` is a parallel import, with `=` a duplicate registration; the part after it is the registration it
  comes from.
- `zelfdeNaam`: several register entries share this number and name; it says what differs.
- `onvolledig`: lines of the file could not be read, so a product can be missing.
- `melding` and `notities` say what was cut or matched loosely.

## Direct API fallback

Only when the tools are unavailable (see "Data access" above). Keyless HTTP GET, CC0.

The whole register is one file of about 16 MB. Download it once to a file, then search that file; never fetch it per
question:

```
curl -s -o geneesmiddelen.csv https://www.geneesmiddeleninformatiebank.nl/metadata.csv
```

The separator is `|`, the first line names the columns, lists within a field are separated by `#`. Find columns by
name. The rows whose substance holds a word:

```
awk -F'|' 'NR==1{for(i=1;i<=NF;i++)c[$i]=i; next} tolower($c["WERKZAMESTOFFEN"]) ~ /digoxine/ {print $c["REGISTRATIENUMMER"], "|", $c["PRODUCTNAAM"], "|", $c["AFLEVERSTATUS"], "|", $c["PRODUCTDETAIL_LINK"]}' geneesmiddelen.csv
```

- Other columns: `HANDELSVERGUNNINGHOUDER`, `HULPSTOFFEN` (empty means not filled in), `BIJSLUITER_FILENAAM`, `ATC`.
- In a field, `$SEMICOLON$` stands for `;` (several dispensing statuses) and `$HASHTAG$` for `#`.
- A name that does not hold the word proves nothing about an allergen: origins are often not named. Do not answer
  "without X" from this file.

The page of one product, with its leaflet: `https://www.geneesmiddeleninformatiebank.nl/nl/rvg08963` (the number is in
`PRODUCTDETAIL_LINK`; EU registrations have `/nl/cp…`).
