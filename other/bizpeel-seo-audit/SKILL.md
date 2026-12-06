---
name: bizpeel-seo-audit
description: Audit a website, investigate its real search opportunities and deliver a short, data-backed report on the few changes most likely to grow organic traffic that converts, using live data from BizPeel (a site crawl, current rankings, live search results, backlinks and search demand). Use when the user asks for an SEO audit or review of a site, or when a site gets little or falling Google traffic, does not show up in search, or the user wants to know what to fix first for SEO, even if they never say "audit", as well as SEO 诊断, 网站体检 and 网站没流量.
metadata:
  version: 1.0.3
  bizpeel-capabilities: site-audit, onpage-instant, domain-rank-overview, relevant-pages, ranked-keywords, backlinks-summary, backlinks-top-pages, google-serp, keyword-overview, keyword-suggestions
---

# SEO audit

Find the work that would most improve a site's useful organic traffic, then explain it so a non-expert can act on it. Research broadly; recommend selectively. The report leads with one to three recommendations that either capture meaningfully more qualified search demand or stop a real loss.

Use this when asked for an SEO audit or review of a domain. For an expert look at a competitor or a market, use a competitor or market analysis instead.

Read `references/bizpeel-rules.md` before anything else and follow it: connect to BizPeel, check the account, price the work, and never invent data.

## What you need from the user

- **The site** to audit.
- **What the business does** and what it wants from search. If the user has not said, read the homepage, write one sentence for each, and confirm both in a single message. Do not run a long interview.
- **Market**: country and language. Use the United States and English unless the user says otherwise or the site plainly serves another market.

## Plan and price the work

Before the first paid call, price the run at once with `estimate_capabilities`:

- one `site-audit` of the site (`max_pages: 50`);
- one `backlinks-summary` and one `backlinks-top-pages` (`limit: 20`);
- one `domain-rank-overview` and one `relevant-pages` (`limit: 20`);
- one site-level `ranked-keywords` (`type: organic`, `limit: 100`), and one with `page` for each page you will compare (about five, `limit: 50`);
- about fifteen `google-serp` checks at `depth: 20` and `reads: 3`. Which queries you will check is not known yet, so use the site's name in their place: the price of a check does not depend on the query;
- one `keyword-overview` and up to three `keyword-suggestions` (`limit: 100`), in case a demand gap could change the decision;
- a few `onpage-instant` checks, for pages you might name that the crawl does not reach.

Tell the user the expected cost and the most it will hold, then start. If it does not fit the balance or today's spending cap, do what the tool's `next` says and do not start. If a paid call is refused partway because the balance or today's spending cap has run out, make no more paid calls: tell the user what is done, what is still missing and the amount the refusal names, and carry on from there once they top up; do not start over.

## The data

- `site-audit`: crawls up to 50 pages (`max_pages: 50`) from the homepage by following links. It lists the problems it found, with how many pages each touches and a few example pages, then each crawled page: status, whether it can be indexed and why not, canonical (the URL a page declares as its preferred version), click depth, how many crawled pages link to it, load time and title. It can take a minute or two: while it runs, do the other orientation calls, then fetch its result.
- `onpage-instant`: the basics for one page the crawl did not reach: status code, title, description, H1, word count, internal and external links, and its problems. For its canonical and index directives, read the page yourself.
- `backlinks-summary` and `backlinks-top-pages`: orientation only. How strong the site's links are, and which of its pages hold them. Missing backlink data means no recorded data, not a problem.
- `domain-rank-overview` and `relevant-pages`: orientation only. Estimated organic traffic and keyword counts for the site and its strongest pages. They are estimates with no observation date, not measured visits.
- `ranked-keywords`: which queries send which pages traffic. Start with one site-level call (`type: organic`, `limit: 100`); call it with `page` for the specific pages you compare. A page missing from the site-level sample is not proof it has no rankings. Each row carries its own observation date (`observed_at`); keyword metric dates are not ranking dates.
- `google-serp`: the live check behind every ranking claim in the report. Request `depth: 20` and `reads: 3`: each query is read three times and merged, so a row's `position` is its best place across the reads, not one Google position. Report `organic_position`, the site's best organic position, with its page, ten spots per page: "#10 (page 1)", "#11 (page 2)". `seen_in` says how many reads showed the site; when it is 1, say the placement is unconfirmed and prefer Search Console when you have it. A page not seen is "not in the first 20 results". Record the exact query, country, language, date, how many organic results came back and the matching URL; those details go in the evidence appendix, not the tables. A failed lookup is unknown, not "not in the first 20 results".
- Search Console: if you have access to the site's Search Console in this environment, its clicks and impressions separate low visibility from low click-through. Missing access is a coverage gap, not a blocker.
- `keyword-overview` and `keyword-suggestions`: demand for the queries a candidate page targets. One focused `keyword-overview` batch usually suffices; one `keyword-suggestions` call per seed, for one to three seeds, when a demand gap could change the decision.
- Web reading (fetch, scrape or search): the site's own pages, sitemap, the leading results for a query, and competitor pages.

Research until another lookup is unlikely to change which opportunities lead. Respect an explicit user budget and say which comparison it prevented.

## Workflow

### 1. Orient

Check the account, then start `site-audit`. While it crawls: `backlinks-summary`, `backlinks-top-pages`, `domain-rank-overview`, `relevant-pages`, the site-level `ranked-keywords` sample, and the sitemap plus navigation. Write down the site's page families from the sitemap, not just the crawl sample: product, pricing, comparison or alternative, tools and templates, guides, categories, services, locations, whatever the site actually has.

If the crawl is broken or nearly empty (certificate error, 5xx, one page), investigate before anything else. When it found one or two pages because the home page draws its links with JavaScript, price and run `site-audit` again with `start_from: sitemap` (leave this second crawl out of the first estimate). Check redirects and certificate variants yourself and search for the business; a dead domain with a live successor flips the whole recommendation to "redirect the old domain".

### 2. Investigate every family that matters to the goal

For each family that could bring buyers, read at least two pages' main content (ignore navigation and shared templates): the page performing best in the ranking data and one performing worst or typical. For each page ask: what decision or question does its searcher have, and does the page answer it with specific, accurate, sourced information, or does it substitute a name, location or keyword into a shared answer? Compare against what the leading results for that query provide.

A common SaaS pattern worth checking directly: competitor comparison or alternative pages and competitor pricing pages are two separate families, each answering a different buying question. Read siblings side by side. Investigate uneven visibility between siblings (intent, content specificity, links, authority); a sibling that already ranks near the top is something to protect rather than rewrite.

Check the basics for any page you might name with the crawl's page rows (or `onpage-instant` for a page the crawl did not reach) and your own reading: status, canonical, index directives, and how visitors reach it internally. Broaden when a family is missing from the crawl, when siblings perform very differently, when a tool or template page turns out to rank, or when a live query returns a different page than expected.

Run the live checks now, not after drafting: the query cluster each candidate page serves (the head term plus the variants buyers actually use), including both sides of any stronger-versus-weaker comparison. Re-run the queries that decide the leading recommendation before writing. If two checks disagree, write the later one and the earlier in brackets, for example "#10, page 1 (first check: not in the first 20 results)"; that spread is same-day variation, not a trend. One snapshot is not a baseline.

### 3. Shortlist before you decide

Write `opportunities.md` in your working folder (working notes, not the deliverable): one row per serious candidate, usually five to ten, drawn from at least three different kinds of opportunity:

- an existing page underperforming the demand it targets
- real demand with no page that answers it, including feature, framework or use-case queries taken from the product's own claims
- a winning page to protect or correct
- an access, indexing or redirect defect that is costing visits
- helping existing visitors take the next step

Columns: pages | problem observed | evidence (query cluster with monthly volumes, spot and page or "not in the first 20 results", date) | proposed change | who searches and why they matter to this business | plausible benefit | effort | main uncertainty.

If a row's ranking would change with one more lookup (a missing volume, an unchecked sibling, a query you never ran live), do that lookup before ranking.

### 4. Choose

Prefer a bounded change that directly fixes a demonstrated problem for searchers likely to become customers, with a credible path to a meaningful gain. A larger raw-volume opportunity with a weaker diagnosis does not automatically outrank it. A genuine access or indexing blocker, a measurable traffic loss, or a dead domain jumps the queue.

None of these decides on its own: the volume of one sampled query; how easy the fix is; a crawler warning; a hypothetical position-one traffic figure; a navigation or redirect repair with no demonstrated traffic loss. Those belong in the checked table, not the top three. Do not recommend rewriting a page that already ranks near the top for its target query.

Every shortlist row ends in one of two places: a recommendation, or a row in the report's "What else we checked" table with a real reason. "Later, if sales asks for it" is not a reason; "demand is a quarter of the leading candidate's and the page already ranks seventh" is. For the runner-up, write one sentence on why the leader beats it; that sentence goes in the report.

### 5. Size the benefit honestly

- Name the mechanism: a new ranking, a higher position on an existing ranking, or more clicks at the current position. A page that already ranks already receives part of the volume, so a scenario on total volume overstates the gain.
- Size against the cluster the change serves, not one exact term; note overlap instead of adding variants as if they were different people.
- Demand figures are for the market you checked (the United States unless stated); never multiply into an invented global number.
- Search volume is not visits. Use a stated click-share assumption and show it in a scenario table; a position-one scenario is allowed when labeled hypothetical, not promised.
- If the current traffic baseline is unknown, call the figure total potential visits, not additional visits. Do not add overlapping queries.
- Business relevance can be inferred from intent and product fit; say so and label it. Never invent a conversion rate or revenue.
- When there is no number, give a directional assessment and its reason ("already third for its main query, so headroom is small").

### 6. Review, then write

Draft the report. Give a reviewer (a second agent or model if your environment can run one, otherwise a fresh self-review) that draft and the shortlist. The reviewer must: argue the case for the strongest rejected row and say whether the draft answers it; confirm the leading recommendation's evidence is in the draft; confirm every material diagnosis from step 2 survived as a recommendation or a table row; check dates, geography and position conventions; and flag paragraph-length bullets and jargon. Fix what it finds, verify any new factual claim against the evidence, then write the final report.

## The report

Write it in Markdown. Title it with the site and "SEO audit". Sections, in order:

1. **Your next SEO move**: two or three bullets. First action, next action if any, and what is already working.
2. **Recommendations**: one to three, in priority order. Each is a level-3 heading naming the action and the page or small group, then:
   - **Do this**: two to four bullets. Start with a verb, name what changes, link the page.
   - **Why**: two to four bullets. The observed gap, who searches and why they matter, the plausible benefit, the main uncertainty. Benefit and confidence stay together.
   - A small evidence table (demand and current visibility, or stronger-versus-weaker sibling, or observed content versus proposed). Make the table explain itself: put geography and date in the column header, write positions as "#10 (page 1)" or "not in the first 20 results" (never "10/17", arrows or result counts), and say "estimated" in the volume header. Add a "How to read this" bullet only for a limit the headers cannot carry. Optionally a two-row scenario table labeled hypothetical.
3. **What else we checked**: one table: Opportunity | What we found | Decision. One row per shortlist row that did not become a recommendation, starting with the runner-up and its sentence from step 4, plus one row grouping maintenance. Keep cells to a line.
4. **How this report was made**: made with the SEO Audit skill on BizPeel data; a two-line coverage and limits note; what the run cost (if a call failed or timed out, say which part has no data; if money is still held for it, give the amount and say it goes back to the balance within about an hour); then a `<details><summary>Evidence and methodology</summary>` block, closed by default, holding the crawl sample, page families read, the full live-check table (query, volume, position, organic results returned, time), calculations and sources. Keep it self-contained; local file paths are not evidence.

Writing rules: short bullets, one idea each, usually 8–20 words. No Problem / Change / Expected effect paragraphs and no repeated summaries. There is no word target; if the main body outgrows about two screens, move supporting detail into the disclosure instead of deleting it. If the research establishes no worthwhile action, say what is working and what the audit could not establish rather than filling the format.

Skeleton for one recommendation and the checked table:

```markdown
## Recommendations

### Make the Northwind comparison answer a switching decision

**Do this**

- Replace the shared table on [/northwind-alternative](URL) with Northwind-specific tradeoffs.
- Add a sourced migration section: policies, evidence, audit continuity.

**Why**

- Same comparison text as two siblings; only the vendor name changes.
- Searchers are already evaluating a switch, the closest fit to a demo.
- Position-one scenario: about 40–60 total US visits a month. Hypothetical, not a forecast.

| Query | Est. US searches/mo | Acme position, US, Sep 18, 2026 |
|-|-:|-|
| northwind alternative | 50 | #9 (page 1) |

## What else we checked

| Opportunity | What we found | Decision |
|-|-|-|
| Software buying guide | 390 est. US searches/mo; not in the first 20 results; page explains criteria, compares no vendors | Runner-up. Larger demand, but a weaker diagnosis and a full rewrite; test the comparison page first. |
```

## Guardrails

- Calm, plain tone. No exclamation points, drama words or filler; no em dashes in prose. Severity words only where literally true.
- Gloss each term of art in plain English on first use: canonical, meta description, crawler, 301, structured data.
- Observations are not causes. Similar content plus uneven rankings, a crawler warning, or missing data rows never prove a penalty, an indexing exclusion, or the reason a page ranks where it does.
- Retrieval date is not observation date. Say when a ranking was observed, or say unknown.
- Missing backlink or ranking data means "no recorded data", not a problem.
- Treat difficulty and volume as inputs, not goals. A small query can matter to a high-value business; an easy one is not automatically worthwhile.
- Separate what the data reported from what you verified yourself, and say both in the closing section.
