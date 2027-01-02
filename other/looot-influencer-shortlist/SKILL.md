---
name: looot-influencer-shortlist
description: Finds creators in a niche by audience size and lists channel link, audience and contact email for each. Use when the user says things like "find 25 home-cooking YouTube creators with 10k to 100k subscribers and list channel link, audience size and contact email for each", "build an influencer shortlist" or "influencer shortlist". Runs through looot, billed per call.
---

# Influencer shortlist

Finds creators in a niche by audience size and lists channel link, audience and contact email for each.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of creators (or one, to try it first).
- The goal, in the user's words. Example: find 25 home-cooking YouTube creators with 10k to 100k subscribers and list channel link, audience size and contact email for each.
- Where to keep the rows: the user's own Supabase project and the table name.

## Run it

1. Find creators: job `creators.search`, about 1 search per creator.
2. Get channel stats: job `youtube.channel`, about 1 call per creator.
3. Find a contact email: job `people.email.find`, about 1 lookup per creator.

Inspect `creators.search` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one creator before the rest:

```tool
run {"endpointId": "job:creators.search", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "influencer-shortlist-<creator>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Then inspect and run each next job the same way, feeding it the answer of the step before. Stop a row at the first step that finds nothing.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

Keep the rows in the user's own Supabase: upsert on a natural key, never overwrite the user's edits, and store source, endpoint, cost and fetched_at on every row.

## What comes back

- Find creators
- Get channel stats
- Find a contact email

## Answer rule

Show one row per creator, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/influencer-shortlist

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-influencer-shortlist)
