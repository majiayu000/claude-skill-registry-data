---
name: mnc-review
description: 'Review a change against the brief, the project''s own rules and common bugs: correctness, tests, security, performance and readability, with findings by severity. Use before merging, or when the user asks for a review.'
---

# Code review

> Department: **Review, release and memory** · Phase: `review` · Part of [Agent MNC](https://github.com/Amon20044/agent-MnC)

## Procedure

1. Read the brief and the diff (`git diff main...HEAD`). Check the diff does what the brief asks and nothing else.
2. Read the project's rules (AGENTS.md, CLAUDE.md, GEMINI.md, CONTRIBUTING, lint config) and check the diff against them.
3. Look for, in order:
   1. correctness: edge cases, off-by-one, null and empty, time zones, concurrency, error paths;
   2. tests: does a test fail without the change?
   3. security: input handling, auth checks, secrets, injection;
   4. performance: N+1 queries, work in loops, missing pagination;
   5. design: run `mnc-principles` on the diff (coupling, cohesion, KISS, SOLID) and check new code against `libraries.md`;
   6. readability: names, dead code, comments that lie;
   7. docs: public changes have doc comments, README and changelog updates (`mnc-tech-writer`).
4. Write each finding with file and line, severity (blocker, major, minor, nit), why it matters and a suggested fix.
5. Save to `.mnc/evidence/review.md`. Blockers must be fixed before `mnc-verify-done`.

## Rules

- Review the code, not the author. Explain the why.
- If unsure, say so and propose a test that would settle it.

## Log it

Run these after the work, so the ledger and the event log stay true:

```bash
mnc event review review "review done"
```

If `mnc` is not on your PATH, use `python3 ~/.mnc/bin/mnc.py` (Windows: `py %USERPROFILE%\.mnc\bin\mnc.py`).
