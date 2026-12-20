---
name: figure-it-out
description: 'Use when non-trivial work should run a matched playbook to verified real-surface completion, or a bespoke workflow when none fits. Not for remote, credential changes, deploy, or irreversible changes outside a selected playbook whose outcome the initial request covers.'
---

# Figure it out

Autonomy: Within the requested scope and this skill's authority, decide routine details from evidence, act and verify without asking permission. Ask only when a material decision cannot be inferred or a required checkpoint applies. Respect read-only limits and explicit stops.

Non-trivial work goes wrong when the agent improvises: invented commands, a second convention beside the repo's own, a green checkmark standing in for the thing the user will actually touch. This skill prevents that. You classify the task against the 23-playbook index in `references/playbooks.md`, run the one playbook that fits end to end, and prove it on the real product the user will use. When no playbook fits, you design the smallest bespoke workflow that could satisfy a falsifiable success predicate and prove that instead. Either way the run leaves a reviewable trail.

Everything here happens locally in the working tree, where version control is the rollback unless the selected playbook's hosted outcome is part of the initial request. For a requested routine hosted action (a push to a verified non-main, non-default, unprotected feature ref, requested PR/MR creation or update, or requested feedback reply or resolution), load `references/routine-writes.md` once before the first such action and proceed without a second approval prompt, staying at the verified target and head; on drift discard the stale payload, rebind and reverify in scope, reading back an ambiguous result before any retry. Releases, deployments, acquiring, exposing, or changing credentials, branch or worktree deletion, merges and landing, destructive or irreversible actions, new fork creation, and other excluded actions stay gated: preview the exact action and consequence and get explicit approval before it. Ordinary use of an already authenticated client, without acquiring, exposing, or changing credentials, is not gated under this clause. Approval for an excluded action authorizes no other action.

## What you need before starting

The task itself, including the falsifiable success predicate when you suspect no playbook will fit; the real product the result must be verified against, and the tools available; optionally a `playbook-name`, one of the 23 names in `references/playbooks.md` (a valid explicit name wins; otherwise you infer it from the requested outcome); and optionally any existing playbooks or prior workflows worth considering alongside the index.

## Matching the task to a playbook

Select exactly one playbook per requested outcome from the index, classifying by the requested outcome rather than an isolated keyword, and state the rationale (independently requested outcomes may yield ordered names, as the trail below allows):

- unknown cause → `investigation`; defect → `bug-fix`; measured slowness → `perf-issue`; iterative metric improvement → `hillclimb`;
- live-process evidence → `runtime-forensics`; event or span chronology → `trace-forensics`;
- new behavior → `feature`; behavior-preserving restructuring → `refactoring`; throwaway question-answering build → `prototype`; reference-image parity → `visual-parity`;
- agent skill creation → `authoring-a-skill`; model or system measurement → `eval`;
- watching a changing process until a supplied terminal condition → `watch-for` (mode until);
- release or deployment → `shipping`; one delegated unattended objective → `autonomous-run`;
- independently owned units with dependency-aware dispatch → `cloud-task-orchestrator`;
- a complete plan derived, implemented, reviewed, and shipped under approval → `autoshot-full`; ordered layers implemented bottom-up against layer contracts → `autoshot-stack`;
- prior work resumed by reconstructing completed, pending, and blocked state → `session-pickup`; stopping at a consistent boundary with a recorded handoff → `pause-safely`;
- required outcomes spanning dependency-ordered phases → `multi-phase-plan`; worktree and branch inventory with approved disposal → `worktree-cleanup`; a reviewed pull request opened against a base → `opening-a-pr`.

When the classification is genuinely ambiguous, state the competing outcomes and stop rather than silently choosing the cheaper contract. An invalid or unmatched name changes nothing: report it with the 23 valid names and the unmatched outcome. When no playbook fits at all, proceed to the bespoke workflow below; and when a playbook turns out to fit after bespoke work already started, stop the bespoke workflow and defer to the playbook rather than duplicating it.

## Running the matched playbook

State the selected playbook, its concrete target, and its real-surface done check before changing anything. Inspect the repository or running system just enough to identify its existing commands and conventions; never invent a command or establish a second convention. Then execute the playbook's required actions as defined in `references/playbooks.md`: the host's native primitive for agent, worktree, or PR operations when one exists, otherwise the repository's established git operation for worktrees, the host agent dispatch mechanism for workers, and `gh` for PR workflow.

At each hosted action branch, proceed per the routine-writes load above for routine actions the initial request covers, and preview each excluded or irreversible action with its exact consequence and wait for explicit human approval before it. Run the playbook's stated done check after all integration. When it fails, keep repairing within scope or return the precise failure. Compilation, a worker report, a checked box, or source inspection never substitutes for the required real-surface observation.

## Designing a bespoke workflow when none fits

Define a falsifiable success predicate first: a check that can fail on the real product, never a tautology. A predicate that cannot fail stops the run until a real one exists. Then design the smallest workflow that could reach it, naming each lever, script, command, probe, or local artifact, with its input and its expected output. State the rollback path for every local artifact the workflow will write before writing any of them.

Build and run each lever in order, recording the command, the real output, and whether it advanced the predicate. When a lever's output contradicts its expected output, record the contradiction and stop advancing: revise the lever or the workflow and re-run from the changed step. Verify the predicate against the real product at the end, never a mock or proxy. When the required operation has no established mechanism, report the unavailable operation as blocked rather than inventing a command, API, path, or peer-skill dependency.

## Prove it on the surface the human uses

Reproduce a defect on the same surface the human uses before theorizing about its cause. For UI work, read the repository styling guidance first, measure the affected boxes before changing code, and reuse the existing source of truth for UI, data, and tokens instead of adding a parallel registry. Keep flag-gated changes additive with inert defaults so the flag-off path stays unchanged. Follow-ups update the existing PR instead of opening a duplicate, and scratch artifacts never ship in it.

## Recovering without pretending

A failed check or a predicate that fails on the real product keeps its failing observation in the trail: repair the source, rerun the same real-surface check, and roll local artifacts back along their stated rollback paths when the target is left worse than found. Never claim done while the check is red. If an unexpected reversible mutation occurs, restore the last known consistent local state before returning. An unauthorized remote action, or an excluded or irreversible action without its required approval, stops the run before it, with the exact blocked action and its consequence named. Partial execution ends as reported work, never as done: the completed actions or the failed lever, the current target state, the failed check, and the next executable action.

## What you hand back

A reviewable trail with `status` (`done`, `blocked`, or `failed`). A playbook run carries the selected `playbook` (or the ordered names for independently requested outcomes), its concrete target, the `actions` completed, the `verification` naming the real product exercised and the observed result for each playbook, and the `approval` record of each remote action performed under the initial request or separately approved (action, verified destination, read-back), or the exact pending excluded action. A bespoke run carries the falsifiable predicate, the bespoke workflow with each named lever, the real output of every lever run, and the final predicate verification result, verified or not verified. Add `next-action` only when blocked or failed. `done` holds only when every selected playbook completed with its real-surface done check passed, or the bespoke predicate is verified on the real product.
