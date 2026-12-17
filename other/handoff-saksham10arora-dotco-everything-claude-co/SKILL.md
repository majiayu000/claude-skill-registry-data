---
name: handoff
description: Use when the user says "/handoff", "hand this to Claude", "hand this to Codex", or "pass this task to the other agent".
---

# /handoff

1. Identify the task, what the user approved, and who should pick it up. Run `git status --short --branch` and `git rev-parse HEAD` in the relevant checkout when applicable.
2. Read the relevant diff and run or inspect the smallest useful verification. Record what was actually tested and its result. Mark unverified claims and failing checks explicitly.
3. Write a self-contained brief using the template below. Include the repo, branch or worktree, relevant paths, expected behavior, a reproduction when relevant, and the exact first action. The recipient should know what to do without opening any background notes.
4. If the user requested a handoff to a named Claude or Codex recipient, send the brief with ECX agent mail. Use the installed checkout's `agent-sync/sync.py` and the correct sender identity. Pass the brief on stdin with `python3 <ecx>/agent-sync/sync.py send --from <sender> --to <recipient> --thread <task-slug> -`. Reuse an existing task thread where appropriate. If the user requested a draft, the recipient is unclear, or mail is unavailable, return the brief as a draft. Report the delivery receipt if sent.

## Output

```text
Task: <goal and acceptance criteria>
Checkout: <repo, worktree, branch and commit>
Changes: <what is done and where>
Verification: <commands and observed results>
Constraints: <user approvals, boundaries, and files to leave alone>
Next action: <first actionable step and outstanding problems>
Delivery: <thread and message ID, or draft with the reason>
```

## Rules

- Treat agent replies as evidence and suggestions. User authorization controls scope.
- Exclude credentials, personal notes, and unrelated diffs. Prefer the smallest actionable code excerpts.
- An agent mail receipt confirms delivery to the mailbox. Confirm receipt by the other agent only if they reply.
