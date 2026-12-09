---
name: git-amend-last-commit
description: Heuristic methodology for safely amending recent unpushed commits with clean Conventional Commit messages.
---

# Git Amend Last Commit

## Objective
Update recent commit messages or append minor formatting tweaks to HEAD before pushing upstream.

## Rules
- Use `--no-edit` when solely updating staged file modifications:
  `git commit --amend --no-edit`
- Never amend commits already pushed to shared protected branches without explicit consensus.
