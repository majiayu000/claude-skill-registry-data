---
name: refresh
description: Find posts that are losing Google clicks or impressions and plan how to refresh each one - what changed in the search results, what to update, cut or add. Uses Search Console via Wriai.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, eeat-ymyl.md, vi-writing-rules.md -->

# Content refresh: recover decaying posts

Read `references/wriai-connection.md` and decide the tier.

## Step 1: find decaying posts

**Wriai tier:**
1. `wriai_list_sites` → confirm the site.
2. `wriai_scan_content_decay` with `siteId` (free). It compares Search Console periods and returns `decayItems` with `decayStatus`:
   - `CRITICAL_DECAY`, `MODERATE_DECAY`: losing traffic, refresh candidates;
   - `REFRESH_READY`: flagged as worth updating;
   - `HEALTHY`, `REFRESHED`, `INSUFFICIENT_DATA`: skip.
   If `total` is 0 and Search Console is not connected, tell the user to connect it in Wriai.
3. Sort candidates by lost clicks (`clicksDropPct` × `currentClicks`), then by business value. Keep the top 5 unless the user asks for more.

**Free tier:** ask for a Search Console comparison export (Pages, last 3 months vs previous 3 months, clicks and impressions). Flag pages that lost more than ~30% of clicks with enough volume to matter.

## Step 2: diagnose each post

For each candidate:

1. Read the post (title, headings, date, main facts, word count).
2. Queries: Wriai `wriai_page_queries` (free) to see what it still ranks for and whether the focus keyword still matches.
3. What changed in the results: Wriai `wriai_serp_analysis` for the main query (2,000 credits; ask before more than 2), Free: web search the main query and read the top results.
4. Classify the cause (one or more):
   - **Outdated:** prices, years, versions, laws, screenshots, dead links.
   - **Intent shift:** results now favor a different format (list vs guide, video, product pages).
   - **Competition:** newer, deeper pages now cover subtopics this post lacks.
   - **Cannibalization:** another page on the same site competes for the same query.
   - **Technical:** noindex, canonical, broken internal links, slow page (check with the `audit` skill if suspected).

## Step 3: refresh plan per post

```
Post: /old-post — clicks −48%, impressions −31%, now 162 clicks at position 8.9   [GSC]
Cause: outdated + competition
Keep: sections A, B (still match intent)
Update: prices (2024 → current, source needed), step 3 (new UI)
Add: H2 "..." and a comparison table (top 3 results all have one)
Cut / merge: section D (thin, off-topic)
Title / meta: proposed
Internal links: add from /x, /y
Date: update "last updated" after real changes only
Effort: 45 min · Priority: High
```

Rules:
- Update the date only when the content really changed.
- Keep the URL. Never suggest a new URL for a refresh; if merging two posts, 301 the weaker one into the stronger.
- High-risk topics: re-check every claim against current primary sources (`references/eeat-ymyl.md`).
- Vietnamese content: `references/vi-writing-rules.md`.

## Step 4: optional rewrite

If the user wants the new version written:
- Wriai tier: `wriai_optimize_post` (about 400-900 credits) for title/meta/content suggestions from the real queries, then write the updated sections here following the `write` skill rules.
- The user (or the `publish` skill for Wriai articles) applies the changes. Existing posts that are not Wriai articles are edited in the CMS by the user; say so clearly.

## Output

1. Summary block.
2. Decay table: `Post | Status | Clicks change % | Impressions change % | Clicks now | Position now | Cause | Priority` (only the values the data actually has).
3. One plan block per post.
4. Re-check reminder: run this skill again in 3-4 weeks to confirm recovery.
