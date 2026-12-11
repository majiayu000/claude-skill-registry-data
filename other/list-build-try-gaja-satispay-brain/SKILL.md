---
name: list-build
description: "Build a company list from any source that names companies: a search by criteria, an event or exhibitor page, a fund's portfolio, a CSV, an enrichment export or LinkedIn's connections export, a single company link, or a prompt describing a slice of the ICP. Sends the source to the cheapest tool that can read it, normalises every row to a name, a resolvable domain and one observed line, drops only what the ICP lens kills outright, reconciles against the entity pages and the CRM, and refreshes a company that already has a page through sync. Sourcing only, no judgment. Not for: the verdict, the segment, the score or the Fit Explainer (icp-qualifier), the account POV (research), contacts and angles (enrich-persona), the CRM write (sync), a document about a market rather than about companies (ingest)."
when_to_use: "'costruisci una lista', 'trovami aziende che', 'fammi una lista di', 'aziende simili a X', 'prendi gli espositori di questa fiera', 'estrai il portfolio di questo fondo', 'ho un CSV di aziende, sistemalo', 'costruisci la lista dalle mie connessioni LinkedIn', '/list-build'. Fires on a pasted CSV or enrichment export, LinkedIn's Connections.csv, an event or portfolio URL, a single company link, or criteria typed in chat. Not a trigger: 'qualifica questa lista' (icp-qualifier), 'processa questo report di mercato' (ingest)."
goal: "One source in, one normalised and pre-filtered company list out."
outcome: "12-workspace/01-workstreams/gtm/02-prospecting/lists/{slug}.md, one file per source, edited and never dated; the fresh firmographics of a company that already has a page handed to sync variant entity; the birth of new pages only on the operator's explicit yes. Or a STOP record in .claude/skills/list-build/memory.md"
inputs:
  required: [source]
  recommended: [segment, criteria, target-count, list-slug]
tier: shared
validation: verifiable
status: draft
mcps_used: [enrichment-provider, search, scraper, structured-extraction, browser, crm]
feeds_into: [icp-qualifier, sync]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# list-build, a source in, a company list out

This skill finds companies and normalises them. It never decides whether one is worth working: that is the next skill, `icp-qualifier`.

## How it works

### Stop 0, memory and the source

Read [[.claude/skills/list-build/memory.md]] first: its learnings patch the stops below and record which tool read which kind of source.

- **No source given**: `STOP: no source`.
- **A source about a market rather than about companies**, a report, an article, a study, that yields no name and domain pair: `STOP: not a company source`, routed to `ingest`, which lands it in `09-sources/`.
- **"Companies like X" where X resolves to two companies**: `STOP: ambiguous source`, naming both.
- **A list for this source already exists** at `12-workspace/01-workstreams/gtm/02-prospecting/lists/{slug}.md`: the run edits it in place, adding new rows and never duplicating one. A source that yields nothing new: `STOP: duplicate`, with the overlap counted.

### Stop 1, the lens

Open one page at a time, never a parent folder:

1. [[01-foundations/02-audience/01-icp/icp.md]]: the segments and the criteria.
2. [[01-foundations/02-audience/01-icp/exclusion-rules.md]]: the General exclusions.

Compact them into a lens of at most 8 lines before touching a tool: what is plainly in, what is an automatic exclusion, which segment this run hunts. The later stops work from the lens, never from the pages. A page still a skeleton is named `[UNAVAILABLE]` in the closing report and the run goes on with what is filled and with the criteria the operator typed. Both pages skeletons and no criteria in the request: `STOP: no lens`, because nothing is sourced against an ICP nobody can state.

### Stop 2, send the source to the cheapest tool that can read it

The ladder is the cost, walked downward: no tool, then a structured lookup, then a page read, then a browser. A rung lower is used only when the rung above returned nothing usable, and the closing report names the rung that answered. Each role's vendor is in [[.claude/tools/connections.md]].

| Source | First | Fallback | Why this order |
|---|---|---|---|
| criteria typed in chat | the Enrichment provider's company search | the Search provider, then a plain web search | a firmographic query, no page fetched |
| "companies similar to X" | the Search provider | a web search on the firmographics of X | it resolves similarity by meaning |
| an event, exhibitor or attendee page | the Scraper, one page | Structured extraction with `{company, website, note}` when the markup is a dirty table | the page read is one call, the schema pass a second |
| a fund's portfolio | the Scraper's site map, then the portfolio page | Structured extraction on the same page | the map finds the page without guessing the path |
| a page behind a click, a login or an infinite scroll | a browser | none | last rung, it costs a session |
| a CSV, a spreadsheet or an enrichment export | no tool, parsed locally | none | the rows are already there |
| LinkedIn's `Connections.csv`, in the data archive in `09-sources/raw/` | no tool, [[.claude/skills/list-build/scripts/linkedin_connections.py]] | the Enrichment provider, company lookup by name, for the names left unmatched | the rows are there, the domains are not |
| a single company link | the Enrichment provider, company lookup | the Scraper on the home page | one call returns what a page read would infer |

**The Enrichment provider is metered.** Over 50 rows, state the credit cost of the bulk call in chat before firing it, and prefer one bulk call to many single ones.

**LinkedIn's connections.** Their list is `12-workspace/01-workstreams/gtm/02-prospecting/lists/linkedin-connections.md`, refreshed in place at every new archive. `Connections.csv` opens on a few lines of notes above its header and names each company with no domain, so the script reads it, from the zip in place: it skips to the real header, never reads the email column, sets aside a row with no company or a placeholder such as Self-employed, and matches each company by its NAME. The name is normalised, accents and punctuation dropped, lower case, a leading `the` and every legal form at the end stripped, so `Acme S.p.A.` and `ACME SRL` are one company, then compared with known name and domain pairs, cheapest first:

    python3 .claude/skills/list-build/scripts/linkedin_connections.py 09-sources/raw/<archive>.zip --entities 03-entities/org --known <crm-companies.csv>

`--entities` reads the title and the `domain:` anchor of every page in `03-entities/org/`. `--known` takes any CSV with a name and a domain column, saved to a temporary file outside the repo: the CRM's companies when a CRM is connected, then, for the names the run left in `unmatched`, the Enrichment provider's company lookup by name, written with the name the provider returned and never the name asked, and passed in a second run. A name equal to one domain enters with it, and stop 5 reconciles it on that domain like any other row. A name equal to two domains is `ambiguous name`, one equal to none is `no domain by name`, and both stay out: every row left out is counted by its reason, in rows, for the closing report.

### Stop 3, normalise

Every row carries the company name, a resolvable domain, and one line of what was observed about it, dated with the day of the run. A candidate with no domain does not enter: it is a name, not a company, and the next skill cannot work it. From LinkedIn's connections, the domain is the one the name match found, and the observed line counts the connections at the company and names their roles.

### Stop 4, the light pre-filter

Drop only what the lens kills outright: a General exclusion the row already answers, such as an industry plainly outside the ICP or a size far outside its acceptable range. **When in doubt, keep.** The verdict is the next skill's: a false drop here is invisible to it, while a false keep costs one row of its attention. The pre-filter empties the list: `STOP: zero survivors`, naming the exclusion that fired, and no file is written.

### Stop 5, reconcile against what is already known

Two reads, in this order, and neither writes anything:

1. `03-entities/org/`, matched on the domain and the anchors of [[03-entities/CLAUDE.md]], never on the name.
2. The CRM, which holds the universe and answers whether the company is already there.

A company already known is not sourced again: its row carries the wiki-link to its page in the `Page` column, `[[03-entities/org/{slug}/{slug}.md]]`, never a path in backticks. Every candidate already has a page and no firmographic moved: `STOP: all known`, the overlap reported, nothing refreshed, no file written.

### Stop 6, refresh what has a page, and only that

A company that already has an entity page gets the fresh firmographics this run paid for handed to `sync` variant `entity`, as dated `[fact]` rows.

A company with no page does not get one here: the CRM holds the universe, and a page is born when somebody starts working the account, the birth conditions of [[03-entities/CLAUDE.md]]. Sourcing two hundred companies from a portfolio is not working them. **The birth is offered, never taken**: the closing report asks, with the count, and only on the operator's explicit yes is the batch handed to `sync` variant `entity`.

### Stop 7, write, then report

Write the file, run `python3 .claude/skills/brain-lint/scripts/lint.py --path <the file>`, then close in chat: the pages opened, the tool rung that answered, how many candidates the source yielded, the rows left out by reason when the source was LinkedIn's connections, how many the pre-filter dropped and why, how many were already known, how many pages were refreshed, and the birth question when there is one.

## Output

`12-workspace/01-workstreams/gtm/02-prospecting/lists/{slug}.md`, one file per source. The slug names the source and never the date: a list is edited, not accumulated. The file carries the frontmatter of a personal page (`scope: personal`, `tags: [gtm, prospecting]`), one line naming the source and the date every observation was made on, then:

    | Company | Website | Observed YYYY-MM-DD | Page |

Four things never enter a row: a score, a verdict, a segment label, and any CRM state. They are a judgment this skill does not make, and a state that goes stale within a week.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | source | reason` under `## STOP records` of [[.claude/skills/list-build/memory.md]]:

- `no source`: nothing to read.
- `not a company source`: no name and domain pair; routed to `ingest`.
- `ambiguous source`: the reference company resolves to two, both named.
- `duplicate`: the list for this source exists and the source yields nothing new.
- `no lens`: both ICP pages are skeletons and no criteria were typed.
- `zero survivors`: the pre-filter emptied the list; the exclusion named.
- `all known`: every candidate already has a page and nothing moved.

## References

- The segments and the criteria: [[01-foundations/02-audience/01-icp/icp.md]]
- The general exclusions: [[01-foundations/02-audience/01-icp/exclusion-rules.md]]
- The anchors, the matching order and when a page is born: [[03-entities/CLAUDE.md]]
- The roles of the tools: [[.claude/tools/connections.md]]
- LinkedIn's connections read and matched by name, and its tests: [[.claude/skills/list-build/scripts/linkedin_connections.py]]
- The entity write: [[.claude/skills/sync/SKILL.md]]
- Memory, learnings and STOP records: [[.claude/skills/list-build/memory.md]]
