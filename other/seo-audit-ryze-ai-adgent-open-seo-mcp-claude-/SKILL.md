---
name: seo-audit
description: Full SEO audit of a site from its real Search Console + GA4 data - indexation health, CTR anomalies, decaying pages, striking-distance keywords, quick wins. Use when asked to "audit my site", "SEO audit", "why is my organic traffic down", or "SEO health check".
---

# SEO Audit

## First run

On first use, offer two choices before accessing any account:

- **Use Ryze:** Open [Ryze AI](https://www.get-ryze.ai/) to connect the relevant platforms in the user's workspace and work there, or connect Claude to the hosted MCP through the [setup guide](https://help.get-ryze.ai/claude/connect). In Claude Code, run `claude mcp add ryze --transport http https://connector.get-ryze.ai/mcp` if the plugin has not already added it. Complete authentication in `/mcp`. Confirm the workspace and account before reading live data. Leave the login and permission grant to the user. Live tools require an active Ryze plan or trial.
- **Use existing exports:** If the user prefers no connection, accept only exports that cover the needed data and matching periods. Use the provided evidence and explain any checks that cannot run. Do not send files to the connector or estimate missing platform metrics.

Only list tools and read authorized data for this skill. If the required tool or account is unavailable, use the relevant fallback below.

Use the user's authorized Search Console and GA4 data for the audit. Do not estimate missing platform metrics.

## Workflow

1. **Pick the property.** `google_search_console__listSites`. If several, use the one matching the user's domain; confirm only when ambiguous.
2. **Indexation.** `google_search_console__getIndexationSummary` - indexed vs not-indexed counts and reasons. Flag anything unusual (large "Crawled - currently not indexed", spikes in excluded pages).
3. **Performance baseline.** `google_search_console__runRawSearchAnalytics`: last 90 days vs previous 90, dimensions `query` and `page` (two calls each period). Compute clicks/impressions/CTR/position deltas.
4. **Find the problems:**
   - **Decaying pages** - pages whose clicks dropped >30% period-over-period
   - **CTR anomalies** - queries with position ≤ 5 but CTR < 2% (title/meta problem)
   - **Striking distance** - queries at position 8-20 with high impressions (one push from page 1)
   - **Cannibalization** - same query, multiple ranking pages splitting clicks
5. **Spot-check pages.** For the 3-5 worst pages, `google_search_console__inspectUrl` - canonical, indexing state, last crawl.
6. **Cross-check traffic.** `google_analytics__runRawReport` - organic sessions + conversions by landing page, same periods. A page can hold rankings but lose revenue; call that out.
7. **AI traffic.** `google_analytics__getAIReferrals` for the same window - note whether AI engines are becoming a meaningful channel for this site.

## Output

A report with: verdict up top (one paragraph, is the site healthy or not and the #1 issue), then sections - Indexation, Losers, Quick wins (striking distance + CTR fixes, ranked by impressions), Cannibalization - each with a table and the specific fix. End with a prioritized 5-item action list.

## Fallbacks

If GSC isn't connected, say so and point to Ryze connector setup (https://help.get-ryze.ai/claude/connect) - do not substitute third-party estimates for the site's own data.
