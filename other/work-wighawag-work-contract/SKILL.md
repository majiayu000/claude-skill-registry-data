---
name: work
disable-model-invocation: true
description: "Router over this repo's work/-contract skills: ask which skill or flow fits your situation. The index you reach for when you can't remember which of setup / to-spec / to-task / build-spec / drive-tasks / one-shot / merge-prs / orchestrate / triage-observations / review / promote / surface-questions / answer-questions / capture-signal to use."
---

# Work (the router)

The other workflow skills are **user-invoked** (`disable-model-invocation: true`), so the agent will not surface them for you on its own. _You_ are the index. This skill is that index: it names the work/-contract skills and the flow between them, so you don't have to remember them all.

A **flow** is a path through the skills. Most work travels one **main flow**; the disciplines are cross-cutting and get composed _by file-path load_ from inside whichever skill is running (never by model auto-invocation). That file-path composition is how a user-invoked skill composes another user-invoked one here.

## The main flow: idea to built

1. **`setup`** (onboard / adopt the contract): onboard ANY repo onto the `work/` contract (scaffold an empty one OR migrate a populated one — auto-detected depth). Run once per repo, before the rest of the flow. Composes `to-spec` / `to-task` to convert existing material. **NOTE the boundary with `from-idea`:** `setup` is the bare "put this repo on the contract" act with no specific idea in hand; if you are starting **from a raw idea** you want captured as a spec, reach for the **`from-idea`** on-ramp instead (it RUNS `setup` for you, then `to-spec`). Empty-vs-populated is NOT the discriminator (setup handles both) — the discriminator is whether you are holding an idea to spec.
2. **`to-spec`**: turn the current conversation plus codebase understanding into a spec file in `work/specs/ready/`. The LAUNCH snapshot, not maintained.
3. **`to-task`**: task a spec (or plan/design doc) into independently-grabbable, file-based tasks (`work/tasks/`), using tracer-bullet vertical tasks.
4. **Build the ready tasks. Pick the conductor:**
   - **`build-spec`**: the DEFAULT, no runner needed. A Ralph loop over one tasked spec on its own local branch: each iteration is a fresh agent that builds ONE task test-first, runs the gate, gets one read-only review, commits on the spec branch and starts the next. `main` keeps its behaviour until someone merges the spec branch. Works with spawned sessions, subagents, or a human pasting the prompt by hand.
   - **`drive-tasks`**: the SUPERVISED conductor. Drive a board of ready tasks to exhaustion, build each with `dorfl do task:<slug> --isolated`, review the diff yourself, merge, repeat. Requires the dorfl CLI. You are present.
   - **`orchestrate`**: the META conductor, one rung ABOVE `drive-tasks`. Survey the WHOLE tree (observations / ideas / specs / tasks / needs-attention), advance every autonomous rung, batch the genuine judgement residue to the human, fill gaps until tasks are READY, then delegate building to `build-spec` (or `drive-tasks` in a runner repo). Reach for this when you want "figure out what to work on AND drive it", not just "build the already-ready tasks".
   - **`one-shot`**: the UNATTENDED conductor, for when there is no runner CLI. You hand it ONE goal and leave; it bootstraps the repo if needed, authors the specs, tasks them, builds/gates/reviews/lands each task, decides the reversible calls itself and RECORDS them (ADRs, `## Decisions` blocks), parks only what it must not decide alone, and ends with a handover report. Every rung runs in a fresh agent, and each spec is built by a `build-spec` loop on its own branch. It spans steps 1 to 5 of this flow by itself.
5. **Land the resulting PRs efficiently (optional, `propose` mode):**
   - **`merge-prs`**: the batch-LANDING conductor. Starts where a build left an OPEN work PR: review the open PRs, partition them into conflict-free clusters (disjoint file-sets), gate each cluster's combined tip ONCE, then merge the cluster; PRs that don't cleanly combine fall out to their own gate. The sibling of `drive-tasks` (which builds+merges one task at a time) for when a `run`/CI/`drive-tasks` burst left a PILE of PRs to land in as few gate runs as possible. Requires `gh` + a GitHub arbiter in propose mode.

## On-ramps

A starting situation that generates work, then merges onto the main flow.

- **A GOAL (or a whole new project) stated in one sentence, that you want driven to landed code while you are away**: **`one-shot`** (above). One shot, but structured: same contract, same gates, and a decision journal so a night's unattended work is auditable in ten minutes. The discriminator against `from-idea` is ambition (`from-idea` clarifies and stops at a spec); against `build-spec` it is scope (a goal to decompose, not one tasked spec); against `drive-tasks` it is substrate (no `dorfl` CLI); against `orchestrate` it is presence (`orchestrate` batches questions to a human who is sitting there, `one-shot` decides and records, parking only what it must not decide alone).
- **A raw project idea, from scratch**: **`from-idea`**. The from-scratch entrance to the main flow: clarify a raw idea just enough to be spec-worthy, then sequence `setup` (onboard the `work/` contract) and `to-spec` (synthesize the idea into a spec in `work/specs/ready/`), landing on step 2 of the main flow ready to task. The thin orchestrator over the front door; it does NOT grill the idea (that is `grilling`) and is not itself the spec-producer (it calls `to-spec`). Pick `from-idea` when you hold an IDEA; pick bare `setup` when you just want a repo ON the contract (either works on an empty folder — the idea is the discriminator, not emptiness).
- **Observations piling up in `work/notes/observations/`**: **`triage-observations`**. Drain the inbox one note at a time, investigate each against current reality, recommend an outcome, the human decides, execute. Promotes notes into tasks/specs/ADRs (composes `to-task`) or directly deletes them (`git rm` / `dorfl drop`).

## Cross-cutting disciplines (model-invoked, so the agent may also reach for these itself)

- **`capture-signal`**: the REFLEX. The moment you NOTICE something off the current task's path (drift, a recurring failure, surprising external behaviour, an out-of-scope opportunity, a decision worth recording), record it into the right `work/` bucket before it evaporates. The INVERSE of `triage-observations`.
- **`review`**: the adversarial review discipline for any `work/`-protocol artifact (task, spec, code-vs-its-task, captured note). Emits a verdict; the caller routes it. Composed by `drive-tasks` / `orchestrate` / the review gate.
- **`surface-questions`**: GATHER the open-judgement residue for ONE item and EMIT questions; write nothing. The advance engine's surface-question rung (or the no-runner manual path). Composes `review` / `to-task` unchanged.
- **`promote`** (human-invoked): the pre-promotion checklist. Judge ONE staged item (`tasks/backlog/` / `specs/proposed/`) — review + freshness + pool-readiness — and emit promote / keep-staged / drop. Writes/moves nothing; the human or the runner's `promote` verb does the move. The staging→pool review-gate discipline.
- **`answer-questions`** (human-invoked): the read-side mirror of `surface-questions`. Walk the open `work/questions/` sidecars, DRAFT answers to the factual ones for the human to ratify (cited to evidence), DEFER the genuine-judgement ones with context + a suggested default. Proposes; never finalises — the human is the clock.

## What this system deliberately does NOT have

There is **no issue tracker and no label state-machine** — their job is done by `work/` files and folders-as-status:

- a feature's north-star doc is a **spec file** (`to-spec`), not a tracker epic; buildable units are **task files** (`to-task`), not tracker issues.
- signal triage is **`triage-observations`** over the `work/notes/observations/` inbox plus folders-as-status plus the autonomy gate, not a label workflow.
- onboarding a repo is **`setup`**, not a tracker integration.

General engineering disciplines that are NOT part of the `work/` contract — `grilling`, `domain-modeling`, `codebase-design`, `diagnosing-bugs`, `tdd`, `prototype`, `handoff`, `improve-codebase-architecture`, `resolving-merge-conflicts` — are complementary: use them alongside these skills whenever the work calls for them.

## Note for autonomous runners

`dorfl` execution does NOT load these `SKILL.md` files. It assembles its prompt from the vendored `work/protocol/` docs in-band. These skills are for the INTERACTIVE / orchestrating agent. A discipline that must reach the autonomous worker (e.g. TDD) belongs IN-BAND in the task body / CLAIM-PROTOCOL, not in a skill the CI worker can't see.
