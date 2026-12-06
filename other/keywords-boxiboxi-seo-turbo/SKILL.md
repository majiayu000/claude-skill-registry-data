---
name: keywords
description: Keyword research - expand seed keywords, classify search intent, group keywords by page, build a topic silo and priority list. Real search volume and SERP data when Wriai is connected.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, vi-writing-rules.md -->

# Keyword research

Read `references/wriai-connection.md` and decide the tier. If the market is Vietnamese, also apply `references/vi-writing-rules.md` (diacritics, shorthand normalization).

## Step 0: mode and questions

| Input | Mode |
|---|---|
| 1-9 seed keywords | **Expand**: find variants, then classify |
| 10+ keywords (pasted or file) | **List**: classify directly, expand only if asked |
| A domain or URL | **Site**: read the site, extract its topics, then run Expand |

Ask once, only for what is missing: product/service, market (country/cities), goal (traffic, sales, leads), how many keywords (default 50-150), any data to paste (Keyword Planner, Search Console, Ahrefs/Semrush exports).

Keep the user's keywords exactly as typed. Suggest variants as new rows marked `suggested`.
If a seed is ambiguous (brand name that is also a common word), state the meaning you use in one line and keep it.

## Step 1: collect keywords

**Wriai tier** (ask before going over 5,000 credits):
1. `wriai_keyword_suggest` for each seed (500 each): live Google autocomplete.
2. `wriai_keyword_ideas` with up to 10 seeds per call (2,000 per call): **real monthly search volume**, competition and bids from Google Ads.
3. Site mode: `wriai_get_saved_radar` (free) if the site is in Wriai; otherwise offer `wriai_run_ai_radar` (1,500) for niche, core keywords and content gaps.

**Free tier** (budget: about 15-25 searches or fetches):
1. Web search each seed; note page types in the results and any "People also ask" / related searches you can see.
2. Autocomplete patterns: seed + `what is / how to / price / best / vs / review / near me / for beginners` (Vietnamese: `là gì / cách / giá / loại nào / so sánh / review / mua ở đâu / có tốt không`). If URL fetching is allowed, read `https://suggestqueries.google.com/complete/search?client=firefox&hl=<lang>&gl=<country>&q=<seed>`; skip silently if it fails.
3. Competitors (site mode or when named): read menus, categories and article titles of 2-3 ranking sites.

**Pasted data:** use it as given. Keyword Planner ranges stay ranges (`1K-10K`). Search Console positions 4-20 are **near wins**: already ranking, easier than new pages.

Normalize: merge duplicates, fix spelling and diacritics, drop off-topic terms. Group names always use the clean form.

## Step 2: demand and competition

- Wriai tier: volume from `wriai_keyword_ideas` `[Keyword Planner]`.
- Free tier: never invent volume. Write `no data` and an estimate `High / Medium / Low` with the reason (autocomplete appears early, ads at the top, big brands everywhere → High; only appears for full long phrases → Low).
- Competition `Strong / Medium / Weak` `[estimate]`: big specialist sites and marketplaces in the top results → Strong; forums, thin or old posts → Weak (easy to enter).

## Step 3: intent

Each keyword gets one main intent: `Informational`, `Commercial` (comparing), `Transactional` (ready to buy/contact), `Navigational` (a brand), `Local`. Add the page type that fits: guide, how-to, list/best-of, comparison, review, product/category page, service page, local landing page.

Wriai tier: for the main keyword of each top-priority group, `wriai_serp_analysis` (2,000 each, ask first if more than 2) confirms the intent from the real top 10.

## Step 4: groups, silo, priority

1. **One group = one URL.** Keywords that the same page can rank for go together; different intent or page type means a different group.
2. **Silo:** pillar pages (broad topics) → cluster pages (groups) with planned internal links both ways.
3. **Priority score** per group, 1-5 each: demand, business value (closer to buying = higher), ease (weak competition, near-win in GSC), fit with the site. Sort by total.
4. Mark the top 5-10 groups **Do now**.

## Output

1. Summary block.
2. Keyword table: `Keyword | Volume [source] or estimate | Intent | Page type | Group | Note`.
3. Group table: `Group (URL slug) | Main keyword | Secondary keywords | Intent | Page type | Priority | Status (new page / improve existing URL)`.
4. Silo as an indented list.
5. **Keyword cards** for the Do-now groups, ready for the `outline` skill:
   ```
   Main keyword: ...
   Secondary: ...
   Intent / page type: ...
   Target URL: /...
   Notes: ...
   ```
6. Files (Claude Code): save the keyword table as CSV.
7. Free tier: setup hint, phrased around the missing search volumes.
