---
name: bugs-hunt
description: Hunt for bugs in one area of trunk code with the review agents, and file what the validator confirms.
disable-model-invocation: true
allowed-tools: Bash(git ls-files *), Bash(git diff *), Bash(git status *), Bash(wc *), Read, Grep, Glob, Agent
---

# Bugs hunt

Point the review agents at existing code. Caps per run: **1,500 lines**, **5 agents**, **5 issues**.

Needs the `core` plugin for `core:file-ticket`; without it, stop and say so.

## 1. Fix the area

`$ARGUMENTS` names it: a directory or some files. With none, ask. The trunk is `GIT_TRUNK` in `.claude/project.env` (default `main`).

- `git status --short -- <area>` and `git diff origin/<trunk> -- <area>` both print nothing: the area is the trunk's code.
- `git ls-files -z -- <area> | xargs -0 wc -l` totals at most 1,500. Over that, offer narrower areas and stop.

## 2. Hunt

Spawn these four in one message, by their full names, and wait for all of them: `review:review-correctness`, `review:review-security`, `review:review-perf`, `review:review-qa`.

Their manifests speak of a change, so each brief says:

- There is no diff and no ticket. The files listed (name them all) are the whole scope: read them, and follow their callers as needed.
- Tag by reachability alone: `important` for a defect a real input or event reaches, `nit` for the rest. No finding is `pre-existing`.
- `qa`: report only inputs traced to a real break. A missing test is not a bug, the change is not a fix, and `simplicity` does not run.
- The run is local: a spike is throwaway and leaves the tree as it was.
- Return `{file, line, area, tag, description}`, each description readable on its own with the input that triggers it, and say apart what degraded the review.

A spike can leave files behind: once they return, `git status --short -- <area>` still prints nothing, or remove what a run added.

## 3. Refute

Merge findings with one root cause, then give every `important` to one `review:review-validator`, in one call, with the same scope lines. With no `important`, skip to the report.

## 4. File

Pass the confirmed findings to `core:file-ticket` as candidates, anchored on their `file:line`, the worst first: at most 5 issues written, creations and folds together. Its confirm and its visibility rule apply.

## 5. Report

The area and its line count; each issue URL; the confirmed findings past the cap; the refuted ones with the validator's reason; the nits, one line each; and any agent that returned no report. A hunt with nothing confirmed files nothing, and says so.
