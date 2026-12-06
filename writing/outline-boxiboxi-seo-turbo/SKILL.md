---
name: outline
description: SEO content outline for one keyword from the live search results - competitor headings, gaps, H1-H3 structure with writing notes, meta title and description, FAQ and a writer brief.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, eeat-ymyl.md, vi-writing-rules.md -->

# Content outline

Input: one main keyword (or a keyword card from the `keywords` skill). Read `references/wriai-connection.md` and decide the tier. Check the topic risk in `references/eeat-ymyl.md`. Vietnamese content: apply `references/vi-writing-rules.md`.

## Step 0: questions (one message, only what is missing)

Market and language, target URL (new or existing page), goal and call to action, brand profile (`seo-turbo-brand.md`) if not loaded, anything that must or must not be said.

## Step 1: read the search results

**Wriai tier:** `wriai_serp_analysis` (2,000 credits) with the keyword and language: real top 10 titles and URLs, competitor headings, People Also Ask questions, average length.

**Free tier:** web search the keyword; read 4-6 top relevant results (skip forums and marketplaces unless they dominate). Counts are approximate: mark them `[estimate]`.

Write a short **results report**:
- Dominant page type (guide, list, comparison, product page…) and the format that wins (steps, table, calculator…).
- Typical length range (Wriai: from the tool; Free: from the pages read).
- Freshness: are recent dates common?
- What every top result covers (the must-haves).

## Step 2: coverage and gaps

Table: `Subtopic | Covered by (how many of the results read) | Plan`.
- Covered by most: must include.
- Covered by few but useful: include for depth.
- **Not covered by anyone but valuable** (first-hand data, a checklist, a cost breakdown, a local angle, a decision table): mark ★. These make the article different. Aim for at least 2.

## Step 3: structure

- **H1** contains the main keyword naturally, matches the intent.
- **Intro (40-60 words)** answers the core question directly.
- **H2s** follow the reader's order of questions, not the competitor's order. Each H2 note says: what to answer in its first two sentences, which facts or sources are needed, what format (paragraph, list, table, steps).
- **H3s** only where a section has real sub-parts.
- A **FAQ** of 4-6 real questions (PAA from SERP data, or questions seen in results) that the body does not already answer fully.
- **Conclusion** with a concrete next step and the CTA from the brand profile.
- High-risk topics: author box, reviewer, sources section, last-updated date, disclaimer.

## Step 4: on-page

- **Meta title** about 50-60 characters, main keyword early, a reason to click. Give 2 options.
- **Meta description** about 140-160 characters, answers the intent, includes the keyword once.
- **URL slug**: short, lowercase, hyphens, no stop words, no diacritics.
- **Entities to mention**: brands, places, standards, tools the topic needs.
- **Internal links**: 3-5 pages on the same site (Wriai tier: pick from `wriai_gsc_pages` or the site's sitemap) with suggested anchor text; **external sources**: 2-4 primary sources to cite.
- **Schema**: Article/BlogPosting, plus FAQPage, HowTo or Product when the content fits.

## Output

1. Summary block.
2. Results report.
3. Coverage and gaps table.
4. Meta title options, meta description, URL.
5. Outline: H1 / intro / H2 / H3 with writing notes, target words per section, total target length.
6. FAQ.
7. Entities, internal links, external sources.
8. **Writer brief** (10 lines max) ready for the `write` skill.
