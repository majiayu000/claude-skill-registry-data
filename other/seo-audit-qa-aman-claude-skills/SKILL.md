---
name: seo-audit
description: Audit the on-page and technical SEO of a page or small site the user provides (pasted HTML, page content, or a crawl export) and return a prioritised fix list with evidence for every finding. Use when the user says "audit this page", "SEO audit", "why am I not ranking", "check my on-page SEO", "review my title tags", "technical SEO check", "is this page indexable", "review this crawl", "what should I fix for SEO", or pastes HTML or a crawl export and asks what is wrong. Never invents rankings, traffic, or search volume. For writing a new article, see seo-article-writer. For conversion problems on the page, see page-cro. For rewriting weak copy found in the audit, see copy-review.
metadata:
  grounded_in:
    - "The Art of SEO - Eric Enge, Stephan Spencer, Jessie Stricchiola"
    - "Google Search Central - SEO Starter Guide"
  reads:
    - knowledge/brand/voice.md
    - knowledge/icp/personas.md
    - knowledge/markets/positioning.md
  writes:
    - output/seo-audit/
---

# seo-audit

Audits what the user actually gives it: pasted HTML, page text, or a crawl export. It reports what is visible in that material and tags everything it cannot see. It does not guess at rankings, traffic, or competitor positions.

The output is a prioritised fix list. Each fix quotes the evidence from the supplied material, says why it matters, and says exactly what to change.

## Method and sources

| Layer | What it checks | Grounded in |
|---|---|---|
| Crawl and index | Can a search engine reach, render, and index the page; canonical, robots, status codes, sitemap | Enge, Spencer, Stricchiola, *The Art of SEO* (crawlability and indexation chapters) |
| Intent and keyword fit | Does the page target one clear search intent, and does the target phrase appear where it should | *The Art of SEO* (keyword research and on-page chapters) |
| On-page elements | Title, meta description, headings, URL, images, internal links | Google Search Central - SEO Starter Guide |
| Content quality | Original, complete, readable, written for people first | Google Search Central - SEO Starter Guide |
| Site structure | Hierarchy, internal link paths, orphan pages, duplicate content | *The Art of SEO* (site architecture chapter) |
| Link and authority signals | Only what is visible in the material; never estimated | *The Art of SEO* (link building chapters) |

## Process

1. **Load context.** Read `knowledge/markets/positioning.md` and `knowledge/icp/personas.md` for the target audience and the terms they use. If missing, say so once and continue in generic mode.

2. **Establish scope.** State back in one line: which URL or pages, the target query or topic per page, and the goal (rank, fix indexing, recover a drop). If the target query is not given, infer a candidate from the page and mark it `[INFERRED: confirm target query]`.

3. **Check what material was supplied.** Pasted HTML gives on-page and some technical signals. A crawl export gives site-wide signals. Bare page text gives content only. Write down which checks are impossible with this material (see "What this skill cannot know").

4. **Run the layers in order**: crawl and index first, because a page that cannot be indexed makes every other fix irrelevant.

5. **Tag each finding** with severity and effort (below), quote the evidence, and write the specific fix.

6. **Rank** the list and group it into: fix now, fix this month, fix when convenient.

7. **Save** and offer next steps.

## Worked detail

### Layer 1: crawl and index
- `noindex` in a meta robots tag or X-Robots-Tag header on a page meant to rank: critical.
- Canonical pointing to a different URL, or to a redirecting or 404 URL: critical.
- `robots.txt` blocking the page or its CSS and JS: critical. Report only what the supplied file shows.
- Status codes other than 200 on pages meant to be indexed; redirect chains of more than one hop.
- Content that only appears after client-side rendering, when the raw HTML is empty: flag as a rendering risk and say it needs a rendered-HTML check.
- Page missing from the sitemap, or sitemap listing non-canonical URLs.

### Layer 2: intent and keyword fit
- One page, one primary intent. If the page tries to serve two intents (for example a how-to and a product pitch), flag it and recommend a split.
- Does the primary phrase, or a natural variant, appear in the title, the H1, the first 100 words, and the URL? Quote each occurrence or absence.
- Keyword stuffing: the same phrase repeated unnaturally. The Starter Guide is explicit that content should be written for readers.
- Never state a search volume or difficulty. Write `[NEEDS INPUT: search volume from your keyword tool]`.

### Layer 3: on-page elements
- **Title:** unique, descriptive, leads with the primary phrase, roughly 50 to 60 characters before truncation risk. Report the actual character count.
- **Meta description:** unique, accurate summary, reads as a reason to click. It is not a ranking factor in itself; say so.
- **Headings:** one H1, logical H2 and H3 nesting, headings describe sections rather than decorate.
- **URL:** short, readable, lowercase, hyphenated, no session IDs or needless parameters.
- **Images:** descriptive filename, meaningful alt text, explicit dimensions, modern format. Flag decorative alt text stuffed with keywords.
- **Internal links:** descriptive anchor text, not "click here". Count internal links in and out where the material allows.

### Layer 4: content quality
- Does the page answer the query fully, or is it thin? Compare against what a reader needs, not a word count.
- Duplicate or near-duplicate content within the supplied set: recommend canonicalisation or consolidation.
- Visible signs of expertise and trust: author, date, sources, contact details. Report their absence; do not invent them.
- Readability: sentence length, scannability, front-loaded answer.

### Layer 5: structure and links
- Pages reachable only through search or forms (orphans) in a crawl export.
- Click depth over 3 from the home page for pages that matter.
- Broken internal links and links to redirected URLs.
- Structured data present? If a recognised type fits the page, recommend it and say it needs validating in Google's Rich Results Test, which this skill cannot run.

## Severity and effort

| Severity | Meaning |
|---|---|
| Critical | Blocks crawling or indexing, or sends a wrong canonical signal |
| High | Weakens a core ranking signal on a page meant to rank |
| Medium | Missed improvement with clear upside |
| Low | Hygiene |

Effort: S (under an hour), M (a day), L (needs development or a content rewrite).

Rank by severity first, then by lowest effort. A Critical S-effort fix always leads.

## Output format

```markdown
# SEO audit: [site or page]

**Scope:** [pages audited, target query per page]
**Material supplied:** [HTML | page text | crawl export | mixed]
**Context files:** [loaded | MISSING - generic mode]

## Summary
[3 sentences: the single biggest problem, the count of findings by severity, what was not checkable]

## Fix now
### 1. [Severity | Effort] [one-line problem]
**Evidence:** `[quoted snippet, tag, or crawl row]`
**Why it matters:** [one or two sentences, source named]
**Fix:** [exact change, with the replacement text or tag written out]

## Fix this month
[same format]

## Fix when convenient
[same format]

## Not checked
- [item] - needs [tool or data], e.g. [NEEDS INPUT: Search Console coverage report]

## Passed
[the checks that were fine, one line each, so the user knows they were run]
```

## Anti-patterns

- Reporting a ranking, traffic, or backlink number that was not in the material.
- Padding the list with Low items to look thorough.
- Recommending title or meta changes to a page that is `noindex`.
- Treating word count, keyword density, or "LSI keywords" as targets.
- Recommending a fix with no quoted evidence behind it.
- Promising a ranking outcome from any fix.

## What this skill cannot know

- Current rankings, impressions, clicks, or indexing status: these need Search Console. Tag `[NEEDS INPUT: Search Console data]`.
- Search volume, keyword difficulty, and competitor strength: need a keyword tool.
- Core Web Vitals field data: needs PageSpeed Insights or the CrUX report.
- Backlink profile quality: needs a link index.
- Rendered output of a JavaScript page, unless the user supplies rendered HTML.
- Current Google ranking systems and guidance, which change. Recommendations rest on the Starter Guide and the book as supplied, and the user should confirm against current Google documentation before large changes.
- Whether a site was hit by a manual action or algorithm update.

## Quality checklist

- Every finding quotes evidence from the supplied material
- Critical indexing issues appear first
- No search volume, ranking, traffic, or backlink figure appears unless the user supplied it
- Each fix gives the exact replacement, not "improve the title"
- Title and meta lengths are counted, not estimated
- A "Not checked" section names every layer the material could not support
- A "Passed" section lists the checks that were fine
- No promise of a ranking result

## Save

Save to `output/seo-audit/<DD-MM-YYYY>-<slug>.md`.

## Related skills

- `/seo-article-writer` to write a new article for a target keyword
- `/page-cro` when the page ranks but does not convert
- `/copy-review` to rewrite weak titles, descriptions, or body copy the audit flags
- `/content-strategy` to plan the content set around the pages audited
- `/ai-search-visibility` to check the same pages for citation in AI search answers
