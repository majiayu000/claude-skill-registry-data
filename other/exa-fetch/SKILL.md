---
name: exa-fetch
description: Read a webpage's full content using Exa. Gets clean markdown text from any URL. Use when you have a specific URL and need its contents. Supports batching multiple URLs. Use exa-web-search instead when you need to find pages first.
---

# Fetch URL (Exa)

Extract content from: what the user's request names

## Tool

Use `get_contents` (through `RunAppAction`) to get the full text of a webpage.

## When to Use

- You have a specific URL and need its contents
- Reading documentation pages, blog posts, or articles
- Extracting data from a known webpage
- Following up on a search result to get full content

Trigger phrases: "read this page", "fetch this URL", "extract content from", "get the page at", "what does this link say", or when a user shares a URL.

Use `search` instead when you don't have a URL and need to find pages first.

## How to Fetch

`get_contents` accepts:
- `urls` (array of strings, required) — the URLs to extract content from
- `maxCharacters` (number, optional) — max characters to return per page (default: 3000)

### Character Limits

- Quick summary → `maxCharacters: 1000-2000`
- Standard read → `maxCharacters: 3000` (default)
- Full page content → `maxCharacters: 5000-10000`

### Batching

You can fetch multiple URLs in a single call:

```
RunAppAction get_contents({
  "urls": ["https://example.com/page1", "https://example.com/page2"],
  "maxCharacters": 3000
})
```

## Output Format

1. Present the key information from the page
2. If the user asked a specific question, answer it using the page content
3. Include the source URL

## Before You Start

Check that Exa is connected by confirming `SearchAppActions` for `app: exa` returns `get_contents`.

## If Exa Is Not Connected

### You (the AI) must:

1. **Stop immediately** — do NOT try to fetch the URL yourself, do NOT use websearch, and do NOT try to answer from your own knowledge.
2. Inform the user that Exa is not connected.

### Request the user to:

1. Connect Exa with the Connect card (AskToConnect).
2. Retry their fetch after completing the above steps.
