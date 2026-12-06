---
name: backlinks
description: Backlink analysis - domain authority, backlink list, anchor texts, gap vs competitors, broken backlinks to redirect, link prospects and an outreach plan. Real link data via Wriai.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, credit-costs.md -->

# Backlinks and authority

Read `references/wriai-connection.md` and decide the tier. Prices are in `references/credit-costs.md`.

**Free tier:** real backlink data is not available from web search. Explain this in one line, then offer what can be done without data: an outreach plan from the site's niche (resource pages, partners, suppliers, local directories, PR angles) found by web search, clearly marked `[estimate]`, plus the setup hint. Do not make up DR, backlink counts or referring domains.

## Wriai tier

### Step 1: scope and budget

Ask (one message): the user's domain, 1-3 competitors (offer to find them with web search if unknown), and the goal:

| Goal | Tools | Typical cost |
|---|---|---|
| **Health check** | `wriai_domain_authority` (free), `wriai_domain_traffic` (free), `wriai_spam_score`, `wriai_anchor_texts`, `wriai_top_linked_pages` | ~7,000 |
| **Competitor gap** | `wriai_domain_authority` for each, `wriai_backlink_gap` | 2,000 per site analysed + 10 per row |
| **Recover lost value** | `wriai_broken_backlinks` | 3,000 |
| **New prospects** | `wriai_link_prospects` per keyword | 3,000 per keyword |
| **Full backlink list** | `wriai_backlinks` (`limit` 100 or 500) | 10 per row |

Show the estimated total for the chosen goals and wait for a yes when it is above 5,000 credits. Nothing is charged when the index has no data for a domain.

### Step 2: run

- `wriai_domain_authority` and `wriai_domain_traffic` for the user's domain and each competitor (free, daily limit) → comparison table.
- Then the tools for the chosen goals. Use `onePerDomain: true` and `limit: 100` first; go to 500 only if asked.
- `wriai_bulk_domain_rating` (10 per domain) to rate a list of prospect domains the user already has.

### Step 3: analyse

- **Authority vs competitors:** DR, referring domains, total backlinks, traffic estimate. Where is the gap and how big.
- **Profile quality:** spam score and risk; anchor mix (branded vs exact-match vs generic vs URL; flag exact-match above ~30% as risky); follow vs nofollow; links concentrated on the homepage vs deep pages.
- **Gap:** referring domains linking to 2+ competitors but not to the user are the best targets. Group them by type (news/media, blogs, directories, resource pages, forums, partners).
- **Broken backlinks:** pages with backlinks that return 404/410/5xx → a 301 redirect to the most relevant live page recovers that value. List `Broken URL → Suggested target → Linking domains`.
- **Prospects:** sort by relevance first, then DR. Drop obvious link farms and spam.

### Step 4: outreach plan

For the top 10-20 targets: `Domain | DR | Type | Why they would link | Angle | Page of ours to pitch`.
Give 2-3 short outreach email templates (in the user's language) for the main angles: resource addition, broken-link replacement, data/expert contribution. No mass-email or link-buying advice; follow search engine guidelines.

## Output

1. Summary block (credits used).
2. Authority comparison table.
3. Findings by goal (tables above).
4. Redirect list for broken backlinks (if run).
5. Outreach plan and templates.
6. Claude Code: save long tables as CSV in `seo-turbo-reports/`.
