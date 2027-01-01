---
name: maintain-formal-verification-skill
description: Update formal verification after the code changes, rerun it, and tell model drift from code bugs.
disable-model-invocation: true
---

# Maintain a formal verification skill

Upkeep for a verify skill that `/empstack:create-formal-verification-skill` generated, or any project-local skill that runs a model checker, prover or code-level verifier against named code. That skill handles changes made while using it; this one handles changes that skipped it: merges, edits made without it, drift across many commits.

## Outcomes

Give each check one, and say which:

- **in sync**: no change since the sync commit alters what the check describes, and it passes.
- **updated**: the code changed, the verification now describes the new code, and it passes.
- **bug**: the verification describes the current code, and the code breaks the property. A finding about the code, not drift.
- **blocked**: the check could not be brought back in line or could not run. Say exactly why.

A check can be both updated and bug.

## Edit scope

Edit only the verification: models, driver code, property files, and the verify skill. Leave product code alone unless the user asks. When a property fails on the current code, report it and keep the property and the model as strong as they were. Put verification updates in a change of their own, separate from any product fix.

## Steps

1. Find each verify skill by what it does, since it has no fixed name. Take the one the user named, else each one you find. None → stop and point at `/empstack:create-formal-verification-skill`. For each check, collect the property, the covered code, bounds and assumptions, the command, and the sync commit. No sync commit recorded → use the last commit that changed the verification files, and say so.
2. Run each check once before changing anything, and record the result. A failure now can be drift or a bug; judge it after the rerun.
3. Diff the covered files from the sync commit to now and read each commit message. A covered function that was renamed, split or moved is still covered. New code that touches the guarded state, such as a new writer of the same fields, counts too. Sort each change:
   - **No effect** on anything the verification describes. Judge this against the model or its driver code, not the commit message.
   - **Shape changed**: an indivisible step is now two, a branch came or went, a check moved, a new path reaches the guarded state, a value's range changed. The model or driver code must change.
   - **Promise changed on purpose**, with evidence in the change (doc comment, tests, changelog, commit message). The property must change; cite the evidence.
   - **Promise may be broken**: the code changed and nothing says the promise did. A failure that follows is a bug candidate.
4. Update from the code, never shaped by what makes the check pass. Each changed part again points to code a reviewer can open, and one indivisible step in the code stays one step in the verification. Change a property only for a promise changed on purpose, writing down the old wording, the new wording and the evidence. Keep the bounds unless the change makes them wrong; a bound that must shrink goes in the report.
5. Rerun each check.
   - Pass → break the new code the way the property guards against, such as removing a new check or reordering a new step, confirm the check catches it, then drop the break.
   - Fail → replay the counterexample against the real code, step by step. A step that cannot happen in the code means the verification is wrong: fix it and say what was wrong. Every step can happen → bug: name the commit that introduced it, tell the counterexample as steps in the code's words, and state the harm in one sentence. A cheap test or repro that shows it goes in the report as evidence, not into product code.
6. Update the verify skill: covered code, commands, bounds, assumptions, and the sync commit, set to the commit you checked. A blocked check keeps its old sync commit; say so. Then follow the verify skill once as the next agent would, to confirm its steps still run.

## Report

For each check:

- the outcome, and the commits you read;
- what changed in the verification and why: the code changed shape, or the promise changed on purpose (with the evidence);
- the rerun result, and the break that showed the updated check can still fail;
- each bug in plain words: counterexample steps in the code's words, the harm, the introducing commit;
- what the verification still does not cover, including new code it should.

Say outright which failures were drift in the verification and which were bugs in the code. A check that passed before the update and fails after had its old pass on a stale description.
