---
name: go
description: Proceed with the next open step of the current plan under the core principles and all rules. Shortcut for "proceed. mind core project principles and rules". Started by hand; Claude does not start it on its own.
compatibility: Designed for Claude Code
argument-hint: "[extra instruction]"
disable-model-invocation: true
metadata:
  intended-tools: Read, Write, Edit, Bash
  context: inline
  stability: development
---

# Go

Proceed with the next open step of the current plan or task.

- Apply `core-principles.md` and every rule in `~/.claude/rules/` and the project's `.claude/rules/`.
- Stop at owner gates; ask only about decisions that are genuinely the owner's.

$ARGUMENTS
