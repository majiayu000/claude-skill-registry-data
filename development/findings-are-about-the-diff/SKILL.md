---
name: findings-are-about-the-diff
description: "Principle: a finding on text or code that a PR doesn't add or change, and that the PR's change doesn't cause, doesn't block the PR: an old second copy of logic goes to the fix round of the milestone, and each other such finding is a note for the owner. Use when the verifier records a finding, and when the builder gets a finding from the verifier."
---

# findings-are-about-the-diff

## When

A finding on a line of text or code: a finding of the verifier, or a fault that the builder sees in a line of a file that the PR changes.

## Rule

A finding is an old fault when each of these is true:

- The fault doesn't make the PR fail a criterion of the issue.
- The PR doesn't add or change the words or the code that it is on.
- The PR's change doesn't cause the fault: the same fault is there on the PR's base branch. Read the words or the code, and each line that the fault depends on, with `git show origin/<base>:<file>`.

Each finding that isn't an old fault is the PR's, and counts as the skill that found it says. So a fault that the PR's change causes is the PR's, also on a line that the PR doesn't change. For example, the PR changes a caller, and a line that the PR doesn't change now breaks a criterion. Or the PR adds a rule, and an earlier step that the PR doesn't change now contradicts it.

An old fault doesn't block the PR. An old second copy of logic, which is a second copy that the PR doesn't add, goes to the fix round of the milestone. Each other old fault is a note for the owner.

- **The verifier** lists each old second copy below the heading `Copies for the fix round` in the verdict comment, and each other old fault below the heading `Old faults`. No old fault is a finding of the verdict: it has no `factory-cause:` line, and it doesn't make the verdict `fail` or `human`.
- **The builder** changes no text or code for an old fault. It writes each old fault that is no second copy as a `factory-note:` line in the PR body, as the section "Problems you notice" of `work-issue` says. For a finding below the heading `Copies for the fix round`, it writes no `factory-note:` line. For an old second copy that it sees and that no verdict lists, it writes a `factory-note: code standard:` line, in the form that step 4 of `work-issue` gives, which takes the copy to the fix round.

## Why

A PR is judged by what it changes. A fault that was there before the PR is there whether the PR merges or not, so blocking the PR for it fixes nothing, and a fix in the PR goes outside its issue. The fix round of the milestone fixes an old second copy, because a later change of the rule must reach both places. For what the milestone PR does with the other old faults, see [The notes pass](../run-milestone/SKILL.md#the-notes-pass) of `run-milestone`. A fault that the PR's change causes is new with the PR, even on a line that the PR doesn't change, so it stays a finding of the PR.

## Who uses it

The verifier (`verify-pr`) and the builder (`work-issue`).

## How to cite it

Cite it by its name, `findings-are-about-the-diff`, as the section "Principles" of `work-issue` says.
