---
name: bizpeel-competitive-landscape
description: Map who wins search in a market (the leading sites by type, the content that works for them, the keywords each covers, their link strength) and the openings left, using live data from BizPeel (keyword demand, search competitors across a query set, live search results, site sizes, rankings and backlinks). Use when the user asks who leads a market in search, what content wins in a category, or where the gaps are for a site entering it, as well as 竞争格局, 赛道分析 and 头部玩家.
metadata:
  version: 1.0.3
  bizpeel-capabilities: keyword-suggestions, keyword-ideas, keyword-overview, serp-competitors, google-serp, domain-rank-overview, ranked-keywords, backlinks-summary, referring-domains
---

# Competitive landscape

Answer: who is winning search in this market, what content is working for them, and where are the openings? This is a market-level view across several sites. For a deep look at one named competitor, use a competitor analysis instead.

Read `references/bizpeel-rules.md` before anything else and follow it: connect to BizPeel, check the account, price the work, and never invent data.

## What you need from the user

- **The market**: a topic, a category, a few seed keywords, or the user's site.
- **The user's site and what it offers**, if there is one. If the user has not said, read the homepage, write one sentence for what the business does and what it wants from search, and confirm both in a single message. Do not run a long interview.
- **Known competitors**, if the user has any in mind; otherwise you will find them.
- **Market**: country and language. Use the United States and English unless the user says otherwise or the site plainly serves another market.

## Plan and price the work

Before the first paid call, price the run at once with `estimate_capabilities`:

- `keyword-suggestions` for three or four seeds covering the market's main jobs (`limit: 75`, `variants: exclude`); price one `keyword-ideas`, and run it only when the suggestions leave one of those jobs without queries;
- `keyword-overview` for the core set and the page queries together, up to 700 keywords per call: each call has a fixed fee plus a little per keyword returned, so fill every call; price one stand-in call per 700 pages in the sitemap;
- `serp-competitors` for the core query set (about thirty keywords, `limit: 50` domains, so sub-theme leaders and business competitors still show) and the gap set (every page query with demand, 100 keywords per call, `limit: 30` domains);
- at most twenty `google-serp` checks with `reads: 3`: ten representative core queries and ten gap queries; queries with demand but no rankings data take places among the ten gap checks;
- `domain-rank-overview` for the three to five strongest recurring domains and the user's site;
- `ranked-keywords` (`limit: 100`) for the same sites;
- `backlinks-summary` and `referring-domains` (`limit: 100`, `sort: backlinks`) for the two leading direct competitors and the user's site.

Which keywords and sites you will use is not known yet. Price with stand-ins: the seed phrases for each `google-serp` check, the user's site (or a likely leader) for each site call, and about thirty likely queries for `serp-competitors` and `keyword-overview`. The price of these calls does not depend on which keywords or sites they are. One estimate takes up to 50 calls: price a larger plan in two estimates and add them up.

Tell the user the expected cost and the most it will hold, then start. If it does not fit the balance or today's spending cap, do what the tool's `next` says and do not start. If a paid call is refused partway because the balance or today's spending cap has run out, make no more paid calls: tell the user what is done, what is still missing and the amount the refusal names, and carry on from there once they top up; do not start over.

## The data

- `keyword-suggestions`: searches containing a seed, with volume, difficulty, intent, CPC and year-on-year trend; it does not return the seed itself. `keyword-ideas`: the same topic area without the seed phrase; it drifts off-topic easily, so run it only for a main job the suggestions left without queries.
- `keyword-overview`: volume, difficulty, intent and trend for a fixed list: the core query set once chosen (with core terms discovery missed, such as the bare product category), and the long-tail queries of the gap check.
- `serp-competitors`: across a query set, which domains show up, with visibility, average and median position, how many of the queries each covers and its position on each (`keywords_positions`). This is the main evidence of who wins: count, for each domain, on how many queries it holds a top-3 spot. It lists as many domains as `limit` asks, ranked by how many queries they cover, so a small site that is #1 on one niche query can be missing: for niche queries, the live results decide who ranks. Its positions carry no date; say "rankings data" when you quote them. A query no domain has data for is said in the result: it is not proof nobody ranks, so check it live when it has demand, or say it was not checked.
- `google-serp`: what page one looks like today. Use `reads: 3`: `seen_in` says in how many of three reads a result showed, and `organic_position` is its best organic place. Summarise page one from the results seen in at least two reads; quote a result seen in one read only as a hint, and leave out pages in another language or off-topic. Note the kinds of pages that rank (tool, product page, list article, forum thread, video, help page), the SERP features (AI Overview, video, forum modules), and report AI Overview citations apart from organic positions. When the rankings data and the live results disagree, say so and do not draw a conclusion from either.
- `domain-rank-overview`: estimated organic traffic and keyword counts for a site. For a domain much larger than its product in this market (a large software company's domain, for one of its many products), say that the figure covers the whole domain.
- `ranked-keywords`: what each leader ranks for, highest traffic first, with URL, position, volume, difficulty, intent and observation date (`observed_at`). For a product that is one folder of a larger site, pass `folder` (such as `/sheets/`) for its own size. Set aside each site's brand terms yourself. For the user's site it also says where its pages already rank: check it before calling a theme a gap or advising to change a page.
- `backlinks-summary` and `referring-domains`: link strength, when authority looks like the reason a leader wins head terms. Compare referring domains rather than raw backlink counts, and look at what kind of sites link to the user.
- Search Console: if the user's site is in the comparison and you have access to its Search Console in this environment, use it as the user's real baseline instead of estimates. Missing access is a coverage gap, not a blocker.
- Web reading: the user's sitemap (which pages it already has for each theme), one of the user's product pages for each theme you will advise on, and the leaders' page structure when a pattern claim needs it.

## Workflow

1. **Define the market query set.** From the user's keywords, or from discovery on the seeds: about thirty core queries of mixed intent (category and tool terms, comparison and "best" queries, how-to queries), with their numbers from `keyword-overview`. Close variants share one volume: pick one of them. Keep core queries at 100 or more monthly searches; for each comparison job use the wording with the most searches. For each competitor brand that discovery pairs with the category (`<brand> invoicing software`), add the one with the most searches to the core set as a comparison query (`<brand> alternative` alone often has a small part of those searches), and check the two largest live among the ten core checks, each for a different competitor.
2. **Find who wins**: `serp-competitors` on the core set. Count each domain's top-3 and top-10 spots.
3. **Look at page one**: `google-serp` for ten representative core queries.
4. **Group the recurring domains by type**: direct product competitors, adjacent products, publishers and list sites, communities and forums, video, documentation and help. A publisher is not a product competitor; it can be a placement target. The leaders are the direct competitors that hold the most top-3 spots; name them, as the gap check uses them. Count one company's subdomains together (the www, app and help subdomains of one company count as one). An adjacent product with many top-3 spots (a general office or design suite in a specialist tool market) is named apart from the leaders. A direct competitor that holds the most top-3 spots within one platform or sub-theme (one operating system's version of the job, for example) is a leader there. Also name the business competitors the user's own comparison and alternatives pages are about: mark them in the table even when search shows little of them, and when `serp-competitors` cut them off, say so ("cut off from the results, not absent") and size the closest one or two with `domain-rank-overview`.
5. **Size the leaders**: `domain-rank-overview` for the three to five strongest direct competitors (picked by top-3 spots, then any with few top-3 spots but high estimated traffic in `serp-competitors`) and the user's site, and `ranked-keywords` for the named leaders and the user's site. For a product sized with `folder`, give the estimated traffic of its top 100 keywords as a lower bound. For the user's site, add up estimated traffic by page and note the two or three pages that carry most of it: "strongest" in the report means by traffic.
6. **Authority**: `backlinks-summary` and `referring-domains` for the two leading direct competitors and the user's site, when head terms look out of reach. Say how concentrated each profile is, from `referring-domains` sorted by backlinks: the share of backlinks from the top one or two referring domains, counting one site's mirrors or sister domains together (a site's own short-link domain, one directory or a set of mirror domains can make up most of it).
7. **Check for gaps**, from the user's own pages:
   - From the sitemap, write one query for every page that serves the market, worded as the page's own job (for a converter, the direction it converts: `csv to json`, not `json to csv`). Where discovery or the core set has the same job worded with more searches (`invoice template for contractors` for a page called "contractor invoice"), use that wording.
   - The core queries count too: a core query where none of the named leaders is in the top 3 is judged like a page query.
   - Get their numbers with `keyword-overview`, 700 per call, pages for the most common jobs first. Stop when a call returns fewer than 20 queries with 100 or more searches, or fewer than a tenth of what the first call returned, and write the rest as one line: "N page queries not checked (mostly …)". Run `serp-competitors` on every page query with 100 or more searches, 100 per call. A page query that shares its volume with another (two spellings of one word) is counted once, under the spelling with rankings data, and not checked live.
   - A theme is a gap when none of the named leaders is in its top 3, even when forums or list articles hold it (then the play is getting listed in them). A theme where any leader is in the top 3 is the leaders' ground, however large.
   - Split the gaps into winnable and hard. A gap is hard when its top 3 is held by an official help page (an operating system's or platform's own support pages) or a giant general tool (a general office or design suite), whatever its difficulty, or when it is a large term (difficulty 50 or more) held by another direct competitor or an adjacent product. Specialist suites from a neighbouring category (accounting suites in an invoicing market) count as adjacent products: a gap whose top 3 holds one, in the rankings data or in two or more live reads, is hard.
   - A query with 100 or more searches and no rankings data is checked live or marked "not checked"; it never goes to the no-demand list. When page one of a live check is only social posts or video, try the query worded another way once.
   - Keep the small gaps: themes under a few hundred searches with difficulty under 15 are cheap to win; list them together in one row rather than drop them.
   - Check the most promising ten gaps live, by demand, and mark the rest "not checked". Send these live checks as soon as the gap `serp-competitors` returns, and do steps 5 and 6 while they run. Look up the user's own position on them in its rankings: a page already in the top 3 is something to protect, not a gap to take. Write the user's position from the live results when you have them ("not in the top ten in any of 3 reads"), else from the rankings with "rankings data".
   - Propose a new page only for a gap no existing page serves, after checking the sitemap.
   - A competitor's brand query whose top 3 holds its own site is that competitor's ground. When two or more live reads show reviews, safety questions, forums or alternatives lists there, say so in Why they win, with its searches: it is a placement and content angle for the user's comparison pages, not a gap to build a page for. Name the user's own page about that competitor, from the sitemap, with its current position.
8. **Synthesize the patterns**: content types, themes, page-one formats, authority, and the angles left underserved. Add up each leader's estimated traffic by page type (tool pages, blog, templates and resources) and say what share comes from content beyond the product, with example keywords.
9. **Where the data conflicts** (rankings data against live results on a large term), say where, use Search Console if you have it, put a recheck in the next steps, and still give the low-risk actions that do not depend on which is right, such as internal links to the page.

With a small query set, call the read directional.

## The report

Write it in Markdown and title it with the market or category. Keep the report under about 3,500 words: close variants, queries not checked and any table past its first 30 rows go in one line each. Sections, in this order:

1. **The market read**: a few bullets naming the leaders (with how many core queries each holds in the top 3), the biggest barrier, the most winnable area, and where the user stands, including the pages that carry most of its traffic and their share. Give the page carrying most of the user's traffic a protecting action (internal links from related pages), even when other moves come first.
2. **Who is winning**: a table of domain, type, organic footprint (with "N top-3 / M top-10" of the core queries for every product row), winning themes and its gap. Label each domain's type. Give every direct competitor with a top-10 spot on two or more core queries a row, with "not measured" when you did not size it, and note when an AI Overview names it. Group the app stores, the forums and video sites, and the list publishers and download directories that recur in the top 3 into one row per type, marked as placement targets, and include the user's site as a row. Write "not measured" where you did not size a domain.
3. **Why they win**: one pattern per subsection, each with the evidence, the fix (what the user should do instead) and the expected effect.
4. **Gaps and openings**: two tables, winnable gaps first, then hard gaps, each with theme, monthly searches, difficulty, who ranks now and the user's page for it (with its current position, if it has one). When advising a change to a product page, name the search wording that matches what the product does uniquely, and check it twice: against the titles of the pages that rank for that query in the live check (wording page one already leads with is not unique: say so and pick another), and against the user's own page or homepage (name only what the page or app says it does; otherwise write "check the app does this first"). Write who ranks now like "Acme #1 (rankings data); live: small invoicing apps, each in 1 of 3 reads". Then a bar chart of the winnable gaps' demand drawn with text bars in a code block, with the numbers next to the bars; when values differ a hundredfold, give every row at least one character so none disappears. After it:
   - the leaders' ground: a table of the 30 largest themes a leader holds in the top 3 (monthly searches, difficulty, who holds the top 3), sorted by searches; then one line giving how many more themes a leader holds and their range of monthly searches; a theme not in the gap tables is not a gap;
   - the large terms out of reach for now (held by another competitor or an adjacent product), one line each;
   - the user's distinctive tool and feature pages with under 100 monthly searches, in one line, so they are not taken for openings; blog posts only as a count.
5. **What to do next**: an ordered list. Each step names the query to watch, the position to reach and when to check again. Before advising to change a page that already ranks, give its current position, so the change does not cost it. End with the next workflow to run (a competitor analysis of the leader, keyword clustering of the gap themes, or a content brief).
6. **How this report was made**: made with the Competitive Landscape skill on BizPeel data; the query sets used, which capabilities reported what, which pages you read, the limits (estimates, ranking dates, unstable live results, a domain overview covering more than the product), whether the read is directional, and what the run cost. If a call failed or timed out, say which part has no data.

## Rules

- Distinguish search competitors from business competitors, and label each domain's type.
- Traffic figures are estimates: do not state them as exact.
- Ranking positions come with their date or with how many live reads showed them. One dated observation is not "stable".
- Never fill in a number the data did not return. Write `unknown`.
- Close variants share one volume: do not add them up. When two capabilities give one keyword different volumes, use `keyword-overview`'s throughout.
- Brand terms include split and misspelled forms of a name (note ion for Notion), not a category word that happens to contain part of one.
