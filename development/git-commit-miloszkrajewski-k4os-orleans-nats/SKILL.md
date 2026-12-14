---
name: git-commit
description: Analyze staged git changes and propose a brief Conventional Commit message (no emojis), committing only after user approval.
argument-hint: "[optional notes on intent]"
disable-model-invocation: true
allowed-tools: Bash(git --no-pager status:*), Bash(git --no-pager diff --staged), Bash(git commit:*)
---

## Context:

- Current git status: !`git --no-pager status`
- Current git diff: !`git --no-pager diff --staged`

Analyze the staged changes above and write a commit message. Use present tense and explain "why" something changed, not just "what".

## Format

Conventional Commits, no emojis (release-please derives versions from them):

```
<type>: <concise_description>

<optional short body explaining why>
```

Types: `feat`, `fix`, `refactor`, `docs`, `style`, `test`, `perf`, `chore`, `build`, `ci`.

## Brevity

- Subject line: imperative, lowercase after the type, under ~72 characters, no trailing period.
- Add a body only when the "why" is not obvious from the subject. Keep it to a few lines or short bullets; skip file-by-file listings.
- Do not add `Co-Authored-By` or other attribution lines unless the user asks.

## Output:

1. Show summary of changes currently staged
2. Propose the commit message
3. Ask for confirmation before committing

## Critical Rules:

- **DO NOT auto-commit** - wait for user approval, and only commit if the user says so
- **NEVER `git reset` staged changes** - staged changes represent intentional work-in-progress
- If confused about staged changes, ask the user rather than resetting/cleaning up
- Treat all staged changes as the user's intentional work unless explicitly told otherwise