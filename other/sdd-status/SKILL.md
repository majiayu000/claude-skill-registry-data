---
name: sdd-status
description: Show what is done, in progress, waiting or blocked across features, resume unfinished work, or pause cleanly with a note for the next session. Use when the user asks what is left, where things stand, what to do next, "continue", or "pause here".
metadata:
  stage: learn
---

# Status

## Overview (read-only)

1. Read the header of every `spec.md` and `plan-*.md` in `.agents/features/`, and
   the newest report and review of each open plan.
2. Compare with reality: `git status --short`, `git log --oneline -15`, and open
   pull requests if `gh` is available. Point out mismatches, such as a plan marked
   `building` with no changes.
3. Report in groups, skipping empty ones: waiting on the user, in progress, waiting
   for review, ready to start, blocked and on what, recently shipped.
4. End with one recommended next step and the exact request for it.

## Resume

1. Find the open plan and its latest report, review or pause note.
2. Trust what the files record. Do not redo finished work. Check only that the
   tree matches them.
3. For `in-review`, give the user a handoff unless they opened this fresh
   session for review. Never launch a reviewer.
4. Name the resume point, then continue with the skill that owns that step
   only if the handoff is complete or no review is pending.

## Pause

1. Finish or undo the current small step. Start nothing new.
2. Write a "Paused" section in the plan's `impl-N` report: what is done and
   verified, what is half done, the next action, files involved, surprises.
3. Do not commit or push to pause, unless the user asks.
4. Reply with the state of the tree and the request that resumes the work.
