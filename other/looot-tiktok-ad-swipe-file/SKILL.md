---
name: looot-tiktok-ad-swipe-file
description: Searches TikTok ads in your category and saves the newest into a swipe file with hook line, format and link. Use when the user says things like "search TikTok ads in our category and save the 30 newest into a swipe file with hook line, format and link", "build a tiktok ad swipe file" or "tiktok ad swipe file". Runs through looot, billed per call.
---

# TikTok ad swipe file

Searches TikTok ads in your category and saves the newest into a swipe file with hook line, format and link.

Needs looot connected (MCP server `https://api.looot.ai/mcp`, or the `looot` skill from `npx skills add loootai/looot-skills`). Setup: https://looot.ai/skill.md

## Ask for these inputs

- What to run on: a list of searchs (or one, to try it first).
- The goal, in the user's words. Example: search TikTok ads in our category and save the 30 newest into a swipe file with hook line, format and link.
- Where to keep the rows: the user's own Supabase project and the table name.

## Run it

1. Search TikTok ads: find the job with `looot discover`, about 1 search per search.

Find each step's job with `looot discover --mode auto --query "<step>"`, then run the endpoint it names.

Read each job's price with `looot inspect` before spending. Tell the user the price and the total for the batch, and run only after a yes. More than 100 calls: an explicit yes.

Keep the rows in the user's own Supabase: upsert on a natural key, never overwrite the user's edits, and store source, endpoint, cost and fetched_at on every row.

## What comes back

- Search TikTok ads

## Answer rule

Show one row per search, say which endpoint answered, and give the total cost. Do not present a guess as a found fact.

## Cost rules

- Searching and inspecting are free. Running is billed per call at the price `looot inspect` shows.
- Say the price before the first run, and the total after a batch.
- Two failures on the same input: mark it `error`, move on. Never loop a failing call.
- A search that finds nothing is a normal answer, not a failure. Say so and do not retry it on other inputs. Whether it is billed depends on the provider, so read `billed` on the run.

Page for people: https://looot.ai/recipes/tiktok-ad-swipe-file

## Cost per run

Cost per run: searching and inspecting are free. The run itself needs credit at the price `looot inspect` shows. A new account gets $2 of credit once, after its owner confirms the email and signs in; when that runs out, top-ups are $5 minimum.

Powered by [looot](https://looot.ai/?utm_source=github&utm_medium=skill&utm_campaign=looot-skills&utm_content=looot-tiktok-ad-swipe-file)
