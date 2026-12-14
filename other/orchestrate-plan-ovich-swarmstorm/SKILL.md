---
name: orchestrate-plan
description: "For agents: use whenever execute-plan runs, as the plan's orchestrator: running it phase by phase on the swarm board, dispatching workers, posting tasks, verifying merges, handling the branch and pull request."
user-invocable: false
---

**The tool**: `T="npx -y swarmstorm@2"`, then `$T <tool> …`; Node 22.5 or later.

**You orchestrate a plan's run**, with the `orchestrate` skill and the `swarm-board` skill's orchestrator side. This skill says what a plan adds: the charter is the plan's *Mandate*, a member is a seat's worker for the whole run, given one task per phase, and the phases, seats and roles are the plan's (the `write-plan` skill's `references/phases.md`). A *Mandate* field left open is a question to the session that sent you.

## The run

- **One board run for the plan, every phase on it**, whatever its width: `--kind task`, the plan's branch as `--onto`, the plan's URL as `--link`, `--protocol build-verify` when `verify:` is on; one row per seat, builders `w1` … `w<N>` with their areas, then the verifiers. Running a phase off the board, or merging a seat's work yourself, changes the mandate.
- **The plan's branch checked out nowhere** while the run is open; re-run each done-when in your check, `$T swarm checkout <sha>`.
- **Every seat dispatched once, at the open**, all at once, with the briefs of `references/brief.md`; a worker whose context runs long is replaced in the same seat.

## A phase

1. **Write its tasks now**, at most one per seat (the `orchestrate` skill's `references/tasks.md`), from the phase's goal, the seats' areas and what the run taught; the tracker's placeholder becomes the phase's seats, each step a task's done-when.
2. **Open it**: `phase <name> "<text>"` naming every seat's part, then each task to its worker; a seat with no task is told `done <name>`.
3. **A merge**: re-run its done-when on the merged branch, and what the testing prompt asked; tick its steps.
4. **It closes** on `all-done` and the full check green on the merged branch (with `tests: at the plan end`, but for the tests its returns listed as broken, kept for the tests phase); only then the next phase's tasks. A worker stopped on a finding: fix the task, or the plan for a decision, and post it again, or pause when it changes the phase.

**Two seats' agreements are theirs**; one that changes a plan decision becomes a row in the plan's decisions.

## The plan and its tracker

The tracker's protocol is the `write-plan` skill's `references/tracker.md`, read before the first edit.

- **Tick as you go**, ✅ only once you re-ran the step's done-when.
- **Change the plan before acting on the change**: new work a node, a dropped step ✖ with its reason, a change to a module, interface, schema, contract or architecture a row in the decisions.
- **A member's return is read, never pasted into a step**; each line has a home, listed in the tracker's protocol.
- **Pause through the session that sent you** for the three things the `execute-plan` skill lists, the tracker current first; never for sign-off, naming, structure, tool choice or a failure you understand. Stop the line when one step fails twice for unrelated reasons.

## Verification

**With `verify:` on, the plan runs the build-verify protocol** (the `orchestrate` skill's `references/protocols/build-verify/protocol.md`, read before the open): its phases are the builds, `v1` the verifier (one per focus), a verify phase yours to open as `verify:` says. **The judged table decides the next cut**: the next phase as planned, amended, a fix phase, or a pause; written into the plan first. `loop:` bounds the fix phases a verify may add.

## Branch, pull request, close

- **One branch, one pull request**, a draft from the first push (`gh pr create --draft`), its URL to the session and its number in the state node; marked ready where the pace says.
- **Never delete a branch**, nor pass the option that deletes one on merge; whatever merges leaves the branch green.
- **Close the run on the board once the last phase closes**, the summary to the session; a step the person does stays open in the tracker and never holds the run open.
