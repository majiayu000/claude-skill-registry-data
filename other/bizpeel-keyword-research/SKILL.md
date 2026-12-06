---
name: bizpeel-keyword-research
description: Find the keywords a website should target and the pages to build first, using live search data from BizPeel (monthly searches, difficulty, intent, CPC, current rankings and search results). Use when the user asks what to write about, which keywords to go after, or how to get search traffic for a site, product or topic, as well as 关键词规划, 选词 and 内容规划.
metadata:
  version: 1.0.3
  bizpeel-capabilities: keyword-suggestions, keyword-ideas, related-keywords, keyword-overview, ranked-keywords, google-serp
---

# Keyword research

Turn a few seed topics into a short, ranked list of keywords worth targeting, each with the page to make for it. The user should finish knowing what to build first and why.

Read `references/bizpeel-rules.md` before anything else and follow it: connect to BizPeel, check the account, price the work, and never invent data.

## What you need from the user

- **Seeds**: one to five topics, products, competitors or customer problems.
- **The site**, if there is one, and what it is for. If the user has not said what the business does or what they want from search, read the homepage, write one sentence for each, and confirm both in a single message. Do not run a long interview.
- **Market**: country and language. Ask only when it is unclear and would change the numbers; otherwise use the United States and English.

Turn the seeds into a few distinct research angles and drop near-duplicates before spending anything.

## Plan and price the work

Before the first paid call, price the whole run at once with `estimate_capabilities`:

- the two discovery calls for every seed;
- one `related-keywords` call per seed, in case a seed comes back thin;
- one `keyword-overview` call only if the user brought a fixed list of keywords, and one `ranked-keywords` call only if the user wants openings from a domain's current rankings;
- the search-result checks you plan (about six, each with `reads: 3`). Which keywords you will check is not known yet, so use the seed phrases in their place: the price of a check does not depend on the keyword.

Tell the user the expected cost and the most it will hold, then start. If it does not fit the balance or today's spending cap, do what the tool's `next` says and do not start. If a paid call is refused partway because the balance or today's spending cap has run out, make no more paid calls: tell the user what is done, what is still missing and the amount the refusal names, and carry on from there once they top up; do not start over.

## Steps

1. **Discover.** Aim for about 150 keywords per seed: enough to find the long tail, small enough to read. For each seed, make two calls that split that budget evenly (`limit: 75` each), both with `variants: exclude` so plurals and misspellings do not repeat one demand:
   - `keyword-suggestions`: searches that contain the seed phrase.
   - `keyword-ideas`: searches from the same topic area that may not contain it. For a broad seed this list often drifts off-topic; such rows are dropped at Clean.

   Merge the two lists by taking from each in turn, and drop duplicates. If fewer than ten of a seed's keywords fit the topic (not counting the seed itself), also call `related-keywords` for it (`limit: 75`, `variants: exclude`) and add those.
2. **Current rankings.** Only when the user names a domain or page and wants openings from what it already ranks for, or from a competitor's keywords: `ranked-keywords` for that domain.
3. **Clean.** Remove keywords that are off-topic, duplicates, only another company's brand name, or searched for a reason the site cannot serve.
4. **Fill gaps.** Only for a fixed list the user brought: get its numbers with one `keyword-overview` call (up to 700 keywords). Keywords found in step 1 already carry what the data has; a number missing there stays missing, so write `unknown` instead of calling again.
5. **Rank by practical opportunity, not by volume alone.** Prefer keywords that:
   - fit what the product, page or topic actually offers;
   - have a clear intent;
   - have a difficulty the site can realistically take on;
   - show useful search volume or CPC;
   - lead to a results page the site could plausibly compete on.
6. **Check the results pages** of the few keywords whose intent is unclear or that look most promising, with `google-serp` and `reads: 3`: each check reads Google three times and merges them, and `seen_in` says how many reads showed a result. Keep this small, about six. Note who ranks, what kind of pages they are, and whether the searcher wants the page you would build.
7. **Choose** a shortlist of about six keywords and a longer list of up to twenty.

## The report

Write it in Markdown. Title it with the site or topic. Sections, in this order:

1. **The opportunity**: one or two sentences naming the best theme and why the site can win it now.
2. **Target these now**: a table of keyword, intent, monthly searches, difficulty, CPC and the page to make, followed by a simple bar chart of the shortlist's search volumes with the numbers written next to the bars.
3. **Why these**: for each shortlisted keyword that needs it, the evidence from the numbers or the results page, then the page to build.
4. **More opportunities**: the longer list, same columns.
5. **Risks and caveats**: results pages whose intent could change the advice, numbers that came back missing (written as `unknown`), and close variants that share one volume.
6. **What to do next**: an ordered list.
7. **How this report was made**: made with the Keyword Research skill on BizPeel data, which capabilities returned what, and what the run cost. If a call failed or timed out, say which part has no data; if money is still held for it, give the amount and say it goes back to the balance within about an hour.

## Rules

- Never fill in a number the data did not return. Write `unknown` and say why under Risks and caveats.
- Close variants are one search worded differently (word order, plural, spelling) and show the same volume and CPC. List them as one group and do not add their volumes.
- Business fit and intent fit come before the largest volume.
