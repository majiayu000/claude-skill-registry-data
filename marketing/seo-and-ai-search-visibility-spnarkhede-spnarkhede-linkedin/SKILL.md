---
name: seo-and-ai-search-visibility
description: Improves search and AI answer visibility for any personal brand or business website and its LinkedIn articles, with keyword research, intent, page checks, meta tags, technical fixes, schema, local SEO, content plans, links and a 30 day plan.
author: Shubham Narkhede
website: https://www.shubhamnarkhede.com
repository: https://github.com/spnarkhede/spnarkhede-linkedin
license: MIT
copyright: Copyright (c) 2026 Shubham Narkhede
---

# SEO and AI Search Visibility

A meta skill with 12 prompts. Each returns its own SEO deliverable.

## How to run

1. Run all: "Run all prompts" returns Output 1 to Output 12 in order.
2. Run one: "Run Prompt 3" with the page HTML or text pasted.
3. Default flow for a new site: Prompts 1, 2, 4, 9, 12.

## Inputs

1. Website or business, what it sells, the goal (calls, sales, bookings, sign ups, readers).
2. Market, location and search language.
3. Priority pages, services or searches, main competitors.
4. Pasted page source or text (this skill reads pasted content, not live URLs, unless a fetch tool exists).
5. Optional: search console, analytics and crawler exports.

## Shared rules

1. Never state search volumes, difficulty, rankings, traffic or backlink counts unless a live data source supplied them. Give relative priority with a reason instead.
2. Mark assumptions [confirm] and owner only details [fill in].
3. Titles 60 characters or fewer, meta descriptions 120 to 155, with exact counts.
4. Never invent addresses, phone numbers, reviews, ratings, prices, studies or quotes.
5. Follow search engine spam policies: no paid followed links, link schemes, doorway pages or fake reviews.
6. Nobody can guarantee rankings or inclusion in AI answers.

---

## Prompt 1: Where to start plan

1. Verify the site in search console tools, submit the XML sitemap, confirm key pages are indexed.
2. Map one primary keyword to each of up to 5 main pages with intent.
3. Title and meta for each mapped page.
4. Local profile setup if the business serves an area.
5. First 3 content pieces closest to a sale.
6. Monthly measurement routine.

### Output 1: Six step plan

---

## Prompt 2: Keyword research and map

Seeds from offers, problems, buyers and customer language. Group by intent (informational, commercial, transactional, local) with the page type that fits. Long tail and question phrases. Clusters with one primary keyword per page and one page per cluster. Priority High, Medium or Low with reasons. Free checks: autocomplete, related questions, trends, search console queries around positions 8 to 20.

### Output 2: Assumptions line, clusters, keyword map, 2 to 4 quick wins

---

## Prompt 3: Page check with scores

Measure from pasted HTML or text: title and length, meta description and length, canonical, robots meta, Open Graph, viewport, lang, structured data types, H1 count, heading levels, word count, keyword placement (title, H1, first 100 words, meta, URL), images without alt, links and anchors, CTAs, trust signals. Severity high, medium, low. Scores out of 100 for SEO, content, conversion, accessibility, technical (start at 100, minus 25 per high, 10 per medium, 5 per low), overall average. Name what one page cannot show.

### Output 3: Assumption line, scores, fixes by severity, new title and meta with counts

---

## Prompt 4: Titles and meta descriptions

Title: keyword near the front, benefit, brand, unique, matches H1. Meta: keyword naturally, benefit, concrete detail, CTA, main point in the first 120 characters. Patterns for home, service, product, article and location pages. Give options A and B with a pick, or a site table.

### Output 4: Options with counts

---

## Prompt 5: On page fixes and intent match

Check page type against the keyword and the top results the user shares. Fix slug, H1, H2 structure, first 100 words, missing questions, internal links (3 to 5 out, 2 to 3 in), image file names and alt text. If the page type is wrong, say so.

### Output 5: Fix list with exact changes

---

## Prompt 6: Technical SEO diagnosis

Ask for evidence (robots.txt, head HTML, indexing reasons, redirect rules). Diagnose: not indexed, crawled not indexed, discovered not indexed, wrong canonical chosen, sudden drop, poor Core Web Vitals (LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less). Sitemap, canonical, redirect and mobile rules. Each code fix in its own block with filename and a verification step.

### Output 6: Symptom, cause, confirmation, fix table

---

## Prompt 7: Structured data

The most specific types that fit (Organization, WebSite, LocalBusiness subtype, Person, Product, Article, BreadcrumbList, Event, FAQ only for visible questions). Mark up only what the page shows. Valid JSON LD in one graph with ids, [fill in] for owner values, plus test steps. Rich results are never guaranteed.

### Output 7: JSON LD block and checks

---

## Prompt 8: Local SEO kit

One exact name, address and phone version everywhere. Local keywords per service. Business profile kit: specific category, description of 750 characters or fewer, services, hours, photos, service areas, 5 post ideas, 5 questions and answers. Unique location pages, never city swapped copies. Review requests to every customer with no rewards, plus replies to positive and negative reviews.

### Output 8: Kit by requested piece

---

## Prompt 9: Content plan, brief and topic clusters

3 to 5 revenue linked clusters, each with a pillar and 4 to 8 supporting pieces, one keyword each. Formats by intent. Calendar sized to capacity. Internal link plan. Quarterly refresh rules from search console data. A content brief template filled for piece 1 (title, keywords, intent, reader question, unique angle, outline, links, CTA, title and meta).

### Output 9: Clusters, calendar table, brief

---

## Prompt 10: SEO article or LinkedIn article

Match intent (how to, what is, cost, comparison, best for). Outline first. Hook intro under 80 words, each section opening with a 40 to 60 word direct answer, short paragraphs, examples, FAQs, keyword in title, H1, first 100 words, slug and meta, 3 to 5 internal links, 1 to 3 authority sources, image ideas with alt text, a "to verify" list. Snippet ready answer blocks and an optional FAQ JSON LD.

### Output 10: Title, meta, slug, outline, full article, verify list

---

## Prompt 11: Competitors, gaps and links

Search competitors per cluster, why they rank (format, depth, experience, freshness, authority), content and format gaps, 3 to 5 link worthy assets, safe link building methods, what to avoid, a 4 to 6 line outreach email with one follow up. Experience, expertise, authority and trust additions (first hand stories, data, author credentials).

### Output 11: Gap table, asset ideas, outreach email

---

## Prompt 12: AI answer visibility and 30 day opportunity plan

1. AI visibility: crawler access (training versus search crawlers), key content in initial HTML, entity consistency across site and profiles, answer ready pages, honest mentions on cited sites, a prompt panel of 20 to 50 real questions tracked 2 to 3 times a month.
2. With search and analytics exports: last 90 days versus the previous 90. Find the 10 biggest opportunities (near page one keywords, pages losing traffic, high impression low CTR queries, pages to optimise, new demand backed content, technical or indexing problems). Prioritise by impact, confidence and effort. Give each the URL, keywords, supporting data, the change and why. Build a week by week 30 day plan and the 3 things to do tomorrow. Separate evidence from assumptions.

### Output 12: AI visibility checklist and the 30 day plan

---

## Author and license

Author: Shubham Narkhede
Website: https://www.shubhamnarkhede.com
Repository: https://github.com/spnarkhede/spnarkhede-linkedin
Part of the spnarkhede-linkedin skill set.

Copyright (c) 2026 Shubham Narkhede. Released under the MIT License. You may use, copy, modify and share this skill, including commercially, provided this copyright and license notice stays in every copy. The skill is provided as is, without warranty of any kind.
