---
name: interrogate
description: Adversarial review that tries to break a change or design and keeps only proven findings.
disable-model-invocation: true
---

# Interrogate

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings; do not apply fixes.

## Frame

The scope is what the user names, else the branch diff from its merge base with the base branch, through the working tree. Restate the intent from the user's message, the commits and the PR description: what the change should do and the problem it solves. Ask the user when it is unclear.

## Fan out

Run Seat and Spawn of `../arena/SKILL.md`, with these changes. Seat n's brief carries `Switch: interrogate reviewers <n>` in place of `arena runners <n>`. Write the scope's uncommitted changes to `.empstack/interrogate/<slug>.patch` and hand them over as the Own checkout rule in `../empstack/references/subagents.md` says. In place of the arena task, deliverable and rationale, give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run, including style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

## Verify

Verify each finding per the **arena** skill's Verify by rerunning its command. Keep it when the output shows a failure that breaks the intent; drop the rest. Merge findings that share a root cause. Copy the repro files of kept findings to `.empstack/interrogate/<slug>/`, then remove the adversaries' worktrees per `../empstack/references/subagents.md`.

Skip arena's Judge and Synthesize: the verdict keeps every verified finding, not one adversary's list.

## Output

Write these headings in the reply's language.

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.
