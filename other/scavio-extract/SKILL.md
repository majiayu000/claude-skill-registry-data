---
name: scavio-extract
description: Use when the user pastes a link or asks to read, summarize, quote or convert a web page, list a site's pages, or read several pages or a whole docs site - returns public pages as clean Markdown, plain text or HTML through Scavio.
---

# Read web pages via Scavio

One URL in, the page's content out, as Markdown ready for the conversation. The same reader also lists a site's pages, reads a list of URLs and follows a site's links.

## When to use

- Read, summarize or quote a specific web page
- Turn a page into Markdown or plain text for a prompt or a notes file
- Read an article, docs page, changelog, pricing page or blog post the user links
- List the pages of a site, then read the relevant ones
- Read a set of URLs, or a whole docs section, in one job

This is usually the right first tool when a user pastes a link and asks about it. For a platform that has its own skill (Amazon, Walmart, Google Maps, YouTube, Zillow and so on), use that skill's tools instead.

## Tools

| Tool | What it does |
|---|---|
| `extract_url` | Reads one URL: `{ url, format, mode, content, content_length }` |
| `map_website` | Lists a site's page URLs from its sitemaps and start page, optionally filtered by keyword or path |
| `batch_extract` | Reads a list of URLs as one job; `get_batch_status` pages through results, `cancel_batch` stops it |
| `crawl_website` | Follows links within one site from a start URL; `get_crawl_status` pages through results, `cancel_crawl` stops it |
| `screenshot_url` | Captures one page as an image |

## extract_url inputs

| Parameter | Default | What it does |
|---|---|---|
| `url` | required | The page to read. http(s) only; a bare host is upgraded to https. |
| `format` | `markdown` | `markdown` (main content, without navigation), `text` (the same, flattened), or `html` (the raw page, for parsing) |
| `mode` | `normal` | `normal`, or `advanced` to run the page's JavaScript first, for pages that build their content in the browser |

## Workflow

1. Call `extract_url` with the URL and `format: "markdown"`.
2. A very short `content` on a successful read usually means the page builds itself with JavaScript: read it once more with `mode: "advanced"` and tell the user you did.
3. Show the content, or a faithful summary if it is long (say that it is a summary), and keep the source URL with it.
4. For a whole site: `map_website` first, pick the pages that matter, then `batch_extract` them. Use `crawl_website` when the user wants everything under a section.

## Notes

- Reads public pages only, and respects robots.txt. It does not sign in, submit forms or get past a paywall.
- If the site refuses the request, for example with an access-denied or sign-in page, it has declined to serve the page. Tell the user and stop. Do not try to read it another way.
- Do not repeat a failed read more than once; failures are usually deterministic.
- Never invent page content. If the read comes back empty, say the page could not be read rather than guessing what it says.
- Use `markdown` or `text` for anything going into the conversation. `html` is for parsing and uses far more context.
- Private, local-network and loopback addresses are rejected.
