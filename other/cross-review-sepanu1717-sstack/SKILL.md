---
name: cross-review
description: Stress-test a change or plan in a fresh user-started session and keep only findings proven by a run. Use for a requested second opinion.
disable-model-invocation: true
metadata:
  stage: review
---

# Cross-review

Work only in a fresh session opened by the user. In the author session,
return the brief below and stop. Never launch another session or agent.

The reviewer tries to break a change or a design. A finding survives only when a run
proves it. Report the findings. Do not apply fixes.

## 1. Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base,
through the working tree. State the intent in your own words, from the spec, the
commits and the user's message. Ask when the intent is unclear.

## 2. Hand over

The user can choose another model for the new session. Include this brief
with the actual scope and intent. In the review session, run it yourself.

> Break this change. Scope: `<diff or files>`. Intent: `<intent>`. Prove each finding
> with a run against the real code, such as a failing test, a repro script, or command
> output that shows the wrong behavior. For a plan, probe the current tree. Keep repros
> in your own worktree. Report each finding with a title, the exact command, the output
> it printed, and the output the intent requires. Leave out anything you did not run.
> That covers style, naming and risks that need a future change to matter. No findings
> is a valid result. Do not commit, push or change the original files.

## 3. Verify

Rerun each finding's command. Keep it when the output shows the failure and the failure
breaks the intent. Drop the rest. Merge findings that share a root cause.

Treat the original report as evidence to check.

## Output

The intent, each verified finding with its command and output, and the number dropped
with the reason. Say "no verified findings" when none survive.
