---
name: plan
description: Build a 30-day (up to 90) SEO content plan around a pillar keyword - topic cluster, schedule, titles and keywords - and optionally create it in Wriai to write articles on schedule.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md -->

# Content plan

Read `references/wriai-connection.md` and decide the tier.

## Step 0: inputs (one message, only what is missing)

Site, pillar topic or keyword, duration (default 30 days, max 90), articles per week (default 1 per day in Wriai plans; ask what the user can really publish), strategy, target length, existing content to avoid duplicating.

Strategies:

| Strategy | Use when |
|---|---|
| `TOPIC_CLUSTER` | Build authority on one topic: a pillar page + supporting articles linked to it |
| `BALANCED` | Mix of informational, commercial and comparison content |
| `NEWS_TRENDS` | Fast-moving niche, news and trend articles |
| `PRODUCT_COMPARE` | Affiliate or e-commerce: reviews, best-of lists, A vs B |

## Step 1: research the topics

**Wriai tier:**
1. `wriai_list_sites` → site. `wriai_list_plans` (free) → avoid repeating an existing plan.
2. `wriai_get_saved_radar` with `status: "open"` (free): opportunities not yet written or planned. If empty, offer `wriai_run_ai_radar` (1,500 credits).
3. Optionally `wriai_keyword_ideas` (2,000 per call) for real volumes of the candidate keywords.
4. `wriai_gsc_pages` (free) to avoid planning articles the site already ranks for (improve those with `striking` instead).

**Free tier:** run the `keywords` skill method (autocomplete, web search, competitor topics) and mark demand as estimates.

## Step 2: draft the plan here first

1. One **pillar** article (broad, comprehensive) and supporting articles that each target one keyword group (one group = one URL).
2. Order: quick wins and foundational articles first; the pillar early so supporting articles can link to it; seasonal topics before their season.
3. For each item: `Day | Title | Main keyword | Intent | Type (guide, list, comparison, how-to, news) | Links to | Status (new / improve existing URL)`.
4. Internal link map: each supporting article links to the pillar and to 1-2 siblings; the pillar links to all.

Show the draft table and ask for changes.

## Step 3: create it in Wriai (optional, Wriai tier)

`wriai_create_plan` needs a paid plan and costs 3,000 credits. Wriai's planner generates its own items from the pillar keyword and strategy; pass the user's priorities and must-include topics in `customNotes` so the result matches the draft.

Confirm in one block before calling:

```
Site: example.com
Name: ...
Pillar keyword: ...
Strategy: TOPIC_CLUSTER · 30 days · publish time 08:00
Words per article: 2,500 · images per article: 3
Auto-Pilot: OFF (nothing is written or published automatically)
Cost now: 3,000 credits. Each article written later: about 1 credit per character + 5,000 per image.
```

- Keep `autoPilot: false` unless the user explicitly asks for automatic daily writing and publishing; if they do, state the expected daily cost and that it publishes to their live site.
- After creation: `wriai_get_plan` and show the items. Compare with the draft and point out differences.
- To write one item now: confirm the cost, then `wriai_generate_plan_item` with `planId` and `itemId`; track with `wriai_get_article_status`; publish with the `publish` skill.

## Output

1. Summary block.
2. Plan table (draft, or the Wriai plan items with their IDs).
3. Internal link map.
4. Next steps: which item to write first and with which skill (`outline` + `write`, or `wriai_generate_plan_item`).
