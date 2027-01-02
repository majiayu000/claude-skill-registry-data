---
name: explain-diff
description: Use when the user says "/ecx:explain-diff", "/explain-diff", "what changed here", "walk me through this patch", or "explain this PR".
---

# /ecx:explain-diff

1. Resolve the requested branches, commits, PR base and head, or worktree changes. For an open PR, get them with `gh pr view <n> --json baseRefName,headRefName`. If the user asks about current work without a range, inspect staged and unstaged changes and list untracked paths separately.
2. Start with the diff stat, then read changed files and their callers or tests. Group related changes by behavior. Trace at least one concrete input through the old and new code paths when behavior changed.
3. Explain user-visible effects, interfaces, configuration and migration requirements. Cite code locations and describe what the tests prove. If the evidence came from inspection only, explicitly label runtime behavior as unverified.
4. When the user references another ECX agent's work, consult the relevant handoff or review thread if available. Use the code to confirm any claim before including it.

## Output

```text
Scope: <exact range or local diff>
Summary: <one sentence>
Behavior changes:
- <before → after, observable consequence, file:line>
Compatibility: <impact or none observed>
Verification: <what was run, what was inferred, what remains unknown>
```

## Rules

- Keep read-only. Report untracked contents only if they were actually inspected.
- Explain the change in behavior and why it matters. Avoid restating every diff line.
- Do not infer author intent or test success from commit messages.
- "Are there bugs in this?" is a review, not an explanation: point to `/code-review` (or `/ecx:review-before-push` before a push).
