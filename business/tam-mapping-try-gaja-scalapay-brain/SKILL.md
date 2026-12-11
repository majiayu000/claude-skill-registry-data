---
name: tam-mapping
description: "Map the whole addressable market as companies: read broad criteria from the ICP and the exclusion rules (industry, size band, geography), pull every matching company from the data providers, enrichment providers first, then structured extraction, search and scrape, fill each field by a waterfall where the first provider that returns it wins, dedupe by domain in a script, show a cost estimate and wait for the operator's ok before the run, then deliver a CSV with broad filterable columns and a summary counting the companies by segment, size and geography, with field coverage, providers used and cost. Companies only, never people. Not for: a list of accounts to work now (list-build); the gate verdict and the Account Score of a company (icp-qualifier); signals on accounts (signal-scan); contacts at the companies (enrich-persona)."
when_to_use: "'mappami il TAM', 'prendi i dati sul nostro ICP e mappami tutto il TAM', 'mappa tutto il mercato con il waterfall enrichment', 'quante aziende ci sono nel nostro TAM?', 'dimensiona il mercato per segmento, dimensione e geografia', 'quanto e' grande il TAM in Italia?', 'tam mapping', '/tam-mapping'. Fires before list-build, when the team needs the size of its market to plan its strategy, its segmentation and its territories."
goal: "The whole market in one filterable file, with the count of companies by segment, size and geography and what it cost to know it."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/tam/{YYYY-MM-DD}-tam.csv and 12-workspace/01-workstreams/gtm/02-prospecting/tam/{YYYY-MM-DD}-tam.md, or a STOP record in .claude/skills/tam-mapping/memory.md"
inputs:
  required: [criteria]
  recommended: [geography, size-band, budget]
tier: shared
validation: verifiable
status: draft
mcps_used: [enrichment, search, scraper, crm]
feeds_into: [list-build, icp-qualifier, campaign-strategist]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# tam-mapping, every company in the market, counted

Broad criteria in, the whole market out as companies. The fields are wide on purpose: the file is mapped once and filtered many times, into segments, territories and lists.

## How it works

### Stop 0, memory and the criteria

- Read [[.claude/skills/tam-mapping/memory.md]] first: its learnings patch the stops below.
- Open [[01-foundations/02-audience/01-icp/icp.md]]: the Firmographic criteria (industry, geography, the acceptable range as the broad level, the sweet spot as the core) and the Segments table (the size band of each segment).
- Open [[01-foundations/02-audience/01-icp/exclusion-rules.md]]: the general exclusions a firmographic field can check (a competitor's domain, a business model named in a description). An exclusion settled only on a call stays out of the TAM filter.
- The operator's words win over the page: `geography` and `size-band` narrow or widen what the ICP says.
- Write the criteria as `tam/{YYYY-MM-DD}-raw/criteria.json` in the shape `waterfall.py` declares, and show them in chat in three lines: industry, size band, geography.
- A skeleton ICP and no criteria from the operator: `STOP: no criteria`, asking for the industry, the size band and the geography. A skeleton page with criteria from the operator is no stop: the run goes on and the summary closes on one line naming the page.
- Today's `tam/{YYYY-MM-DD}-tam.md` exists: `STOP: already mapped`, its path named. An older TAM is read for the comparison at Stop 4.

### Stop 1, the providers, enrichment first

- Read [[.claude/tools/connections.md]] and keep every role that returns company data whose state is `connected` or `declared`, in this waterfall order: the Enrichment provider rows, then Structured extraction, then the Search provider, then the Scraper. Inside one role, the vendors keep the order the page lists them.
- The first provider that can search companies by criteria is the source of the universe; the ones after it only fill the fields still empty.
- A provider export the operator names (a CSV of companies) stands in for that provider's calls, in the same place of the order.
- No provider can list companies, none answers and no export is named: `STOP: no provider`, naming the rows read.
- Read the web contract in [[.claude/tools/routing.md]].

### Stop 2, the cost, before anything is spent

- Ask the first provider for the count of companies matching the broad criteria, with a count call or the total of a first page.
- Take each provider's price per company from its own listed price, and run:

```bash
python3 .claude/skills/tam-mapping/scripts/estimate.py --count {count} --step {provider}={price} --step {provider}={price} --budget {budget}
```

- Exports are already paid: the estimate covers the providers still to call, and with none left to call the run goes on without the wait.
- Show the table and wait for the operator's explicit ok. No ok: `STOP: not confirmed`, nothing spent. Over `budget`: propose a narrower geography or size band, never a silent sample.

### Stop 3, pull, then the waterfall

- Page through the first provider until the count is reached. Each provider's rows go to `tam/{YYYY-MM-DD}-raw/{provider}.csv` in the columns `domain, name, industry, employees, revenue, country, region, city, founded, linkedin_url, description`, the provider's labels mapped onto them, a field it did not return left empty.
- For the next provider, send only the domains with a field still empty, and only for those fields.
- Read the CRM's company domains into `tam/{YYYY-MM-DD}-raw/crm-domains.txt`, one per line, so the TAM marks what is already held. No CRM: the column says `no` everywhere and the summary says it was not read.
- No company and no person is written to the CRM or the entity layer. People are never pulled.

```bash
T=12-workspace/01-workstreams/gtm/02-prospecting/tam
python3 .claude/skills/tam-mapping/scripts/waterfall.py --criteria $T/{YYYY-MM-DD}-raw/criteria.json --raw $T/{YYYY-MM-DD}-raw --order {providers in order} --out $T/{YYYY-MM-DD}-tam.csv --crm $T/{YYYY-MM-DD}-raw/crm-domains.txt --price {provider}={price}
```

The script dedupes by domain, fills each field from the first provider that has it and records which, drops the excluded and the companies outside the broad criteria with their count, places each company in its segment, its size band and `core` or `adjacent` with a one-line reason, marks `in_crm`, and prints the summary.

### Stop 4, write the summary

Write `tam/{YYYY-MM-DD}-tam.md` in the shape under Output, with the script's tables as printed: counts are never redone by hand. Against an earlier TAM, one line per count that moved. Show the counts by segment, size and geography in chat.

## Output

**Declared home:** `12-workspace/01-workstreams/gtm/02-prospecting/tam/{YYYY-MM-DD}-tam.csv` and `12-workspace/01-workstreams/gtm/02-prospecting/tam/{YYYY-MM-DD}-tam.md`, dated because each mapping is a snapshot, beside the provider files in `tam/{YYYY-MM-DD}-raw/`.

The CSV, one row per company: `domain, name, industry, employees, revenue, country, region, city, founded, linkedin_url, description, employee_band, segment, icp_fit, fit_reason, in_crm, sources`, where `sources` names the provider behind each field.

    ---
    status: emergent
    scope: personal
    description: "TAM of YYYY-MM-DD"
    last-reviewed: YYYY-MM-DD
    tags: [gtm, icp, data]
    related: []
    ---

    # TAM, YYYY-MM-DD

    Criteria in three lines, the pages they came from, the operator's overrides.

    ## Companies             kept, returned, merged, dropped by reason
    ## By segment
    ## By size band
    ## By country
    ## By ICP fit            and how many the CRM already holds
    ## Field coverage
    ## Providers and cost    the waterfall order, returned and filled per provider, estimate against spent
    ## Against the last TAM
    ## Next                  a slice to list-build, the segments to campaign-strategist
    ## Sharpen with          one line per skeleton page, its wiki-link

**STOP record**, printed in chat and appended as a dated row `YYYY-MM-DD | criteria | reason` under `## STOP records` of [[.claude/skills/tam-mapping/memory.md]]:

- `STOP: no criteria`: the ICP is a skeleton and the operator gave no industry, size band or geography.
- `STOP: already mapped`: today's summary exists, its path named.
- `STOP: no provider`: no row of the stack lists companies or answers, and no export was named.
- `STOP: not confirmed`: the estimate was shown and the operator did not confirm it.

## References

- Memory, learnings and STOP records: [[.claude/skills/tam-mapping/memory.md]]
- The broad and the core criteria, the segment bands: [[01-foundations/02-audience/01-icp/icp.md]]
- What is out whatever else is true: [[01-foundations/02-audience/01-icp/exclusion-rules.md]]
- The providers and their order: [[.claude/tools/connections.md]]
- The web contract: [[.claude/tools/routing.md]]
- The estimate: `.claude/skills/tam-mapping/scripts/estimate.py`
- The waterfall, the dedupe and the counts: `.claude/skills/tam-mapping/scripts/waterfall.py`
- The next stop on a slice: [[.claude/skills/list-build/SKILL.md]]
- The flow it opens: [[.claude/sops/prospecting-chain.md]]
