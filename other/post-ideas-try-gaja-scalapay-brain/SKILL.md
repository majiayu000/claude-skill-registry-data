---
name: post-ideas
description: "Find the posts that performed in the company's niche and turn them into post ideas of its own: build the queries from the pillars, the subtopics and the ICP, collect the posts through the Platform reader, the Search provider or the Scraper, or read an export the operator hands over, rank them by engagement with the numbers and the URL, rewrite each as an idea from the company's pillar and point of view with two hook options from the hook library, and land the ideas the operator picks as seeds. Never copies a post. Not for: deciding what to write next from the seeds (content-plan), writing the hook or the post (write), what our own published posts did (post-performance-track), or prospecting the people who engaged with a post (list-build)."
when_to_use: "'dammi idee per un post', 'idee di contenuti', 'cosa sta funzionando su linkedin nel nostro settore', 'trovami i post virali su', 'fai scraping dei post virali', 'di cosa parlano i post che performano nella nostra nicchia', 'dammi spunti dai post migliori di questo export', '/post-ideas'. Fires on a pillar or a topic the operator names, on an export of posts, or on nothing, when the run reads the pillars itself. Entry of the content chain, before content-plan."
goal: "A ranked list of posts that worked in the niche, each turned into an idea the company can write from its own side."
outcome: "the ranked ideas presented in chat, and the ideas the operator picks as rows of 12-workspace/05-inbox/{YYYY-MM}-seeds.md written through update variant seed. Or a STOP record in .claude/skills/post-ideas/memory.md"
inputs:
  required: [niche]
  recommended: [topic, pillar, posts-export, platform, window-days, count]
tier: shared
validation: outcome-anchored
status: draft
mcps_used: [platform-reader, search, scraper]
feeds_into: [update/seed, content-plan]
version: 1
last_updated: 2026-11-22
model: sonnet
---

# post-ideas, what worked in the niche, told from our side

The posts that performed in the niche show which subjects the company's readers stop for. This skill reads them, ranks them by the numbers, and hands back ideas the company writes in its own words from its own side.

## How it works

### Stop 0, the memory

Read [[.claude/skills/post-ideas/memory.md]]: its rows name the queries and the sources that returned nothing before.

### Stop 1, the niche, from three pages

Open, in this order, and take only what the queries need:

1. [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]]: the three pillar codes, their names and objectives.
2. [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]]: the claim and the angles under each pillar.
3. [[01-foundations/02-audience/01-icp/icp.md]]: the industry and the buyer's world, in the words the buyer uses.

Then write a **niche brief** of at most ten lines, the only thing later stops read: four to six query themes, each tied to a pillar code, plus the job titles and the industry words that make a post relevant. A topic the operator named is the first theme.

- **A page still a skeleton** (it carries its `What this page is for` block, or its tables are blank) adds nothing to the brief and the run goes on. The ideas then carry `pillar: unassigned`, and the hand-over ends with one line naming the pages that would place them: the pillars and subtopics pages.
- **No topic from the operator, no export, and all three pages skeletons**: `STOP: niche unresolved`, and ask one question, the subject the company wants to be known for.

### Stop 2, collect

Default: LinkedIn, the last 90 days, 20 to 40 candidate posts. Open [[.claude/tools/connections.md]] for the vendor behind each role and the rules for reading a site.

| Source | When | What it gives |
|---|---|---|
| an export the operator hands over (CSV or JSON) | always first, when there is one | the rows as they are |
| the Platform reader | its row in connections.md is `connected` | posts by keyword with their counts |
| the Search provider | otherwise | post URLs for each query theme, `site:linkedin.com/posts` plus the theme |
| the Scraper | on each URL the search returned | the post's opening and its reactions, comments and reposts as the page shows them |

Write the rows to a temporary file outside the repository, one row per post: `url`, `author`, `date`, `reactions`, `comments`, `reposts`, `text`. A count the page does not show stays empty, and is never estimated. A query that returns nothing is named in the hand-over.

### Stop 3, rank, by script

    python3 .claude/skills/post-ideas/scripts/rank.py <rows-file> --days 90 --top 10

It drops duplicates and rows outside the window, scores reactions + 2 x comments + 3 x reposts, sorts rows without readable counts last as `[UNAVAILABLE]`, and prints the table. Exit 2 is `STOP: nothing collected`, with the queries that ran.

### Stop 4, one idea per ranked post

Open [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]] once. Then read `12-workspace/05-inbox/{YYYY-MM}-seeds.md` of this month and the last: an idea that is already a seed is marked `already a seed` and not offered again. For each post in the table, in rank order:

- **What it argues**: one line, in our words.
- **Why it worked**: the opener type and the format, named from the hook page, plus what the numbers say (many comments against reactions is a debate; many reposts is a reference people keep).
- **Our idea**: the pillar code and the subtopic it serves, and the side the company takes from its own work. Disagreeing with the post is an idea too.
- **Two hooks**: each labelled with its category and pattern from the hook page, written for our idea. A number a hook needs is left as `[our number]`, never invented.

Then the copy check, run on the ideas before anyone sees them:

    python3 .claude/skills/post-ideas/scripts/overlap.py <rows-file> <ideas-file>

Exit 1 names each copied run of words: rewrite the idea or the hook that carries it and run the check again. The post's URL is the pointer, and no sentence of it enters an idea.

### Stop 5, present and wait

In chat: the ranked table, then the ideas numbered as the table, then the line naming the skeleton pages when stop 1 found any. Ask which ideas to keep. Nothing is written before the operator picks. A pick given in the request itself is the pick.

### Stop 6, land the picks as seeds

Hand each pick to `update`, variant `seed`, one row per idea: the post's date as the source date, so `update` resolves the month file; the idea as the seed; why it worked plus our side as the `why`; the post's URL as the source. Report the rows `update` wrote and the month file it wrote them to.

## Output

**Declared home:** the ranked ideas in chat, and the picked ones as rows of `12-workspace/05-inbox/{YYYY-MM}-seeds.md`, written by `update` variant `seed`. The rows file of stop 2 is temporary and stays outside the repository.

**STOP records**, printed in chat and appended as `YYYY-MM-DD | niche | reason` under `## STOP records` of [[.claude/skills/post-ideas/memory.md]]:

- `STOP: niche unresolved` when the operator named no topic, handed no export, and the pillars, the subtopics and the ICP are all skeletons.
- `STOP: nothing collected` when no source returned a post inside the window. The queries that ran are named.
- `STOP: nothing picked` when the operator keeps none of the ideas. The ranked table stays in chat and nothing is written.

## References

- What this skill has learned: [[.claude/skills/post-ideas/memory.md]]
- The pillars: [[02-wiki/02-demand-generation/01-context/04-content/pillars.md]]
- The subtopics and their angles: [[02-wiki/02-demand-generation/01-context/04-content/subtopics.md]]
- The ICP: [[01-foundations/02-audience/01-icp/icp.md]]
- The hook library: [[02-wiki/02-demand-generation/01-context/04-content/hooks.md]]
- The roles, the vendors and how a site is read: [[.claude/tools/connections.md]]
- The ranking script: [[.claude/skills/post-ideas/scripts/rank.py]]
- The copy check: [[.claude/skills/post-ideas/scripts/overlap.py]]
- The seed writer: [[.claude/skills/update/variants/seed.md]]
