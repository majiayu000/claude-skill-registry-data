---
name: looot-docs-scraped-to-markdown
description: Scrapes a docs site and saves every page as clean markdown, with one folder per section. Use when the user says things like "scrape the docs site at this URL and save every page as clean markdown, with one folder per section", "scrape docs to markdown" or "docs scraped to markdown". Runs through looot, billed per call.
---

# Docs scraped to markdown

Scrapes a docs site and saves every page as clean markdown, with one folder per section.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of pages (or one, to try it first).
- The goal, in the user's words. Example: scrape the docs site at this URL and save every page as clean markdown, with one folder per section.

## Run it

1. Scrape a page to markdown: job `web.scrape.markdown`, about 1 page per page.

Inspect `web.scrape.markdown` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one page before the rest:

```tool
run {"endpointId": "job:web.scrape.markdown", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "docs-scraped-to-markdown-<page>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

## What comes back

- Scrape a page to markdown

## Answer rule

Show one row per page, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/docs-scraped-to-markdown

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-docs-scraped-to-markdown)
