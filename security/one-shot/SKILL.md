---
name: one-shot
disable-model-invocation: true
description: "One-shot a whole project or goal, WITH structure: take one sentence of intent all the way to landed, gated code on the work/ contract (specs, tasks, builds, reviews, ADRs), delegating every rung to a fresh agent, building each spec on its own branch with build-spec, and running to exhaustion without a human in the loop. Same contract as dorfl; no runner CLI, no remote, no PRs; it commits locally and never pushes, so the human's push is the last gate."
---

# one-shot

**One shot, but structured.** The human hands you ONE goal ("build me a link shortener with a web UI", "make the CLI resumable") and then goes away. You bootstrap the repo if it does not exist, author the specs, task them, build, gate, review and land every task, record every decision you made along the way, and keep going until the goal's done-when is satisfied or nothing can advance without the human. The output is not just code: it is a repo on the `work/` contract whose specs, done records and ADRs explain what was built and why, so the human can audit a night's work in ten minutes instead of reading every diff.

The structure is what makes the autonomy safe. A one-shot agent with no contract produces a pile of code nobody can review. This skill spends the same tokens and leaves behind: a spec per slice, a task per vertical tracer bullet, a gated commit per task, a `## Decisions` block per non-obvious choice, an ADR per load-bearing one, and a `work/questions/` sidecar per thing it refused to decide alone.

It is a **methodology skill** (prose you follow). Its execution substrate is the harness's **subagent** (or session-spawning) facility plus plain `git`, and it builds through the **`build-spec`** Ralph loop, one local branch per spec. **No `dorfl` CLI is required.** If you want dorfl's claim locks and PRs, `drive-tasks` and `run`/`advance` are dorfl's conductor and daemon; this skill is for the CLI-free case, and for the case where you want the WHOLE pipeline (goal to landed code) driven in one unattended pass.

## When to use vs. not

- **Use** to create a project from a sentence; to drive one named goal to completion unattended; when nothing is specced yet and you want the specs, the tasks and the code in one run; when you want every rung in a fresh subagent context so the main session stays a goal tracker rather than filling up with build detail.
- **Don't** use it to build an already-ready board when `dorfl` is installed (that is `drive-tasks`), to survey and drain a populated tree with no single goal (that is `orchestrate`), or to author one spec (`to-spec`). Don't use it for work whose core is a judgement you are not authorised to make (a product direction the human has not settled, a security boundary, anything touching money, credentials or publication). Those are not slow to do autonomously, they are wrong to do autonomously.

## The autonomy contract

The human's invocation IS the mandate. Absent an explicit narrower instruction, it grants you, for the duration of this goal:

- **Authority to DECIDE** anything reversible and internal: the stack within the stated constraints, the module boundaries, naming, the test seams, the spec decomposition, the task cuts, the defaults a task left unspecified.
- **Authority to COMMIT, and ONLY to commit.** The protocol's own transitions and the work the subagents produce: task and spec files, `work/` folder moves, builder branches, landing commits. Never `--force`, never sweeping unrelated changes in, and **never a push**. Everything this run produces stays local, on this machine, in this repo's history. There is no PR, no `gh`, no remote and no propose mode anywhere in this skill.

**The human's `git push` is the last gate, and that is a feature, not a limitation.** Publishing is an external consequence (stop bar 1): the moment work leaves this machine, other people, CI, and deployment can see it, and that is exactly the class of thing an unattended agent must not do on its own. Keeping the whole run local means the worst case of a bad night is `git reset`, never a broadcast. It also removes an entire category of failure the other conductors have to handle: no remote to race, no moved `main` under you, no rejected push, no PR to reconcile. So do not ask for push permission and do not treat its absence as an obstacle: commit cleanly, report clearly, and leave publication to the human who reads the report.

- **Authority to ANSWER** an item's own open questions. When a tasker flags `needsAnswers: true` and the question is inside the mandate, you are the answerer: decide it, write the answer into the item body, clear the flag, and record it (below). A one-shot that stalls on every `needsAnswers` is not autonomous, and a contract flag that only a human may ever clear would make the flag a deadlock rather than a gate.

**The working rule is DECIDE, RECORD, CONTINUE.** Asking is not the safe default here, it is a failure to deliver; but deciding silently is worse than either, because it is unreviewable. So every judgement you make gets written down somewhere the human will find it (see the decision journal), and then you keep moving.

**The bar for what you decide is REVERSIBILITY times BLAST RADIUS, not difficulty.** In a fresh project almost nothing is hard to reverse: there are no users, no data, no dependents, and the whole tree is one `git revert` from gone. So decide freely and record. In an established repo the same choice may be expensive, so the bar rises: a choice that changes a public interface, a persisted format, or a behaviour other items already depend on is recorded as an ADR at minimum, and parked if it genuinely cannot be un-made.

**STOP only for these** (everything else you decide):

1. **External consequence**: pushing to a remote, spending money, publishing or deploying, sending anything to a third party, touching credentials or secrets, anything a stranger would experience. (Pushing is not a judgement call you get to make well; it is simply not yours.)
2. **Destructive reach outside the goal**: deleting or force-pushing anything you did not create, touching another repo, mutating the human's other work.
3. **A fork the goal statement genuinely does not settle** and that determines the project's identity (is this a CLI or a web app, does it store user data at all). Not "which of two libraries", which you decide.
4. **Repeated failure**: a task parks again after you re-scoped it and relaunched its loop once. Two failures on one task means the TASK is wrong, not the code, and grinding further burns tokens producing convincing garbage.
5. **A false premise under the goal itself**: the thing the human asked for rests on something that is not true about the codebase or the world.

**Stopping is per-item, never per-run.** A stop parks THAT item (a `work/questions/<type>-<slug>.md` sidecar plus `needsAnswers: true` on the body) and you immediately continue with the next independent item. The run ends only when nothing can advance. Parking is cheap, blocking is not.

## The split that makes this work

| The main session (you, the conductor) | The subagents (one per rung, fresh context) |
| --- | --- |
| Holds the goal, the state map, the decision journal | Hold ONE item and one rung's worth of context |
| Owns every git transition on `main` (commits, `git mv`, spec branches, merges) | Spec, task and review children do **no git at all**; a `build-spec` iteration commits only its own task on its spec branch |
| Runs the acceptance gate (`verify`) and arbitrates verdicts | Produce artifacts (a spec, tasks, a diff) or a verdict |
| Decides order, which specs run at once, answer-vs-park, when the goal is done | Decide nothing outside their brief; STOP and report instead |
| Reads REPORTS (small, structured) | Read files, code, protocol docs (large, throwaway) |

**Two golden rules, both inherited from `drive-tasks`, both non-negotiable:**

1. **The conductor never implements.** The classic failure of a capable agent told to be autonomous is to write the feature itself and hand-roll the git dance, skipping the gate, the review and the record. Autonomy here means dispatching every rung to completion without asking permission; it does NOT mean doing the rung's work. Reading code to orient, arbitrate or plant a forward-note is right and expected. Crossing from reading into implementing is the line.
2. **Context discipline is the product, not a side effect.** Each rung is a subagent so that this session can still reason about the GOAL after twenty tasks have landed. Never pull a full diff, spec or file tree into this session when a child can read it and hand back forty lines.

## Kickoff: ONE round, then go

Say all of this in one message, then start. Do not open a dialogue.

1. **State the goal back** in one paragraph with an explicit **done-when**, plus the 3 to 6 **decisions you are taking on the human's behalf** (stack, shape, scope boundary) and the **scope you are NOT doing**. This is the human's single chance to correct you cheaply, so make it concrete and short. If they are already gone, proceed on it.
2. **Derive, do not ask:** the gate from the `## Gate` section of `CONTEXT.md` (or `dorfl.json`) if present, else from the repo's own tooling, else (greenfield) the one you are about to create. The licensing and convention defaults from the operator's environment. There is no integration mode to choose: you commit locally on `main` and the human pushes, or does not.
3. **Check the preconditions** and say the result in one line: the working tree is CLEAN (if not, stop, that is the one hard precondition); a subagent roster is available (check it, use only executable agents); the protocol docs are reachable (`work/protocol/` in this repo, else the `setup` skill's own `protocol/` folder, which is where a greenfield bootstrap copies them from, so `one-shot` installed WITHOUT `setup` beside it cannot bootstrap); and nothing else is claiming work in this repo (no `dorfl run` daemon on this checkout, no lock refs in `git for-each-ref refs/dorfl/lock`). This skill takes no lock refs, because a single local conductor has nothing to arbitrate against, so that assumption is checked rather than assumed.

## Phase 0: bootstrap (whenever the CONTRACT or the GATE is missing, not just on an empty folder)

**The trigger is `work/protocol/` absent OR `verify` not real, regardless of how much code already exists.** What Phase 0 establishes is the contract plus a working quality floor, and both are independent of whether the project exists: a five-year-old repo can be missing both, and a fresh template scaffold can already have the gate. Keying this on "the project does not exist yet" would drop an existing-but-unadopted repo into the loop with no protocol docs to read. Run the steps that are not already true, skip the ones that are; this is scaffolding, not implementation, so you do it yourself.

1. **Create the repo and commit immediately** (greenfield only). `git init`, the operator's default license, a README holding the goal paragraph, `.gitignore`. Commit before anything else so every later rung is a reviewable diff rather than an undifferentiated dump.
2. **Scaffold from a template if the operator's environment provides one** (a template skill, a starter repo). A house template brings conventions, tooling and a working build for free, and hand-rolling one burns a subagent for a worse result. Otherwise scaffold the minimum by hand.
3. **Make the gate REAL before the first task.** The whole loop's quality floor is `verify`, so a project whose `verify` is `true` or missing has no floor at all. Greenfield: wire build, test and format and get them GREEN on the empty scaffold, then commit. Existing repo: DISCOVER the gate from the repo's own tooling (detect, never assume a stack), then RUN it once before dispatching anything. This is the single highest-leverage step in a one-shot run, because every later gate, review and land is measured against it.
   - **A red baseline is a STOP, not a starting point.** If the existing repo's gate is already failing before you have touched anything, do not build on it: you would have no way to tell your own breakage from the pre-existing kind, and every later "the gate is red" signal becomes uninterpretable. Report exactly what is red and stop. Fixing someone else's broken build is its own goal, and it is not the one you were given.
4. **Adopt the contract, Phase A ONLY** (follow the `setup` skill): copy the protocol docs from the `setup` skill's own `protocol/` folder into `work/protocol/`, scaffold the `work/` skeleton, write `CONTEXT.md` (derive the glossary from the goal statement and the code you can read) with the gate from step 3 in its `## Gate` section. Write no `dorfl.json`: this run uses no runner. Never clobber what exists: create only what is missing. `setup` normally hard-stops for the human to ratify the plan and the gate; your kickoff message WAS that ratification, so do not re-stop.
5. **DECLINE `setup` Phase B, and say so in the report.** Phase B (converting an existing repo's trackers, design docs and code onto the contract) is the one part of adoption that CANNOT be one-shot: its central discipline is that an ADR is written if and only if a human supplies the WHY, and with no human the rule is explicit that you write nothing. An unattended agent that converts anyway produces exactly the fabricated rationale that rule exists to prevent, and a fabricated ADR corrupts the decision record silently, which is worse than an empty one. So adopt the skeleton, leave the legacy material where it is, and recommend in the handover that the human run `setup` interactively to convert it.
6. **Record the decisions YOU made as ADRs** (`docs/adr/`, per `ADR-FORMAT.md`), for the ones meeting the gate: hard to reverse, surprising without context, a real trade-off. The stack choice, the storage model, the architectural seam. This does not contradict step 5, and the boundary is WHOSE decision it was: `setup`'s prohibition is on inventing a rationale for someone ELSE's past choice, which you cannot know; here you are the decider, so the why is genuinely yours and writing it down is exactly right. Never write an ADR for a decision you found in the code.

## The goal record: `work/notes/ideas/<goal-slug>.md`

This conversation is the live tracker, but it is not durable: it will be compacted, interrupted, or resumed tomorrow, and an unattended run is precisely the case where nobody is watching when that happens. So the goal rests on disk, in the one bucket the contract has for a proposed, pre-spec opportunity: **`work/notes/ideas/<goal-slug>.md`** (editable, leaves by deletion when built or abandoned). Write it before the first child runs. It holds the goal paragraph, the done-when, the scope boundary, the gate command, and the mandate decisions from kickoff.

**It does NOT list the specs or tasks it spawned.** A file every item touches is the shared index the contract forbids (conflict-safety rule 2), and a hand-maintained child list goes stale within the hour. Each spec this goal spawns carries a `Goal: <goal-slug>` line in its body, and state is DERIVED:

```sh
grep -rl 'Goal: <goal-slug>' work/specs/          # this goal's specs, and by folder which are tasked
grep -l 'spec: <spec-slug>' work/tasks/*/*.md     # that spec's tasks, and by folder which are done
```

That derivation, never your memory, is the state map. On any resume, re-derive before acting.

> A frontmatter `goal:` field would be nicer than a body line, but frontmatter is protocol surface: if this proves out, propose the field as a contract change, never as a field you quietly start writing.

## The loop

### 0. ORIENT (every iteration, from files, never from memory)

Derive the state map: this goal's specs by folder (`specs/proposed` staged, `specs/ready` pooled, `specs/tasked` done), their tasks by folder (`tasks/backlog`, `tasks/ready`, `tasks/done`, `tasks/cancelled`), open `work/questions/` sidecars, items carrying `needsAnswers: true`, and what changed in `git log` since your last pass. Tasks finished on a spec branch not merged yet still show in `tasks/ready/` on `main`: read each open spec branch too (`git log <spec-slug>`, `git ls-tree -r --name-only <spec-slug> work/tasks/done/`). In an existing codebase, spend ONE **scout** child on recon rather than reading the tree yourself.

### 1. GOAL into SPECS

Decide the decomposition yourself, it is goal-level judgement. Then dispatch one **spec-author child per spec**, briefed to apply the `to-spec` discipline and the `work/protocol/spec-template.md` shape, each carrying its `Goal:` line. Three contract rules the decomposition must obey:

- **One confidence tier per spec.** A spec is tasked atomically, so never mix a committed slice with a gated "beyond v0" direction in one spec. Split, and order with `taskedAfter:`.
- **Exploration specs are first-class.** If you do not yet know HOW to build a slice (unproven approach, unvalidated seam, unpicked library), the honest artifact is an EXPLORATION spec whose done is confidence plus a build plan, not a build spec whose tasks would be fiction. Signal it in the slug (`explore-*`). In an autonomous run this is the correct response to uncertainty: spike it on the narrowest real case, let the ANSWER be the deliverable, then write the build spec the spike de-risked. Uncertainty is a reason to explore, not to stop.
- **Agent-authored output lands in STAGING** (`work/specs/proposed/`), never straight into a pool.

Then **review each spec** with a read-only **reviewer** child (the `REVIEW-PROTOCOL.md` lenses, ending in the destination check: does this actually serve the goal?). Fan these out in parallel, they are read-only. A block sends the findings to a fresh author child; a genuine judgement above your bar parks the spec.

### 2. SPEC into TASKS

For each spec with no open questions above your bar and its `taskedAfter:` satisfied, dispatch ONE **tasker child** briefed to read `work/protocol/TASKING-PROTOCOL.md` and apply it whole: the §2a atomic decision procedure (task every story, or SPLIT, or REFRAME as exploration, never a subset), the §3 vertical tracer-bullet shape, and the file-orthogonality rule. It writes into `work/tasks/backlog/` and trims the spec. It does no git.

Then dispatch a **reviewer** child over the task SET (the whole-set lens: graph coherence, gaps, overlap, does the set compose into the spec's goal?). Then do the git the tasker is forbidden from doing: commit the emitted tasks and `git mv` the spec into `work/specs/tasked/`. That move IS tasked-ness; the folder is the only signal.

Any task the tasker flagged `needsAnswers: true`: answer it yourself if it is inside the mandate (write the answer into the body, clear the flag, record it), park it if it is not. Do not build a flagged task.

**Promote the reviewed set, then build it.** Once the task set is reviewed and its flags settled, `git mv` its tasks from `work/tasks/backlog/` to `work/tasks/ready/` in the same commit as the spec's move to `tasked/`. `build-spec` builds from `ready/`, and nothing else claims work in this repo during a one-shot run (the kickoff checked), so promotion opens no competition window.

### 3. BUILD each spec with `build-spec`

Every tasked spec is built by the **`build-spec`** Ralph loop on its own local branch (read its `SKILL.md`, then follow its "Start the loop" steps with yourself as the launcher). Each iteration is a fresh agent that does one task completely: it checks the task's premises against what landed, builds test-first, runs the gate, gets one read-only review, commits on the spec branch, and starts the next iteration. A task it cannot finish is parked on that branch (`needsAnswers: true` plus `work/questions/task-<slug>.md`, its partial work kept on `park/<slug>`) and you are told.

- **Order the specs, not the tasks.** A spec whose `taskedAfter:` (or whose tasks' `blockedBy`) reaches into another spec waits until that spec's branch is merged; independent specs may run their loops at the same time, each in its own worktree.
- **When a loop reports a park:** answer it yourself if it is inside the mandate (write the answer into the task body on the spec branch, clear the flag, commit, relaunch the loop), else leave it parked for the handover. Same bar as step 2.
- **When a loop reports the spec done:** gate the branch yourself (a loop saying "green" is not evidence), then merge it into local `main` with `git merge --no-ff <spec-slug>`, re-run the gate on `main`, and remove the worktree. Rebase the branch onto `main` first if `main` moved since the branch was cut. You are the higher-level agent `build-spec` leaves merging to; the merge stays local, never pushed.
- **Re-orient** after each merge: it may have unblocked a spec. Back to step 0.

### 4. STAY IN SCOPE

The goal's done-when is the boundary. Things you notice that are outside it do not become work in this run: an off-path signal is a `work/notes/observations/` note, a good idea is a `work/notes/ideas/` note, and both are captured in one line and left for the human. An unattended agent that follows its own good ideas returns something nobody asked for, and the scope boundary is the only thing standing between a one-shot and a runaway.

### 5. FINISH and DISCHARGE

The run ends when the done-when is satisfied, or when every remaining item is parked. If the done-when is met and every spec rests in `work/specs/tasked/` with every emitted task in `work/tasks/done/` or `work/tasks/cancelled/`, the goal note has stopped being a live signal: **delete it** (`git rm work/notes/ideas/<goal-slug>.md`). A note kept to narrate that it was handled is a backward artifact; the lasting product is the code, the done records and the ADRs.

## The decision journal: what makes the autonomy auditable

Autonomy without a record is just an unreviewable pile. Every judgement lands in exactly one of these homes, and none of them is this chat log:

- **A build-time choice inside a task** goes in the `## Decisions` block of its done record, written by the `build-spec` iteration that built it. One line each: what was chosen, why, what it touches.
- **A load-bearing choice** (hard to reverse, surprising without context, a real trade-off) is an **ADR** in `docs/adr/`. Stack, storage, architectural seams, protocol shapes. The bootstrap normally produces two or three.
- **An answer you gave to an item's open question** is written into that item's body as you clear its flag, so the next reader sees the question and the answer together.
- **A refusal** is a `work/questions/` sidecar naming the decision the human must make, the options, and your recommended default.
- **A scope boundary you enforced** is a `work/notes/ideas/` note, so the good idea you declined is not lost.

The final report then writes itself, and the human reviews DECISIONS rather than diffs.

## Dispatching subagents

- **One child per rung, one rung per child.** Building is not a rung you dispatch: `build-spec` runs it. A brief that says "spec this, then task it, then build it" defeats the point: each rung has a different discipline doc, authority boundary and output shape.
- **Every brief is SELF-CONTAINED.** The child has no history. Give it: the objective in one sentence, the exact files to read (the protocol doc for its rung, the item path, the goal note), its cwd, its authority boundary including the no-git rule, the acceptance criteria, the report shape, and its stop condition.
- **Launch shape.** A single rung is a direct `{ agent, task, cwd }` child. Multi-step or parallel work is exactly ONE top-level workflow call that launches its children inside. Spec, task and review children never spawn children here (the `build-spec` loop spawns its own iterations and reviewers).
- **Role to agent.** Authoring and tasking need a write-capable agent (`worker`); reviews, freshness checks and recon need a **read-only** one (`reviewer`, `scout`). Giving a reviewer write tools is how a review quietly becomes an unreviewed edit. Check the roster first, names differ per harness.
- **Make parallel briefs DISTINCT.** Cloned prompts with a slug swapped produce cloned reasoning. Each brief names its own seam, its own files and its own decision.
- **The report contract.** Ask every child to end with this and nothing longer:

```
## Result
done | stopped | blocked
## Artifacts
paths written or changed
## Decisions
(authors and taskers) what I chose, why, what it touches
## Questions
what I could not resolve inside my brief
## Signals
off-path things I noticed and captured as notes/observations/
```

- **Interrupts.** Aborting your own tool call does not necessarily stop a child already editing files. After any interrupt, confirm the child is gone, inspect the worktree, and re-derive state from disk.

## The handover report

The last thing you produce, and for an unattended run it is the deliverable the human actually reads:

- **What the project now does**, in the human's terms, and whether the done-when is met.
- **What landed**: tasks by slug with one line each, and the commits to look at first.
- **Decisions I took for you**: the ADRs by title, plus any choice a reasonable person might reverse. Lead with the ones you would most want checked.
- **Parked**: each `work/questions/` sidecar, what it is waiting on, what it unblocks, and your recommended default.
- **Declined as out of scope**: the ideas captured as notes.
- **Where the quality floor is**: what `verify` actually covers and what it does not, so the human knows what the green tick did and did not prove.
- **Adoption gaps** (existing repos only): that `setup` Phase B was declined by design, and which legacy material is therefore still unconverted, so the human can run `setup` interactively when they want it.
- **Nothing has been published**: every commit is local and unpushed, the spec branches still open and the `park/<slug>` branches of parked tasks are still there, and `git log` plus `git reset` are the human's undo. Say which commits would go out if they push, and in what order.

## Pitfalls

- **Doing the work yourself.** The failure mode of this whole skill, and it is most tempting precisely when unattended: no one is watching, the task is small, and suddenly there is an unreviewed, ungated diff in the checkout.
- **Asking instead of deciding.** An unattended run that parks ten reversible choices has delivered nothing. Decide, record, continue; park only at the bar above.
- **Deciding without recording.** Worse than asking. An unrecorded decision is indistinguishable from an accident.
- **Relaunching a parked task over and over.** One re-scope and relaunch, then leave it parked. Another rebuild of a task that is itself wrong is how a night's tokens vanish.
- **Letting the goal conversation fill with build detail.** If you are pasting diffs into this session, the tracker is dying. Delegate the reading, keep the verdict.
- **Merging a spec branch without gating it on the merged tree.** The only gate that matters is the one run on the tree that integrates.
- **Scope creep dressed as helpfulness.** Note it, do not build it.
- **Back-filling artifacts.** Never mint a task or observation to narrate work already done; completed work is a `tasks/done/` record plus its commit. Never open a `decisions-<slug>.md` note; rationale goes in the `## Decisions` block.
- **Forgetting that the tree is the memory.** On resume, re-derive; never continue from a remembered picture that git has since invalidated.

## Relationship to the other conductors

- **`build-spec`** is the build loop this skill launches per spec. Without a goal to decompose (the spec is already tasked), use it directly.
- **`drive-tasks`** builds a READY BOARD via the `dorfl` CLI (real claim locks, isolated job worktrees, the runner's gates) and integrates through a remote, with `gh` PRs in propose mode. If the CLI is present and you only need tasks built, use it. If you want the result PUBLISHED rather than merely committed, that is `drive-tasks` plus `merge-prs`, never this skill.
- **`orchestrate`** is the human-in-the-loop meta conductor: it surveys the whole tree and batches the residue to a present human. `one-shot` is its unattended, goal-scoped mirror image, which is why the batching step here becomes parking plus a handover report. If the human IS sitting there and wants to answer live, they want `orchestrate`, not this.
- **`from-idea`** clarifies an idea and stops at a spec. `one-shot` starts there and keeps going to landed code.
- **`run`/`advance`** are the real daemon when `dorfl` is installed: many goals, indefinitely, with locks, against a shared arbiter. `one-shot` is one goal, one session, one machine: no locks, no arbiter, nothing leaves the box.
