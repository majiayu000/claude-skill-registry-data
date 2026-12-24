---
name: seo-reviewer
version: 1.0.1
description: SEO audit of static and marketing sites on the built dist - title and description, canonical, Open Graph and Twitter cards, structured data, robots.txt, sitemap, h1 text and image alts, live probes, ranked report with sources. Propose-only. Use when asked to audit a site's SEO, search visibility or social preview; not for copywriting or off-page work.
---
# SEO Reviewer

Audits what crawlers and link unfurlers actually see: the built output, not the source, and the live host when one exists. The broad discoverability pass inside a full app review lives in [app-reviewer §9](../app-reviewer/SKILL.md); this skill is the deep procedure, the script and the report. Every rule below carries its source in [RECIPES §2](RECIPES.md#2-the-checklist-and-its-sources); the report format is [RECIPES §1](RECIPES.md#1-report-format).

## 1. Ground rules

- **Propose, never edit.** Fixes are a separate task the user starts.
- **Audit the build, not the source.** Run the site's own build first and check it is not stale (`git log` since the last build, or compare hashes); a stale dist produces false findings.
- **Evidence for every finding**: script output, a `curl`, or `file:line`. A claim about what renders comes from the live host or a browser, never from reading source.
- **Character windows are pixel proxies.** Google documents no length limit for title or description, only truncation to width. Treat ~60/~160 chars as warnings to verify in a SERP preview, never as hard defects.
- **A placeholder URL is a defect.** `example`, `.test`, `localhost` hosts in canonical, `og:url` or `og:image` tell crawlers the wrong origin if they ever ship.
- **Check the code before reporting a gap.** A missing sitemap or canonical may be generated at deploy time (a `SITE_URL`-gated prerender, for example); read the build script first.
- **Say what was not checked**, and why. An unrun check is not a pass.

## 2. What gets checked

Full table with sources in [RECIPES §2](RECIPES.md#2-the-checklist-and-its-sources). The groups:

1. **Head metadata** - `lang`, charset, viewport, one unique descriptive `<title>`, a meta description that describes the page. Google rewrites titles and snippets it considers weak, regardless of length.
2. **Canonical and identity** - self-referencing, absolute, exactly one per indexable page; `canonical` == `og:url` == the sitemap URL for the same page; no canonical on `noindex` pages.
3. **Open Graph and Twitter** - the four required properties (`og:title`, `og:type`, `og:image`, `og:url`); `og:image:alt` when `og:image` is set; `og:image:width`/`height` are meaningless without `og:image`; a `twitter:card`.
4. **Structured data** - a type that fits the page, all required properties for that type, markup in agreement with visible content. Missing structured data is a gap, not an error: it only costs rich-result eligibility.
5. **robots.txt and sitemap** - robots served 200 as text (a 5xx pauses crawling of the whole site; a 404 is treated as allow-all, but publish one anyway); allow by default; a `Sitemap:` line; an SPA fallback returning HTML for `/robots.txt` shadows the real file, so check it live. The sitemap lists canonical, indexable URLs only - never `noindex`, redirect or 404 URLs; 50,000 URLs and 50MB uncompressed per file, beyond that a sitemap index.
6. **Content and rendering** - exactly one `h1` whose extracted text reads as spaced words (joined spans produce run-ons like "Say whatyou lifted." that screen readers and text-only crawlers see); `alt` on every `img` (empty alt for decoration is fine - flag missing, not empty); pages meant to be indexed carry their content in the raw HTML, not only after client JavaScript; real 404 status for missing pages (live).
7. **Optional and emerging** - `llms.txt`: about 9% of the top 10k sites published one as of late 2026; its absence is not a defect. AI-crawler access is an owner decision, recorded explicitly in robots.txt, not an audit finding.

## 3. Procedure

1. Build the site with its own tooling and confirm the output is fresh.
2. Run [scripts/audit_seo.py](scripts/audit_seo.py) on the output directory; it prints JSON (head metadata, og/twitter set, JSON-LD types, h1 text, alts, robots/sitemap state) and a `flags` list, defects first. Exit 0 clean, 1 defects, 2 read error ([RECIPES §3](RECIPES.md#3-the-script)).
3. When a host exists, run the live probes ([RECIPES §4](RECIPES.md#4-live-probes)): status and content type of `/robots.txt`, the `og:image` resolving, a real 404, and what the live head actually serves.
4. Triage every flag against the code before reporting it ([RECIPES §6](RECIPES.md#6-triage-before-reporting)).
5. Report per [RECIPES §1](RECIPES.md#1-report-format): verdict first, findings grouped by root cause, severity, evidence, effect, fix, effort - and what already works.

## 4. Out of scope

- **Copywriting, keyword strategy, meta text authoring** - the owner decides the words; this skill audits structure and flags what is missing or wrong.
- **Backlinks and off-page signals** - not measurable from the site.
- **Performance and Core Web Vitals** → [performance-reviewer](../performance-reviewer/SKILL.md) and [app-reviewer §8](../app-reviewer/SKILL.md).
- **Full app audit of which SEO is one area** → [app-reviewer](../app-reviewer/SKILL.md).
- **Framework boilerplate** (Hugo, Next, Astro SEO plugins and components) → the matching framework skill.
