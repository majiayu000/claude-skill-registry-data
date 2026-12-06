---
name: audit
description: SEO audit of a website or a single page with a prioritized fix list. Checks indexing, on-page, schema, speed, AI-search readiness; uses Search Console and authority data when Wriai is connected.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md, credit-costs.md -->

# SEO audit

Input: a domain or a URL. A domain means a site audit; a URL with a path means a page audit unless the user says otherwise.

Read `references/wriai-connection.md` and decide the tier. Output follows `references/output-formats.md`.

## Budget

- Free tier: read at most ~15 pages (homepage, robots.txt, sitemap, 8-12 key pages).
- Wriai tier: estimate before running. Typical site audit: `wriai_audit_page` × 5 pages (500 each) + `wriai_spam_score` (3,000) = about 5,500 credits, so ask first. Free Wriai tools (`wriai_gsc_pages`, `wriai_domain_authority`, `wriai_domain_traffic`) need no confirmation.

## Step 1: crawl the basics (both tiers)

Web fetch tools usually convert pages to Markdown and drop the `<head>` (title tag, meta description, canonical, robots meta, JSON-LD). To check those, read the raw HTML: in Claude Code run `curl -sL -A "Mozilla/5.0" <url>` (ask for Bash permission if needed); otherwise use any tool that returns raw HTML. If raw HTML cannot be read, mark head checks `not verified` instead of guessing.

1. Fetch `/robots.txt`: blocked paths, sitemap lines, rules for AI crawlers (GPTBot, ClaudeBot, PerplexityBot, Google-Extended).
2. Fetch the sitemap (from robots.txt or `/sitemap.xml`, `/sitemap_index.xml`): count URLs, check `lastmod`, spot non-200 or redirected URLs in a sample.
3. Fetch the homepage and pick key pages: main categories/services, 3-5 top articles, contact/about.
4. Fetch `/llms.txt` (optional file for AI agents): present or not.

## Step 2: data (Wriai tier)

Run in this order and stop early if the user only wanted a quick audit:

| Tool | Why |
|---|---|
| `wriai_gsc_pages` with `sortBy: "clicks"` then `"striking"` | Real traffic per page, and pages with keywords at position 4-20 (fastest wins). If `gscConnected` is false, tell the user to connect Search Console in Wriai. |
| `wriai_domain_authority`, `wriai_domain_traffic` | Authority and traffic context |
| `wriai_audit_page` (`includePageSpeed: true` for the homepage only) | Measured on-page and Core Web Vitals for the 3-5 most important pages |
| `wriai_spam_score` (optional, 3,000) | Only if links look unnatural or the user asked about backlinks |

## Step 3: checks

Check every key page and record issues. Use the priority labels from `references/output-formats.md`.

**Indexing:** status code, `noindex` (meta and `X-Robots-Tag`), canonical (self, other page, other domain), robots.txt blocks, page in sitemap, redirect chains, mixed `http`/`https` or `www` versions.

**On-page:** one `<title>` (about 50-60 characters, keyword near the start, unique), meta description (about 140-160 characters, unique), one H1 matching intent, logical H2/H3, internal links in and out, image `alt` text, thin content (under ~300 words on pages meant to rank), duplicate titles across pages.

**Structured data:** JSON-LD present, types fit the page (Organization, WebSite, Article/BlogPosting, Product, FAQPage, BreadcrumbList, LocalBusiness), required fields present, no data that is not visible on the page.

**Speed and mobile:** viewport tag, very large images, render-blocking scripts in `<head>`. With Wriai PageSpeed data, report LCP, INP, CLS with their pass/fail thresholds (LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1).

**AI search readiness:** AI crawlers not blocked (unless the user wants that), clear answer in the first paragraph of key pages, author and date shown, `llms.txt` (nice to have, not a ranking factor), facts that are easy to quote.

**Trust (E-E-A-T):** about page, contact details, author names on articles, policies for commercial sites.

## Step 4: report

1. Summary block with an overall health score out of 100 (explain the deductions in one line; it is a judgement, mark it `[estimate]`).
2. Issues table sorted Critical → High → Medium → Quick win, with `How to verify` for each fix.
3. Wriai tier: a "Striking distance" table from `wriai_gsc_pages` (page, query, position, impressions) and a one-line suggestion each; suggest the `striking` skill if available.
4. What is working well (3-5 lines). Not only problems.
5. Next steps: up to 3, each naming the skill to use (`keywords`, `write`, `publish`).

Free tier: end with the setup hint from `references/wriai-connection.md`, phrased around what was estimated in this audit (traffic, positions, authority).
