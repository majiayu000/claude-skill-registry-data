---
name: looot-website-agent-readiness-check
description: Scores a website from 0 to 100 on 19 checks for AI agents, gives a level from 0 to 5 and the fix for each failing check. Use when the user says things like "check how ready https://example.com is for AI agents with the job web.agent.readiness, and list the score, the level and every failing check with its fix", "check website agent readiness" or "website agent readiness check". Runs through looot, billed per call.
---

# Website agent readiness check

Scores a website from 0 to 100 on 19 checks for AI agents, gives a level from 0 to 5 and the fix for each failing check.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of websites (or one, to try it first).
- The goal, in the user's words. Example: check how ready https://example.com is for AI agents with the job web.agent.readiness, and list the score, the level and every failing check with its fix.

## Run it

1. Check the website: job `web.agent.readiness`, about 1 call per website.

Inspect `web.agent.readiness` once: providers differ on the input they take, and `jobInputs` in a `search_catalog` answer lists it. Then run one website before the rest:

```tool
run {"endpointId": "job:web.agent.readiness", "input": {"<field from jobInputs>": "<value>"}, "idempotencyKey": "website-agent-readiness-check-<website>-1", "fallback": {"maxAttempts": 3, "maxCostUsd": "<cap from the quote>"}}
```

The same key retries the same request without paying twice. Use a new key for a new input.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

## What comes back

- Check the website

## Answer rule

Show one row per website, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/website-agent-readiness-check

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-website-agent-readiness-check)
