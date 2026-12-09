---
name: git-interactive-rebase
description: Heuristic methodology for interactive git rebasing, commit squashing, and commit message hygiene.
---

# Git Interactive Rebase

## Objective
Consolidate messy intermediate scratch commits into pristine semantic units before opening pull requests.

## Workflow
```bash
# Rebase the last N commits
git rebase -i HEAD~N
# Change commands from 'pick' to 'squash' or 'fixup'
# Verify history
git log --oneline -n 5
```
