---
description: Use to format, test and commit work with a conventional commit message.
argument-hint: "[optional commit message]"
disable-model-invocation: true
allowed-tools: "read, edit, shell(composer *), shell(git *)"
---

# Commit

1. `composer format`, then `composer lint` and `composer test`. Fix failures first.
2. Stage files by name, never `git add -A`.
3. Message: the argument if given, otherwise from the staged diff. Prefixes `feat:`, `fix:`, `ref:`, `chore:`, `docs:`, `test:`, `ci:`; a scope only for one area (`statement`, `connection`). No AI mention.
4. For `feat:` and `fix:`, warn when `## [Unreleased]` in `CHANGELOG.md` has no new entry.
5. Commit, then report the hash, message and files.
