---
name: report
description: Client-ready SEO report for a website - traffic and Search Console summary, authority, top issues, opportunities and a 30-day action plan - as Markdown, and DOCX or PDF when file tools exist.
license: MIT
metadata:
  author: Wriai
  version: 0.2.0
---
<!-- shared: wriai-connection.md, output-formats.md -->

# SEO report

A report someone can send to a client or a manager. It combines what other SEO Turbo skills found with fresh data. Read `references/wriai-connection.md` and decide the tier.

## Step 0: inputs

Site, audience (client, manager, own team), language, period (default last 28 days), brand/agency name for the cover. Reuse results already in this conversation or in `seo-turbo-reports/` (audit, striking, refresh, backlinks) instead of re-running them; say which ones you reused and their dates.

## Step 1: collect data

**Wriai tier (free tools first):**
- `wriai_gsc_pages` (`sortBy: "clicks"`, `limit: 50`): total clicks and impressions of the listed pages, top pages, top queries, striking-distance queries.
- `wriai_domain_authority`, `wriai_domain_traffic`: authority and traffic estimate.
- `wriai_scan_content_decay`: decaying posts (needs the site ID from `wriai_list_sites`).
- `wriai_social_history` (optional): social posts in the period.
- Paid extras only on request, with the cost first: `wriai_audit_page` for key pages, `wriai_spam_score`.

**Free tier:** use pasted Search Console / Analytics exports and the `audit` skill's findings. Sections without data say "No data for this period" instead of numbers.

Totals from `wriai_gsc_pages` cover the pages it returned (up to its limit), not necessarily the whole site; label them "top N pages".

## Step 2: write the report

Sections (skip a section that has no data, do not pad):

1. **Cover:** site, period, prepared by, date.
2. **Executive summary (5 lines max):** where the site stands, the biggest win, the biggest risk, the top 3 actions.
3. **Search performance:** clicks, impressions, CTR, average position for the top pages `[GSC]`; top 10 pages; top 10 queries.
4. **Opportunities:** striking-distance queries (position 4-20) with the page and the suggested change.
5. **Content health:** decaying posts and refresh priorities.
6. **Technical and on-page:** top issues from the audit, with status (open / fixed).
7. **Authority:** DR, referring domains, backlinks, vs competitors if known.
8. **30-day action plan:** a table `Week | Action | Owner | Expected result`. Keep expected results qualitative; never promise rankings or traffic numbers.
9. **Appendix:** method and data sources, glossary (CTR, impressions, DR, striking distance) for non-SEO readers.

Every number carries its source mark (`[GSC]`, `[Wriai DR]`, `[user]`). No invented benchmarks ("the industry average CTR is…") unless sourced.

## Step 3: files

- Always: the full report in Markdown in the chat; Claude Code also saves `seo-turbo-reports/report-<domain>-<YYYY-MM-DD>.md`.
- DOCX or PDF: if the environment can create files (Claude.ai with code execution, or Claude Code with document tools such as python-docx, pandoc or a docx/pdf skill), produce one with a clean layout: cover page, headings, tables, page numbers. If not, say how to convert the Markdown (paste into Google Docs, or `pandoc report.md -o report.docx`).

## Output

1. The report.
2. A short note on what was reused vs freshly collected, and the credits used.
