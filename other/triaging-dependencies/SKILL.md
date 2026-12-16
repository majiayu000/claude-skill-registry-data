---
name: triaging-dependencies
description: Triages open Renovate and Dependabot pull requests for one owner among the repositories the user owns or recently worked in, judging each set of related updates once and merging or closing only what the user approves. Use when asked to go through, clean up, or decide on pending dependency update pull requests across repositories rather than in one repository.
compatibility: Requires Node.js, an authenticated gh, and a harness that runs subagents in parallel.
license: MIT
metadata:
  author: h3y6e
  version: 2026.12.3
---

# Triaging Dependencies

Each run covers one owner (user or organization), whose rules and context differ; never offer all at once. Nothing on GitHub changes until rows are approved. Link every repository and pull request shown as `[repo#123](url)`.

## Collect

Run the collector three times, narrowing:

```bash
out=$(mktemp "$TMPDIR/collect.XXXXXX")
node scripts/collect.mjs [<owner> [<repo>...]] [--days 180] >| "$out"
```

`--days` bounds involvement and staleness. After rate-limit errors, wait minutes.

1. No arguments: per-owner counts (`owners`). Ask which owner; stay inside it.
2. Owner: `repos` with `why` each is included (mentioned only often means automation). Show every row and ask which. Stale ones go to stale repositories.
3. Owner and picked repositories: `groups` joins dependencies sharing an open pull request, so each pull request is in one group, with `otherOpenPRs`.

## Owner rules

Read the owner's shared rules once (Renovate and Dependabot configuration with presets, the `.github` repository, `AGENTS.md`, `CONTRIBUTING`) and summarize them with sources.

## Stale repositories

Propose archiving `stale` repositories and closing their pull requests; never do either, even if asked.

## Judge

Run one subagent per group, as many concurrently as the harness allows, giving each the owner rules, the group's JSON, and [the judge brief](assets/judge.md) verbatim.

Tabulate returns without re-investigating; rows malformed, missing an evidence status, or from a failed subagent are unjudged, never hold.

Table each verdict and unjudged: pull request, updates, reason, evidence. Separate merge rows needing review (`REVIEW_REQUIRED`); this skill never approves. Group holds by `settledBy` kind and target with ages, ordered: needing the user (`skips`, `evidence` over 30 days), `carries` ("merging X clears these"), `upstream`. For holds over 30 days, propose accept, needs fix, or close (then the bot ignores that version). Ask which rows to act on.

## Act on approval

Act only on rows the user names, once the pull request is open and its head SHA and CI match the row. Right before each merge, if a person's open pull request there lists this one as skipped, stop and report, even if approved. Never approve or enable auto-merge. Close with a one-line reason.

Merge with `--match-head-commit` by the allowed method recently merged bot pull requests used (people may differ): merge commits have two parents, squashes one. If mixed or absent, ask per repository. Merge one pull request per repository at a time; afterwards merge others there only once main is brought in and CI passes again.

Rows a bot command unblocks (e.g. Dependabot stops rebasing after 30 days) are not needs fix: propose its rebase or recreate command, posted bare; backticked, it is ignored. If that changes an approved row's head, merge only once it carries the same updates and passed CI. List needs-fix rows as later work; write no fixes.

After merging, propose closing bot pull requests whose updates the merge landed but the bot left open, watch triggered deploys to completion, reporting failures, and rerun the collector for recreated pull requests.

Finish with merged, closed, held, needs-fix, and unjudged rows, and failed actions with errors.
