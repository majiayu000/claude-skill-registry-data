---
name: orchestrate
description: "Use when the user delegates a cenci issue or PR to Fable or Astra. Coordinate sandboxed work, answer routine questions from refinement through merge and pull, and report cenci improvements."
compatibility: Requires cenci and an interactive Claude Code or Codex session.
argument-hint: "[issue|pr] <number> [goal and constraints]"
user-invocable: true
model: fable
allowed-tools: Read, Grep, Glob, AskUserQuestion, Bash(git worktree list:*), Bash(git status:*), Bash(git remote get-url:*), Bash(gh issue view:*), Bash(gh pr view:*), Bash(gh pr list:*), Bash(gh pr checks:*), Bash(cenci status:*), Bash(cenci pipeline plan-check:*), Bash(cenci babysit status:*)
---

> **Client dispatch**: In Codex, read `codex-runtime` and `orchestrate/codex.md`, execute that native procedure, and do not continue into the Claude procedure below.

# Coordinate a cenci run with Fable

Use this temporary bridge when the user delegates a workflow, for example
`/cenci:orchestrate issue 42 through merge and pull`. Leave ordinary single-skill
requests with their existing workflow. Fable owns this conversation. Keep the
normal models, reviewers and permissions of the workflows it coordinates.

Read `project-core`, `shell-rules` and `subagent-safety`. Resolve the project and
apply `references/coordinate.md` to `$ARGUMENTS`. Route every question or
confirmation for the user, including recovery, through `AskUserQuestion`.
If unavailable, return the proposed answer and blocker.

For **Open a worker**, use the installed helper and approved access choice.
Follow the shared instructions and use tmux for any stage that can arm
`babysit`. This direct PTY example is for refinement only.

```bash
bash "${CLAUDE_PLUGIN_ROOT}/skills/orchestrate/scripts/open.sh" claude standard
```

Give the worker the **L stories** rule with every refinement and planning
request, including lean runs that can continue without a prompt.
In the verified Claude input, issue `/cenci:refine 42 Apply orchestrate L stories.` or
`/cenci:address-review 73` as appropriate. Finish refinement before starting
a separate planning session. Give constraints after the sizing sentence.

**Claude implementation.** A plain attended launch can grant human approval.
Verify that the worker's installed `implement` supports coordinated launches
before sending anything. Recheck ownership and `cenci pipeline plan-check <id>`
before every handoff, including recovery.

* For `none` with no existing work, send
  `/cenci:implement 42 --orchestrated=new Apply orchestrate L stories.`.
  Let an authorized lean run continue in place. Keep the sizing check even
  for tickets that appear trivial.
* For `resume` or `stale`, require `cenci pipeline plan-check <id> --require-authorized`
  to succeed for the same file. Use its full 64-character lowercase hex
  `plan.authorizedSha256` in
  `/cenci:implement 42 --orchestrated=<sha256> Apply orchestrate L stories.`
  in a fresh session. Leave the stale-plan premise check in force.
* On a hold, missing authorization or changed plan, stop and present the
  current plan for review. Only the human may run `cenci dispatch approve <id>`
  from an attended session. Check for an existing dispatch before resuming.
  A chat answer cannot release the hold. Hand off ambiguous plans, pending
  input, re-planning, failures and unsupported versions through their native
  recovery paths. Never send a bare implement command or change attendance.
