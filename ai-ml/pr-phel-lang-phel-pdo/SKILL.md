---
description: Use to push the branch and open a PR with a label.
argument-hint: "[issue-number]"
disable-model-invocation: true
allowed-tools: "read, edit, shell(git *), shell(gh *)"
---

# Create PR

1. Add missing user-facing changes to `## [Unreleased]` in `CHANGELOG.md`.
2. `git push -u origin HEAD`.
3. Title: `<type>(<scope>): <short description>`, under 70 characters, type from the branch prefix.
4. Body, under 15 lines: what changes and why, how it was tested, and `Closes #<n>` when there is an issue.
5. `gh pr create --assignee @me --label <label>` with one of `bug`, `enhancement`, `documentation`, `dependencies`.
6. Report the URL.
