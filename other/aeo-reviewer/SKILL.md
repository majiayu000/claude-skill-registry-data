---
name: aeo-reviewer
version: 1.0.2
description: AEO and llms.txt audit of static and marketing sites on the built dist plus live probes - llms.txt and llms-full.txt spec checks, AI-crawler robots.txt policies (training vs search vs user fetch), raw-HTML extractability, entity and provenance signals, ranked report with sources. Propose-only. Use when asked to audit answer-engine optimization, AI visibility, AI-crawler access, or llms.txt readiness; not for classic SEO or copywriting.
---
# AEO Reviewer

Audits how answer engines, AI search indexers, and LLM retrieval agents read a site: the built output and the live host, never assumptions. Classic search, Open Graph, and sitemap hygiene live in [seo-reviewer](../seo-reviewer/SKILL.md); full app audits live in [app-reviewer](../app-reviewer/SKILL.md). Every rule carries its source in [RECIPES §2](RECIPES.md#2-the-checklist-and-its-sources); templates, bot tables, and the report format are in [RECIPES.md](RECIPES.md).

## 1. Ground rules

- **Propose, never edit.** Fixes are a separate task the user starts.
- **Separate specs from hype.** Google Search explicitly ignores `llms.txt` for ranking and AI Overviews; absence of `llms.txt` is a `gap` (optional), never a `defect`. Never promise AI citations, rankings, or traffic.
- **Audit the build, not the source.** Run the site's own build first and check it is not stale; a stale dist produces false findings.
- **Evidence for every finding**: script output, a `curl`, or `file:line`. A claim about what an agent fetches comes from the live host, never from reading source.
- **AI-crawler policy is an owner decision.** Blocking training bots (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`) while allowing search/retrieval bots (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) is valid; flag only broken rules, accidental blocks, or mismatches with stated policy.
- **A placeholder URL is a defect.** `example`, `.test`, `localhost` hosts in `llms.txt`, canonicals, or JSON-LD mislead agents if they ship.
- **Say what was not checked**, and why. An unrun check is not a pass.

## 2. What gets checked

Full table with sources in [RECIPES §2](RECIPES.md#2-the-checklist-and-its-sources). The groups:

1. **`llms.txt` and `llms-full.txt`** - Optional plain-text Markdown index at `/llms.txt` per llmstxt.org: **one** H1 (`# Name`), a blockquote summary (`> ...`), optional brief context, then H2 sections (`## Docs`) of - `[Title](URL)`: description bullets. Absolute URLs on the canonical host; no placeholder origins; no dead internal links or broken `.md` mirrors; keep `llms.txt` concise (warn over ~50 KB). Serve with `Content-Type: text/plain; charset=utf-8` (without `charset=utf-8`, browsers decode non-ASCII accents and dashes as Windows-1252 mojibake). An SPA fallback returning HTML with `200` for `/llms.txt` or `/llms-full.txt` is a **defect** - agents ingest HTML garbage instead of a 404 or Markdown.
2. **AI-crawler policy in `robots.txt`** - Separate **model training** (`GPTBot`, `ClaudeBot`), **control tokens** (`Google-Extended`, `Applebot-Extended` - control training/non-Search grounding, not Google AI Overviews or Siri/Spotlight search), **search indexing** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`), and **user-initiated fetch** (`ChatGPT-User`, `Claude-User`, `Perplexity-User`). Report each bot's effective rule (explicit vs inherited from `*`). Verify `User-agent:` exists (a bare Cloudflare Content Signals block omits crawl rules); note `Content-Signal` comments/directives as advisory.
3. **Raw-HTML extractability** - Many AI retrieval bots do not execute client-side JavaScript. Indexable pages must carry their core facts and answers in raw HTML (not an empty `<div id="root"></div>` shell). Check `<main>` / `<article>` semantics, a single `h1`, and clean heading hierarchy without skipped levels.
4. **Entity clarity and provenance** - Accurate JSON-LD matching visible content (`Organization`, `Person`, `SoftwareApplication`, `Product`, `Article`), with `sameAs` links to authoritative profiles where applicable, plus `author`, `datePublished`, and `dateModified` (and visible `<time datetime="...">`) on time-sensitive or editorial pages. Structured data is not a direct AI citation booster, only disambiguation.
5. **Freshness and markdown parity** - Where Markdown mirrors (`.md` or `/llms-full.txt`) exist, verify they resolve with `text/markdown` or `text/plain`, stay in sync with HTML pages, and do not expose private drafts, staging routes, or `noindex` pages.
6. **Live agent reachability** - Probe `/llms.txt`, `/llms-full.txt`, and `/robots.txt` at the origin root for status, `content-type` (verify `charset=utf-8` on `/llms.txt` whenever non-ASCII text is present), and non-HTML bodies; test a real 404; check WAF/CDN behavior against unauthenticated fetches where safe (note Cloudflare/bot-fight challenges if observed, never bypass them).

## 3. Procedure

1. Build the site with its own tooling and confirm the output is fresh.
2. Ask or inspect existing `robots.txt` / docs for the owner's AI-crawler policy (allow all, block training only, or block all). If unstated, report the effective policy neutrally without inventing a preference.
3. Run [scripts/audit_aeo.py](scripts/audit_aeo.py) on the built output directory (for subpath-hosted sites, pass `<dist>/<subpath>` and note that `robots.txt` and `llms.txt` live at the origin root). Exit 0 clean, 1 defects, 2 read error ([RECIPES §3](RECIPES.md#3-the-script)).
4. When a host exists, run the live probes ([RECIPES §4](RECIPES.md#4-live-probes)): status, `content-type`, and body check for `/llms.txt`, `/llms-full.txt`, `/robots.txt`, any linked `.md` mirrors, and a real 404.
5. Triage every flag against the build scripts and owner policy ([RECIPES §6](RECIPES.md#6-triage-before-reporting)).
6. Report per [RECIPES §1](RECIPES.md#1-report-format): verdict first, effective AI-crawler policy matrix, findings grouped by root cause (severity, evidence, effect, fix, effort), and what already works.

## 4. Out of scope

- **Classic SEO (titles, descriptions, canonicals, Open Graph, Twitter cards, sitemaps, `h1` run-ons, image alts)** -> [seo-reviewer](../seo-reviewer/SKILL.md).
- **Writing or rewriting page copy, FAQ copy, or `llms.txt` prose** - this skill audits structure and links; templates live in [RECIPES §5](RECIPES.md#5-templates).
- **Performance and Core Web Vitals** -> [performance-reviewer](../performance-reviewer/SKILL.md).
- **Full app audit** -> [app-reviewer](../app-reviewer/SKILL.md).
- **Framework-specific generation (Astro endpoints, Vite plugins, Hugo static)** -> the matching framework skill.
- **Guaranteed citations, prompt tracking, or off-site brand mentions** - not verifiable from the build or host.
