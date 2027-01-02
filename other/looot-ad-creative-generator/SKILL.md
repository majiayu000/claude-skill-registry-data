---
name: looot-ad-creative-generator
description: Writes ad angles for your product and generates square images for each, with headline and caption options. Use when the user says things like "write five ad angles for our product, generate three square images per angle, and package them with headline and caption options", "generate ad creatives" or "ad creative generator". Runs through looot, billed per call.
---

# Ad creative generator

Writes ad angles for your product and generates square images for each, with headline and caption options.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of angles (or one, to try it first).
- The goal, in the user's words. Example: write five ad angles for our product, generate three square images per angle, and package them with headline and caption options.

## Run it

1. Generate an image: job `image.generate`, about 3 images per angle.

Inspect `image.generate` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one angle before the rest:

```tool
run {"endpointId": "job:image.generate", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "ad-creative-generator-<angle>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

## What comes back

- Generate an image

## Answer rule

Show one row per angle, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/ad-creative-generator

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-ad-creative-generator)
