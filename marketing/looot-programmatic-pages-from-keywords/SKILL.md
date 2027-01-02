---
name: looot-programmatic-pages-from-keywords
description: Turns a keyword list into one page draft per keyword from one template, with title, headline, intro and FAQ. Use when the user says things like "turn this keyword list into one page draft per keyword from a single template, with title, headline, intro and FAQ, ready for review", "build programmatic seo pages from a keyword list" or "programmatic pages from keywords". Runs through looot, billed per call.
---

# Programmatic pages from keywords

Turns a keyword list into one page draft per keyword from one template, with title, headline, intro and FAQ.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of keywords (or one, to try it first).
- The goal, in the user's words. Example: turn this keyword list into one page draft per keyword from a single template, with title, headline, intro and FAQ, ready for review.

## Run it

1. Get keyword data: job `google.keywords.volume`, about 1 call per keyword.
2. Research the results page: job `google.serp.organic`, about 1 search per keyword.
3. Read the top pages: job `web.scrape.markdown`, about 3 pages per keyword.

Inspect `google.keywords.volume` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one keyword before the rest:

```tool
run {"endpointId": "job:google.keywords.volume", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "programmatic-pages-from-keywords-<keyword>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Then inspect and run each next job the same way, feeding it the answer of the step before. Stop a row at the first step that finds nothing.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

## What comes back

- Get keyword data
- Research the results page
- Read the top pages

## Answer rule

Show one row per keyword, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/programmatic-pages-from-keywords

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-programmatic-pages-from-keywords)
