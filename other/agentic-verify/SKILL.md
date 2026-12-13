---
name: agentic-verify
description: Check that a finished task really meets its goal, with an independent checker that gets the task and the result but never the builder's own claims of success. Use before reporting a non-trivial task as done (a feature, a fix, a migration, a release, a data change), when another agent or a teammate says work is done and you are asked to confirm it before a ticket, task or release is closed, and when the user asks to verify, double-check or confirm that something works. Not for reviewing code style or finding bugs in a diff, and not for one-line changes.
allowed-tools: Read Write Bash Glob Grep
user-invocable: true
metadata:
  author: 23blocks
  version: 0.1.0
---

# agentic-verify

Whoever did the work should not be the one who says it works. An agent that has just finished a task believes its own summary; a checker that reads that summary believes it too. This skill hands the task and the result to a checker that never sees the claims, and lets it decide from evidence.

## 1. Write the brief

Write the brief to a file (for example `.verify/<task>-brief.md`; keep that folder out of git). Use [reference/brief.md](reference/brief.md). It holds only:

- **The task** as the person asked for it: their words, plus the "done when" criteria. If there are no criteria, write them from the request and mark them as yours.
- **Where the result is:** repository and branch or commit, changed paths, URL of the running thing, records or files it produced.
- **How to run it:** the commands to build, start and test, and anything the checker must not touch (production data, other people's sessions).

Leave out: your summary, your test output, your reasoning, the conversation, and words such as "fixed", "works" or "all tests pass". If the brief says it works, the check is worthless.

## 2. Hand it to a fresh checker

Pick the first that is available:

1. **A subagent with a clean context** (Claude Code `Agent` tool or equivalent). Give it the instructions in [reference/checker.md](reference/checker.md) and the brief, nothing else.
2. **A new session**, when there are no subagents: pass this skill's `reference/checker.md` followed by the brief as the prompt of `claude -p` or `codex exec`, run in the result's folder.
3. **Another agent**, when you run in AI Maestro or a team has a checker agent: send the brief as a message. See [reference/ai-maestro.md](reference/ai-maestro.md).

Do not answer the checker's questions with claims ("it passed for me"). Answer with facts it can verify (a path, a command, a URL).

## 3. Act on the verdict

The checker answers `PASS`, `FAIL` or `CANNOT CHECK`, each criterion with its evidence.

- **FAIL:** fix what it found, then write a new brief and check again with a new checker. After two failed rounds, stop and report both verdicts to the person.
- **CANNOT CHECK:** the brief lacks something (access, a running instance, test data). Supply it, or tell the person which criterion stays unchecked and why.
- **PASS:** report the task as done with the checker's evidence, not your own summary.

Report the verdict as it is, including the criteria the checker could not check. Never turn `CANNOT CHECK` into done.

## When not to use it

A check costs a second run of work. Skip it for one-line changes, questions, drafts the person will read anyway, and work the person checks themselves right away. Use it where a false "done" is expensive: shipped code, data changes, releases, work another person or agent will build on.
