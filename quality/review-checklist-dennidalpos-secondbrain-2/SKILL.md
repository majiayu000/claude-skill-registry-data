---
name: review-checklist
description: Reviews a diff against a short checklist. Use when asked to review a change, a branch or a pull request.
---

# Review checklist

Read the repository's AGENTS.md first: its rules are part of the checklist.

- Correctness: does the diff do what the request says, including edge cases and error paths? No crashes on input from outside the program.
- Scope: does it change anything the request did not ask for? New dependencies need approval.
- Tests: is new behavior covered, and were the repository's formatter, linter and tests run? Secret-like or personal samples in tests are built so scanners do not match them.
- Safety: secrets, personal paths, input from outside the program, destructive operations, files written outside their intended place or without a backup.
- Consistency: version numbers, changelog and documentation change together with the code they describe; generated files are regenerated, not edited by hand; copies the repository keeps in sync stay in sync.
- Report findings ordered by severity, each with the file and line, and say what you did not check.
