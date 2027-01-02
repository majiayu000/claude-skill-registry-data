---
name: orchestrate
description: Work a repo's open issues as the PM — triage and cluster them, dispatch one worker agent per issue in its own worktree, watch each worker's context and stop it before it runs dry, and keep dispatching while the box has room until the budget is spent; every other stop is off unless the order or config.json's limits.orchestrate sets it. Use on "/orchestrate", "prioritise the issues and sequence the work", "be the orchestrator / PM / taskmaster", "work the backlog with sub-agents". Not for one PR (/critical-review, /pickup), not for a batch across every backlog (/grind), and not headless. Fable or Opus; workers Sonnet, Opus for an issue rated hard.
disable-model-invocation: true
---

# Orchestrate

The judgment half of working a backlog: rate an issue's difficulty, notice that
two issues edit the same function, fold a capped worker's leftover into a new
dispatch. This skill does those things and keeps the mechanics — worktrees, the
spend watch, the worker contract — as fixed as it can.

Source: the 2026-09-22 session, logged as `2026-09-22-dotfiles-orchestration.md`
in the state repo: 22 workers, 22 PRs, one hour. Every number below was measured
there.

## 1. Facts before judgment

Gather with one Haiku subagent, not your own reads — the 2026-09-22 orchestrator
had spent 105k of context before its first dispatch. Ask for a table, one row
per open issue: number, labels, the files the body names, any open PR or branch
already carrying it, what it says blocks it. Plus the open PRs and their state
(conflicting, red, awaiting-human) and the branches other sessions hold
(`claim-stamp.py read`, the worktree list), and each issue's card holders
(`work-item by-home <owner/repo#n>`: a live holder there is a session on the
issue, as a live stamp is).

Then rule on each row yourself:

- **Skip, with the proof:** an open PR carries it; it is closed or ruled
  elsewhere; it is an epic (its sub-issues dispatch, the epic does not).
- **`blocked` is checked, not trusted.** Most mean "after issue N" — an order
  inside a cluster, not a skip. Nothing from this pass goes to
  `## Needs ruling`; a genuine one becomes a card after wave 1 is out.
- **A red or conflicting open PR gets a fixer** unless a live claim stamp
  (`claim-stamp.py read`; it reads the holder's process, or the work item it
  holds, and says `live` or `stale`) or a human's review thread shows a session
  already on it. The `fixup-hard` status is not the signal: a session sets it
  and it says nothing about who is there. A fixer finding no thread and a
  current base stops at no cost, so a second fixer on the same PR is harmless;
  two at once is what the stamp and `--force-with-lease` catch. Green PRs are
  the review sessions'.
- **Rate each issue for an agent** — low / medium / high, the triage convention.
  Low and medium go to Sonnet, high to Opus. The kind of work comes first: a
  mechanical fix (a red check, lint or type errors, a conflict or rebase, a
  small review nit) goes to Sonnet at any rating, and prose, a governing
  document or a nuanced design call to Opus or Fable.
- **Call out browser storage.** An issue that adds browser storage, cookies or
  similar persistence is an API-class change (pencil): the plan table names it,
  the worker's task says so, and it is planned for, never a halt.

## 2. Sequence

- **Cluster by file.** Issues that edit the same script run in series inside one
  cluster; clusters run in parallel, as many workers in flight as the box has
  room for (§5).
- **One issue per worker.** Two-issue workers capped out after the first issue
  almost every time. The second issue is its own dispatch, stacked on the
  first's PR when it depends on it.
- **Stack only on a real dependency**, per `CLAUDE.md`: the worker branches from
  the base PR's head and writes `Depends-On: #<n>` in its body.
- **A dependency is met when it is live, not when it merged.** Across repos (a
  dotfiles PR on a claude one, say), `~/.claude/bin/pr-live <owner/repo#n>` must
  exit 0 before the dependent PR is released, merged or reported as waiting for
  nothing: a merge the sync has not pulled is not running here. Not live: hold
  the dependent and fix the sync first.
- **Order by value** — what it unblocks, what is broken now, what the user has
  asked for — and let the file constraint only reorder within that. The tail of
  the queue never runs: the user stopped new dispatch after an hour and every
  deferred item was a hard one.

Show the plan as one table (cluster, issues in order, model) with the skip list
and its proofs; ask only what gates wave 1, which is usually nothing; launch in
the same turn. Write the plan to the state repo first —
`log/YYYY-MM-DD-<repo>-orchestration.md`: skipped and why, queue, then progress
and spend appended as they happen. Compaction will come; the log is what
survives it.

## 3. The worker contract

One text. A dispatch is the task — issue number, files, what it depends on,
which PR head to branch from if stacked — followed by this block, its
placeholders filled (`<repo>` is the main checkout's absolute path; `<cap>` and
`<nudge>` are config.json's `limits.orchestrate` `context_cap_tokens` and
`context_nudge_tokens`, plus the Opus offset for an issue rated hard, §4), then
the shell and git block in `/pickup` §1.

```
## Ground rules (from the orchestrating session)

You are a worker agent in <owner/repo>, whose main checkout is <repo>, in
your own git worktree, <repo>/.claude/worktrees/issue-<n>-<slug>, which
your first command makes. Work only there.

- Start with one command, alone in its Bash call: `~/.claude/bin/worker-start
  -C <repo> --new issue-<n>-<slug> --worktree
  <repo>/.claude/worktrees/issue-<n>-<slug> --issue <n>`. Its header has the
  flags for a stacked task, a work item or a PR fixup. One issue, one
  branch, one PR. A stacked task needs `Depends-On: #<n>` in the PR body. A
  resume task names the pushed branch, in two calls: `git checkout
  <branch>`, then `git merge --ff-only origin/<branch>`.
- Never touch the main checkout, $HOME, or any other worktree or branch.
  If git says a branch is checked out elsewhere, report it and stop.
- Stage by path, never `git add -A`. Commits end with the Co-Authored-By
  line the session reminder gives.
- Before the PR: the local checks (`sh -n`, shellcheck where CI runs it,
  and the tests: the whole suite when it runs in about a minute, otherwise
  a narrowed run whose output shows the tests you added ran), then, only
  if the branch conflicts with origin/main, merge it in; a branch merely
  behind is left for the queue.
- Open the PR: `area: what changed` title, `Closes #<n>`, what and why,
  how verified, the Claude Code attribution line. Then `git checkout
  --detach`, so the branch is free for the next session, and stop. Do not
  wait for CI, watch checks, poll for reviews or label the PR. A later
  session does that with a fresh context.
- Budget: <cap> tokens of context, hard. Past ~<nudge> with no PR open: commit by path
  and push what you have, leave a checkpoint comment on the issue (branch,
  commit, done, left), run `git checkout --detach`, and stop. The
  orchestrator dispatches a fresh worker to resume from that branch.
- Scope: the issue as written. File no cards or issues; anything off-scope
  or needing a human's judgment goes in your final report.
- Final report, under 200 words: PR URL, branch, what changed, checks run
  and their result, anything undone, anything a human must decide.
```

Worker findings are yours to route. The 2026-09-22 workers surfaced three new
issues and two already-done ones; the orchestrator filed and closed them with
the proof, per `/card-write`.

## 4. Watch the spend

A worker starts at ~45k context from the system prompt and the repo's standing
orders, so "100k" is 55k of work. Finished workers ran 59k–147k. One `Monitor`
over the sub-agent transcripts, each threshold crossed once per worker. The
thresholds are config.json's `limits.orchestrate`, never numbers here; an issue
rated hard on Opus gets every row plus `opus_context_offset_tokens`. The script
reads that offset from the dispatch plan, a file you append one line to at each
dispatch, the moment the agent id comes back: `agent-<id> <issue> <offset>`,
offset 0 or the Opus offset. A worker with no line when it reaches the nudge is
reported once as `NOPLAN` and held to the base rows.

| context (`limits.orchestrate`) | action |
| -- | -- |
| `context_nudge_tokens` | nudge: open the PR now, start nothing new, report, stop |
| `context_cap_tokens` | hard cap: commit by path, push, PR or checkpoint comment, report, stop |
| `context_stop_tokens` | `TaskStop`; open the PR from the pushed branch yourself |

```sh
D=<project dir>/<session-id>/subagents; seen=""
PLAN=$D/dispatch-plan   # one line per dispatch: agent-<id> <issue> <offset>
lim() { python3 ~/.claude/lib/config.py get "limits.orchestrate.$1"; }
NUDGE=$(lim context_nudge_tokens); CAP=$(lim context_cap_tokens); STOP=$(lim context_stop_tokens)
# at each dispatch: echo "agent-<id> <issue> <0 or opus_context_offset_tokens>" >> "$PLAN"
while true; do
  for f in "$D"/agent-*.jsonl; do
    [ -f "$f" ] || continue; n=$(basename "$f" .jsonl)
    off=$(awk -v n="$n" '$1==n {print $3; exit}' "$PLAN" 2>/dev/null)
    p=$(jq -rs '[.[] | select(.type=="assistant") | .message.usage
        | (.input_tokens//0)+(.cache_read_input_tokens//0)+(.cache_creation_input_tokens//0)]
        | max // 0' "$f")
    if [ -z "$off" ]; then off=0
      [ "$p" -ge "$NUDGE" ] && ! echo "$seen" | grep -qF "$n:noplan" \
        && { seen="$seen $n:noplan"; echo "NOPLAN $n has no line in $PLAN"; }
    fi
    for base in "$NUDGE" "$CAP" "$STOP"; do
      t=$((base + off))
      [ "$p" -ge "$t" ] && ! echo "$seen" | grep -qF "$n:$base" \
        && { seen="$seen $n:$base"; echo "SPEND $n context_peak=$p crossed $t"; }
    done
  done; sleep 60
done
```

A nudge is one `SendMessage`, imperative, naming the number and the issue.

## 5. The loop

The order is the budget. Dispatch runs until it is spent, the queue is empty, or
the user says "no new work"; every other stop is off unless the order or
config.json's `limits.orchestrate` sets it (memory: review-band-five-to-ten).

- **The budget cap** is a row in the plan table before wave 1: the order's, else
  `limits.orchestrate.budget_usd`, with the worker count it buys at the measured
  $0.80–$4.90 each. The dollars are the stop; the worker count is the estimate.
  Read them at each worker's report, never estimate them: `cost_usd` in this
  session's live metrics file,
  `python3 ~/.claude/lib/state.py state_shard_path "$(python3 ~/.claude/lib/state.py state_dir)/metrics/live" <session-id>.json <session-id>`,
  this session and its sub-agents together, kept current by
  `hooks/metrics-live.py`. The user changes it with a word. "No new work" means
  drain: running workers finish and report, nothing new launches.
- **Refill as workers report,** while the budget holds, the queue still has an
  item whose files no open PR of this session touches, and
  `~/.claude/bin/dispatch-room` exits 0. It reads this box's available memory
  and load against `limits.dispatch` at the moment of dispatch; how many run at
  once is that answer, never a count. No room: wait for the next worker to
  report and ask again.
- **A PR cap only when the order or `limits.orchestrate.pr_cap` names one**
  ("hold at eight"; 0 is off). It counts PRs awaiting the user's look: every PR
  this session opened or fixed that is still open and unclaimed — no thread from
  the user, no other session's claim stamp on its branch; merged, closed or
  claimed drops it off. At the cap, stop dispatching; running workers finish and
  report. Below it, dispatch again: one `Monitor`, a `gh` recount every few
  minutes.
- **The list is complete, never a delta.** Post it once there are five PRs, and
  again each time it changes: PR, issue, one line of what, and a `look` column —
  `quick`, or `critical` with the reason from the worker's report (a part left
  undone, something a human must decide, a wide diff). About one PR in three is
  `critical`. Name the stacks and their merge order. The user reviews in batches
  of five to ten; the list serves that sitting and never holds work back.
- **A checkpoint is not a finish.** A worker that stopped with no PR (its own
  budget, the context cap, or a `TaskStop`) leaves its issue in the queue with
  the pushed branch named; the next dispatch for it says to resume from that
  branch, not from `origin/main`.
- **You hold no branch and edit no PR.** The one PR action that is yours is
  opening one from a stopped worker's pushed branch (`gh pr create --head`, no
  checkout). Keep your own reads small; act on reports and on the recount.

## 6. Ending

Nothing running, no branch held, every worker worktree detached. The last
message: the full ready list with stacks bottom-up; issues with no PR and why;
closed-as-done and filed, by number; the spend range. Then the hand-off, then
offer the break, once.

```
/pickup the <repo> review backlog. <n> PRs are open from the <date>
orchestration session; list, stacks and deferrals are in
the state repo's state/global/log/<date>-<repo>-orchestration.md.
Work them oldest-first: threads, conflicts, checks, hand over. Skip any PR
the user has a thread on. Model: sonnet. Effort: medium.
```
