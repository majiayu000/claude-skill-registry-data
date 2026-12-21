---
name: guided-ship
description: Implement, commit, open or update pull requests, and drive checks and reviews to green.
disable-model-invocation: true
---

## Workflow

1. **Inspect state and guard the default branch.** Read `CONTRIBUTING.md`. In parallel, inspect working tree state and open pull requests. If checked out on the default branch before editing code, pause, warn the user, propose a feature branch or worktree following `CONTRIBUTING.md`, and wait for confirmation before switching.
2. **Route entry and implement when needed.**
   - **New task:** Read and run [`implement`](../implement/SKILL.md) with the request and any explicit options, then continue to step 3 once it writes its summary. If `implement` halts without completing, stop without committing or opening a pull request.
   - **Resume without a new task:** Skip completed stages and start at the earliest unfinished stage from live git and pull request state.
3. **Commit changes.** When uncommitted changes exist, run [`commit`](../commit/SKILL.md).
4. **Open or update pull requests.** Run [`pull-request`](../pull-request/SKILL.md) and keep its confirmation pause, linking the step 2 `implement` summary alongside the pull request plan without listing upcoming workflow steps or slash commands.
   - Skip this step when resuming on an already-open pull request with no new commits and no metadata changes.
   - When an already-open pull request has unpushed local commits after a fast-path update or resume, push them via [`push`](../push/SKILL.md) before step 5.
5. **Run the PR loop.** Run [`pr-loop`](../pr-loop/SKILL.md) in the main coordinator across the resulting single pull request or dependent stack (sequentially when creation split unrelated changes into multiple independent pull requests).
6. **Summarize in chat.** Share the pull request link(s), readiness verdict, PR loop report link(s), step 2's `implement` summary if step 4 was skipped, and the next action in a few lines.

## Notes

- Never merge pull requests automatically. Stay a thin coordinator across every stage: route all tracked file edits through `implement` and never read source files to plan edits or edit tracked files directly.
