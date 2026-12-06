---
name: striking
description: Find keywords ranking at positions 4-20 in Google Search Console and give each page a concrete plan to reach the top 3 - title, meta, content and internal links. Best with Wriai.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, vi-writing-rules.md -->

# Striking distance: from positions 4-20 to the top 3

Pages that already rank on page 1-2 are the cheapest traffic to win: the page is indexed and trusted, it only needs to match the query better. Read `references/wriai-connection.md` and decide the tier.

## Step 0: input

A site URL (or a Wriai site). Optional: how many pages to work on (default 5), a topic filter.

## Step 1: find the opportunities

**Wriai tier (free tools):**
1. `wriai_gsc_pages` with `site`, `sortBy: "striking"`, `limit: 30`. If `gscConnected` is false: tell the user to connect Search Console in Wriai (Dashboard > Analysis) and stop.
2. For each page, keep queries with position 4-20 and at least ~10 impressions (the tool's `striking` list).
3. Score each page: `impressions of striking queries × (21 - position) / 20`, higher is better. Prefer queries with commercial or clear informational intent; drop brand queries of other companies.
4. Take the top N pages.

**Free tier:** ask the user to export Search Console (Performance → Pages and Queries, last 28 days, with Position) and paste or attach it. Apply the same filter and score. Without data, explain that this skill needs Search Console data and offer the `keywords` skill instead.

## Step 2: diagnose each page

For each selected page:

1. **Queries:** Wriai: `wriai_page_queries` with `url`, current `title` and `focusKeyword` if known (free). It returns all queries of the page and a `keywordCheck` telling whether the focus keyword matches what people search.
2. **On-page:** read the page (raw HTML for title/meta, see the `audit` skill note) or, Wriai tier, `wriai_audit_page` (500 credits; ask if more than 10 pages).
3. **SERP gap (optional, Wriai, 2,000 per keyword):** `wriai_serp_analysis` for the main striking query of the top 1-3 pages, to see which subtopics and formats the top 3 have that this page lacks. Ask before running more than 2.

Check:
- Does the title contain the main striking query (or its exact wording) near the start?
- Does the H1 and the first 60 words answer that query directly?
- Is there a section (H2) for each important secondary query?
- Freshness: an updated date, current year where relevant, outdated facts.
- Internal links: do other relevant pages link to it with descriptive anchors?
- Snippet: is the meta description written to win the click for that query?

## Step 3: plan per page

For each page give concrete, copy-ready changes:

```
Page: /example-page
Main query: "..." — position 7.4, 1,240 impressions, CTR 1.1%   [GSC]
Also: "..." (pos 9.1), "..." (pos 12.5)

1. Title:  current → proposed (≤ 60 chars)
2. Meta:   proposed (140-160 chars)
3. Intro:  rewrite the first 2 sentences to answer "..." directly (draft below)
4. Add H2: "..." covering ... (missing vs top results)
5. Update: ... (outdated fact / year / price)
6. Internal links: add from /page-a ("anchor"), /page-b ("anchor")
Expected effort: 20 min · Priority: High
```

Wriai tier: offer `wriai_optimize_post` (about 400-900 credits per page) to draft the title, meta and content suggestions from the real queries. Send `url`, `title`, `contentText` (plain text, first ~4,000 characters), `seoTitle`, `metaDescription`, `focusKeyword`, `headings`, `language`. Show its suggestions, then your own edits. It does not change the site.

## Step 4: output

1. Summary block (pages found, total striking impressions, top 3 actions).
2. Opportunity table: `Page | Main query | Position | Impressions | CTR | Score`.
3. One plan block per selected page (step 3).
4. Tracking: tell the user to re-check positions in 2-4 weeks; Wriai tier can run this skill again and compare.
5. Free tier: setup hint, phrased around getting Search Console data automatically.

Rules: never claim a position, impression or CTR that did not come from GSC data. Do not promise rankings.
