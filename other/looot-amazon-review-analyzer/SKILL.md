---
name: looot-amazon-review-analyzer
description: Reads the reviews of an Amazon product and reports the top complaints and most praised features with example quotes. Use when the user says things like "take this Amazon product URL, read the reviews, and report the top five complaints and most praised features with example quotes", "analyze amazon reviews" or "amazon review analyzer". Runs through looot, billed per call.
---

# Amazon review analyzer

Reads the reviews of an Amazon product and reports the top complaints and most praised features with example quotes.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of products (or one, to try it first).
- The goal, in the user's words. Example: take this Amazon product URL, read the reviews, and report the top five complaints and most praised features with example quotes.

## Run it

1. Get the product details: job `amazon.product.get`, about 1 lookup per product.
2. Get the reviews: job `amazon.product.reviews`, about 5 pages per product.

Inspect `amazon.product.get` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one product before the rest:

```tool
run {"endpointId": "job:amazon.product.get", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "amazon-review-analyzer-<product>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Then inspect and run each next job the same way, feeding it the answer of the step before. Stop a row at the first step that finds nothing.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

## What comes back

- Get the product details
- Get the reviews

## Answer rule

Show one row per product, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/amazon-review-analyzer

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-amazon-review-analyzer)
