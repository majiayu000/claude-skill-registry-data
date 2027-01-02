---
name: handoff
description: Use when the user says "/ecx:handoff", "/handoff", "hand this to Claude", "hand this to Codex", or "pass this task to the other agent".
---

# /ecx:handoff

1. Identify the task, what the user approved, and who picks it up. In the relevant checkout run `git status --short --branch` and `git rev-parse HEAD`.
2. Read the relevant diff and run or inspect the smallest useful verification. Record what was actually tested and its result. Mark unverified claims and failing checks explicitly.
3. Write a self-contained brief with the template below, dated today. Reference commits, specs and files by path or hash instead of pasting them. Tell the receiver to check the branch and any PR state before acting, since things may have moved. Save the brief to a file (in the vault's `inbox/` or the repo's scratch area) and send the path, not a shell-quoted copy.
4. Deliver it when the user named a recipient:
   - **Another Claude Code session:** `SendMessage` to it (find it with `ListAgents`). An idle session starts a turn with the message; add `notify_when_idle: true` to hear when it is done.
   - **Codex:** ECX agent mail, which the watchdog wakes Codex for: `python3 <ecx>/agent-sync/sync.py send --from <you> --to codex --thread <task-slug> "Handoff brief: <path>. Read it and start with its Next action."`. Reuse an existing task thread where one fits. Don't wake Codex yourself as well: the watchdog already does, and a second wake fires twice.
   - Return the brief as a draft when the user asked for a draft, the recipient is unclear, or delivery is unavailable.

## Output

```text
Task: <goal and acceptance criteria>
Date: <today>
Checkout: <repo, worktree, branch and commit>
Changes: <what is done and where>
Verification: <commands and observed results>
Constraints: <user approvals, boundaries, and files to leave alone>
Next action: <first actionable step and outstanding problems>
Delivery: <session or thread and message id, or draft with the reason>
```

## Rules

- Treat agent replies as evidence and suggestions. The user's authorization sets the scope.
- Leave out credentials, personal notes and unrelated diffs.
- A mail receipt or a sent message confirms delivery, not reading. Say it was read only when the other agent replies.
