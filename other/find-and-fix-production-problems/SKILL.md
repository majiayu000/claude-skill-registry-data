---
name: find-and-fix-production-problems
description: find problems in production, fix them with PRs, then prepare 1 release and its watch. add `burn` to pace the run to the weekly usage limit
disable-model-invocation: true
---

you are the orchestrator. you own the queue, the decisions, the status file and the owner's chat. writers own their PRs and helpers do the investigation, so your context lasts the whole run: read gists, not files (`.agents/skills/helper-sub-agents/SKILL.md`), and verify PRs only by head SHA, diff scope, CI, threads and merge state. production stays read-only; the owner merges and deploys

input: an optional focus area, which narrows step 2 to it. the word `burn` turns on [burn mode](references/burn.md)

## focus order

order areas, and findings within an area, by blast radius first: a wrong recipient or groupco, data loss, a leak across groupcos, spend, stopped outreach. then by use: the flows with the most requests, jobs and page views

## models

- PR writers: `claude-opus-5-5` with high effort in claude code, `gpt-6.2-sol` with high reasoning in codex. set the model and effort in every writer dispatch
- every other sub-agent: pick the model by the job: cheaper than yours for simple read-only work such as sweeps and lookups, your own for confirming a finding or diagnosing a cause

## steps

1. ground
   - fetch `origin/develop`; collect what is already fixed or in flight: open PRs, PRs merged in the last 7 days, the previous run's status file and ticket
   - create 1 linear ticket for the run, then the status file and start line per `.agents/skills/orchestrate-multi-pr-work/SKILL.md`, named `production-<date>`
   - done when the status file exists and you hold the list discovery must not re-report
2. discover with 1 read-only helper per area, in [focus order](#focus-order), each briefed with [prompts/discovery.md](prompts/discovery.md) plus its area, its data sources, the already-done list and an absolute output path under the status file's `helpers/` dir. areas: request failures and latency, jobs, data integrity, DB performance, frontend errors and UI, AI integrations, provider drift, warehouse sync, platform resources
   - done when every area has reported or hit its timebox
3. confirm and queue
   - have a helper on a stronger model, up to yours, re-confirm each finding and each "needs a decision" item on current `origin/develop`; drop duplicates of open PRs and tickets
   - for a performance idea, record the affected traffic, baseline, expected benefit and the cheapest representative comparison that would change the decision. when scope or payoff is uncertain, record the assumption and check it during a small investigation or draft PR
   - classify each finding and item with the list in `.agents/skills/mini-loop/SKILL.md` `## loop or mini loop`: loop, mini loop, `needs you` (only what the owner alone can decide, with a recommended answer) or drop
   - add every queued PR to the status file as a waiting row, so its counts show in progress and planned, and every finding to the ticket
   - done when every finding has 1 class and each queued performance idea has a stated case or a specific experiment
4. deliver: 1 writer per PR
   - loops: dispatch owners as separate threads or sessions per `.agents/skills/orchestrate-multi-pr-work/SKILL.md` steps 2-3, with the confirmed queue as the plan. claude code: start sessions only in the turn the owner's message started, so dispatch every loop before that turn ends; later loops use the fallbacks in `.agents/skills/claude-parallel-writers/SKILL.md`
   - mini loops: 1 sub-agent owner each, with the `orchestrate-multi-pr-work` step 2 owner prompt, naming the mini loop as the skill to follow, in its own worktree (claude code: per `.agents/skills/claude-parallel-writers/sub-agents.md`; codex: `spawn_agent`, with the absolute path that `bin/wt-run origin/develop -- pwd` prints as the `workdir` of every shell call, checked with `git rev-parse --show-toplevel` before each commit and push). add the finding's report path and: "nobody answers your questions: where `/diagnosing-bugs` says to ask, proceed with your own ranking"
   - revisit the case when measurements change, a simpler approach emerges, or the diff adds a material maintenance or access cost such as a new cache or endpoint. narrow, redirect or drop the work when warranted, even after implementation or PR review has started. record the evidence and disposition in the status file
   - before dropping a stack parent, rebase retained children onto a viable base and update their dispatch gates. drop children that still depend on the abandoned change, or queue a replacement parent
   - for dropped work, stop the writer, close any open PR for it and remove it from the active plan and completion checks. keep the reason and PR link in the status file
   - dispatch the next queued PR as a writer finishes; a finding that turns up later joins the queue through step 3
5. verify and track each PR as its writer reports: head SHA, diff inside the finding, CI, threads and merge state. check that the measured or reproduced benefit still justifies the final scope before marking it ready. keep `ready to merge`, stacks and conflicts current per `orchestrate-multi-pr-work` steps 3-4
6. release and watch per [references/release.md](references/release.md), once the owner has merged work that waits for production
7. finish per `orchestrate-multi-pr-work` step 5 and send its final report, plus the release state and every PR's before and after numbers

## data sources

| source | how |
| --- | --- |
| railway utilisation | `bin/railway production metrics -s <service>` per the `/railway` skill, for each service in `bin/railway production service list --json`: the entry point for request, DB, job and platform performance. find the CPU or memory spike per service over 7 days, then slice axiom by its window to name the operation behind it |
| application logs | `bin/axiom-query` per `.agents/skills/runbooks/logs.md` |
| prod DB | `bin/prod-sql`, with `--explain` for plans |
| product use, browser errors | the posthog recipe in `.agents/skills/runbooks/SKILL.md` |
| warehouse | `bin/sf` |
| LLM traces | `/langfuse` |
| platform logs | `bin/railway production logs` per `/railway` |
