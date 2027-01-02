---
name: looot-competitor-linkedin-post-watch
description: Reads each competitor's LinkedIn company page and searches posts that name them, then lists the new posts from the week. Use when the user says things like "read the LinkedIn company page posts of these ten competitors and search LinkedIn for last week's posts that name them, then list new posts with author, text, date and link", "watch competitor linkedin posts" or "competitor linkedin post watch". Runs through looot, billed per call.
---

# Competitor LinkedIn post watch

Reads each competitor's LinkedIn company page and searches posts that name them, then lists the new posts from the week.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of competitors (or one, to try it first).
- The goal, in the user's words. Example: read the LinkedIn company page posts of these ten competitors and search LinkedIn for last week's posts that name them, then list new posts with author, text, date and link.
- Where to keep the rows: the user's own Supabase project and the table name.

## Run it

1. Read company page posts: job `linkedin.company.posts`, about 1 page per competitor.
2. Search posts that name them: job `linkedin.post.search`, about 1 search per competitor.

Inspect `linkedin.company.posts` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one competitor before the rest:

```tool
run {"endpointId": "job:linkedin.company.posts", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "competitor-linkedin-post-watch-<competitor>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Then inspect and run each next job the same way, feeding it the answer of the step before. Stop a row at the first step that finds nothing.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

This is a watch. looot has no scheduled runs yet, so run it by hand each time and report only what changed since the last run.

Keep the rows in the user's own Supabase: upsert on a natural key, never overwrite the user's edits, and store source, endpoint, cost and fetched_at on every row.

## What comes back

- Read company page posts
- Search posts that name them

## Answer rule

Show one row per competitor, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/competitor-linkedin-post-watch

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-competitor-linkedin-post-watch)
