---
name: issue-progress
description: Progress report for a GitHub issue graph (a parent issue's sub-issue tree and blocked-by edges). Use when the user asks how much of an epic, spec, milestone-style parent issue or orchestrated issue graph is done or left, what is blocked or on the critical path, or what to start next.
---

`scripts/issue_progress.py` (beside this file) fetches the whole tree in a few GraphQL calls, classifies every leaf, and writes an HTML page and a JSON file. Read GitHub through it rather than by hand: it handles the paging, other-repo sub-issues and close reasons that hand queries miss.

1. **Root.** Use the issue the user names. When they point at a running `orchestrate-issues` session instead, read that session to find the parent issue it is working through.
2. **In-flight notes.** Open PRs whose body says `Closes #N` are detected. Agents still working with no PR are not: when an orchestration run is active, take its running lanes from its latest status and pass each as `--note N="impl-N implementing"`. Notes go on leaf issues; the script warns about any it could not place.
3. **Run** from inside the repo (or pass `--repo OWNER/NAME`):
   `python3 <this skill's base directory>/scripts/issue_progress.py ROOT --note ... --out ~/.cache/issue-progress`
   It prints the summary and the paths it wrote. A `gh api graphql failed` line is the real error (not found, auth, rate limit); report it rather than guessing numbers.
4. **Show the page.** Where the host renders HTML inline, preview it first for its height, then render it. Where it publishes HTML pages (an Artifact), publish it. In a plain terminal, the printed summary is enough; give the HTML path.
5. **Reply** with what the page leaves implicit, taking every number from this run's output:
   - the bottleneck: the head of the critical path and what it gates
   - which ready issues to start next, by `unlocks`
   - where the remaining work sits (feature work against hardening or follow-ups)
   - `Parent blocker:` lines: a parent issue still open and blocking others while everything under it is finished or in flight. Someone closes it, or the work it gates stays blocked.
   - `PR:` lines when they change what happens next. One PR can cover several issues. Count it once and keep the issue count separate. Check the base and draft status of landing PRs before saying a parent will close. If feature branches or drafts are routine, mention the workflow once.
   - any warning, landing work, dropped issue or outside blocker, since each changes what "done" means

**Counting.** Each figure counts leaf issues (sub-issues with no children). An issue that was split counts as its parts. Issues closed as not planned or duplicate are dropped: they count as neither done nor left. An open parent with nothing left below it is landing work, which leaf counts alone hide.

**Follow-up questions.** The JSON holds `open[]` (status, PRs, note, blockers, `unlocks` = open leaves transitively waiting on it), `critical_path`, `groups`, `landing`, `dropped`, `manual_close` (every parent blocker; `due` marks the ones the summary prints), `pr_hazards` and `warnings`, so you can answer from it without fetching again. A blocker can be a parent issue: it is absent from `open[]` because it counts as its leaves.
