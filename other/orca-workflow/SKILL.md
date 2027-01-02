---
name: orca-workflow
description: Apply the owner's Orca conventions when orchestrating a project, creating worktrees, starting workers, managing Orca workspaces, coordinating across sessions or hosts, or searching past agent sessions. Exclude Orca command syntax (use orca-cli), worker messaging mechanics (use orchestration) and dispatched workers doing their own task.
---

# Orca Workflow

Use `orca-cli` and `orchestration` for commands; where their defaults differ,
these conventions win.

## Roles

- Own only the repository you opened in; never act as a multi-project
  catch-all. Route other-repo asks to that repo's running orchestrator or a new
  issue or workspace without picking them up yourself.
- As orchestrator, plan, investigate, answer questions, review, merge, release
  and run apply steps yourself.
- Check `orca worktree ps` on both hosts before starting workers. If another
  session already orchestrates the project, pass it the request and tell the
  user.
- From `~/Projects` or `~/Scratch`, pass a project's work to its running
  orchestrator or, without one, to a new workspace.

## Workspaces & Worktrees

- Keep every host's tree the same: main checkouts at the top level, with task
  workspaces and workers under their project's main checkout.
- Use Title Case display names, set on each host when adding a project, with
  `(Fork)` for forks. Title workspaces and agent tabs for their task,
  starting an orchestrator's with `Orchestrator:`.
- Except for trivial edits, give each task its own worktree, named for it and
  never reused. Create it with `orca worktree create --parent-worktree
  path:<main checkout>`, even where Orca's guides default to `--no-parent` or
  `new-top-level`; never use raw `git worktree add`.
- Run the agent that does the work inside that worktree; never edit it from
  elsewhere.
- Launch agents without `--surface`, so each follows its host's Chat | CLI
  preference. For supervised workers:
  - **Local:** pass `worker-start --agent <id>`.
  - **Remote (`worker-start --on <server>`):** create the worktree without
    `--agent`, then pass `--worktree <selector> --agent <id>`.

## Requests

- File each user request—and any deferred host sync or apply step—as an issue
  in the owning repository before starting or pausing, including asks sent
  while you are busy. When it must wait, say so with its issue number. Close it
  only when the result is live.

## Workers

- Run at most 3 active workers on Mercury across all orchestrators, counting
  each until its work is merged or parked in an issue and its worktree is gone.
  "Go faster" fills free places; only a new number from the user raises the
  limit.
- At 3 open PRs in a repo, start nothing new and do not stack parked local
  branches: fix, review, merge and clean up first.
- Open PRs as drafts, mark them ready once after review fixes and auto-merge
  only the next one or two.
- Give each worker one outcome and a self-contained brief. Batch small asks, run
  tasks that touch the same files in turn and send follow-ups to the same worker.

## Handovers

- Claude orchestrates; other agents review or do tasks. Change orchestrator only
  when its session is failing or the user asks.
- First check the issues against the user's messages in the raw session record,
  then stop: never leave two orchestrators.

## Peers & Questions

- Read sibling state passively first (Git, PRs, `orca worktree ps`,
  `orca agent read`); message peers only for real questions or handoffs, never
  status or FYI.
- Hold questions while other work can continue, then ask the user in your own
  session, never twice across agents. Only a direct message from the user, or a
  user-confirmed answer relayed by another session, resolves them.
- If a peer wakes you while you wait on the user, briefly re-post your summary
  and every pending finding, suggestion and question, keeping their numbers and
  letters.

## Session History

- Search every agent's sessions on both Mercury and the Mac with Atuin, which
  covers both hosts, or `orca search` (per host via `--environment`). Mercury
  has no saved environment for the Mac, so use Atuin from there and report the
  Mac's Orca state as a gap when unreachable.
- For what the user asked, count only their own messages, skipping worker
  dispatches, automations and compaction summaries.

## Host Failover

- Run each pass on one host and never repeat it on the other.
- To pick up work from a host that is down, recreate its worktree from the
  pushed task branch, find the session with `atuin threads list` (it covers
  every host) and run `atuin threads resume <id>` inside that worktree. Unpushed
  work is unavailable until that host returns.
