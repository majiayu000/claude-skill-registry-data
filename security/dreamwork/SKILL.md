---
name: dreamwork
description: Plan GitHub Issues or a Milestone with the human, implement and council-review them autonomously in T3 Code worktrees, and deliver a CI-green, bot-reviewed pull request for human UAT and merge. Use only when the user explicitly requests Dreamwork in T3 Code.
disable-model-invocation: true
---

# Dreamwork

**Invocation:** Start only when the user explicitly requests this workflow.

Dreamwork requires the T3 Code host and its thread, worktree and orchestration tools.
If they are unavailable, say so and stop.

Dreamwork is a T3 Code procedure built from skill instructions, Markdown and JSON.
There are no scripts, daemons, schedulers or extra MCP servers. Discussing,
configuring or editing this skill does not start a run.

It is project-agnostic. Every project fact (gates, services, commit rules, labels,
pull request settings, UAT checklist inputs) comes from the repository's `AGENTS.md`
and the documents it references, resolved through the
[project contract](resources/manual/project-contract.md). Never carry a default
toolchain or folder layout from another project. The issue tracker is always GitHub
Issues on the repository's GitHub remote; see [issues](resources/manual/issues.md).

## Shape of a run

```text
Plan (GitHub Issues, Milestone, blockedBy) ──► council plan review
  ──► HUMAN GATE 1: approve the proposal (approval_hash)
  ──► scoped GitHub Issue/Milestone writes; run branch at base_commit
  ──► per issue (parallel along the dependency graph):
        implement ─► reviewer ⇄ repair ─► final council (>= min_score) ⇄ repair ─► stage on run branch
  ──► if any issue parked: pause on run branch and notify human (unblock or approve partial delivery)
  ──► final sweep on merged tree (final gates + fresh Reviewer cross-issue code sweep)
  ──► land on captured branch + tick verified issue checkboxes + issue summary comments
  ──► PR delivery (Draft-first):
        open as Draft ─► draft CI green (Draft CI repairs: Implementer + Reviewer, stay Draft)
        ─► mark Ready ─► wait for ready-stage CI and review bots (e.g. Copilot)
        ─► one batched repair pass (Implementer ─► Reviewer ─► Council >= min_score)
           ─► demote to Draft when Draft CI exists ─► push once ─► Draft CI green ─► mark Ready again
  ──► HUMAN GATE 2: PR UAT, approval and merge (Ready, CI-green, bot-clean PR)
        (human PR change requests go through Ready-stage PR repair;
         --yolo opts out of Gate 2 and merges when CI, bots and branch protection allow, never --admin)
```

The human is the bottleneck and appears only at the start (Gate 1) and the end
(Gate 2: the Ready PR, or the delivered report for an audit). Between the two gates
the run never waits for them: decisions inside approved authority are made and
logged, and anything outside it parks the affected issue while independent work
continues. If any issue parks, the run pauses on the run branch before landing or
opening a PR so no incomplete work lands and no review-bot tokens are spent on an
incomplete PR. See [autonomy](resources/manual/autonomy.md) and the full
[workflow diagram](resources/manual/workflow.md).

## Requests

Accept natural language and `plan <goal or selector>`, `resume <run-id>`,
`status [run-id]` and `stop <run-id>`. With no actionable goal, report status.

A selector is one or more GitHub issues (`#42`, or a parent tracking issue whose
sub-issues form the run), a milestone (`milestone "<name>"`), labels (`label <name>`;
several mean their intersection), or a fresh goal that becomes draft issues. Adding
`--yolo` sets `yolo: true` in `run.json`: it opts out of Gate 2 (human PR UAT) so
Dreamwork merges the Ready PR normally or with GitHub auto-merge once CI, required
review bots, threads and branch protection allow, never with `--admin` (see
[merge policy](resources/manual/pull-request.md#merge-policy)).

```text
$dreamwork plan #42
$dreamwork plan #42 #43 #57
$dreamwork plan milestone "Reconnect hardening"
$dreamwork plan label mvp
$dreamwork plan reconnect handling --yolo
$dreamwork audit the codebase for security problems; report only
```

Read manuals when their stage starts, not all up front:

| Manual                                                   | Read before                                                                |
| -------------------------------------------------------- | -------------------------------------------------------------------------- |
| [workflow diagram](resources/manual/workflow.md)         | inspecting the full Mermaid flowchart of every stage, loop and pause path  |
| [configuration](resources/manual/configuration.md)       | resolving role targets, or first-run onboarding when no config file exists |
| [project contract](resources/manual/project-contract.md) | planning; it lists the facts to resolve from `AGENTS.md`                   |
| [issues](resources/manual/issues.md)                     | selecting, drafting or writing GitHub issues, milestones and labels        |
| [autonomy](resources/manual/autonomy.md)                 | approval, and any mid-run decision                                         |
| [council](resources/manual/council.md)                   | plan review, final review, PR repair review or amendment review            |
| [verification](resources/manual/verification.md)         | writing the gate plan                                                      |
| [records](resources/manual/records.md)                   | writing or reconciling run state in local state                            |
| [role briefs](resources/manual/role-briefs.md)           | any delegation                                                             |
| [sweep and landing](resources/manual/uat.md)             | final merged sweep, landing, partial-run pauses, PR UAT or audit delivery  |
| [pull request](resources/manual/pull-request.md)         | PR delivery after landing: Draft CI, Ready bots, repair loops and merging  |

Children receive the [child contract](resources/manual/child-contract.md) and their
brief, not these Architect manuals.

## Roles

- **Architect**: the active session. Owns plan, local records, every GitHub write,
  dispatch, Tier A/B amendments, run branch, landing and PR delivery. Never accepts
  its own work, never closes a finding, never edits product code.
- **Researcher**: read-only investigation with distinct scopes; may run in parallel.
- **Implementer**: one writer per issue in its own T3 worktree. Owns code, tests and
  required product docs, and responds to findings. Also fixes merged-sweep findings,
  CI failures, verified review-bot findings and human PR change requests
  (`ci_repair` mode).
- **Reviewer**: one fresh delegate per repair round. Runs the gates on the exact
  candidate in its own worktree and owns its findings. Also runs the final merged
  sweep (final gates plus cross-issue code review on the combined diff).
- **Council**: two or three seats on different model families. Reviews the plan
  before Gate 1, each issue's reviewer-accepted candidate before staging, Ready-stage
  PR repairs (Copilot, ready-stage CI and human PR findings), and Tier B amendments.
  Code reviews enforce per-seat `council.min_score` (default `9/10`). Read-only.

Children never spawn agents, merge, push, publish or open PRs, and stay read-only
on GitHub issues, milestones and pull requests.

## Invariants

- Exactly two human gates: Gate 1 (plan approval) and Gate 2 (PR UAT, approval and
  merge on the Ready PR, or report delivery for an audit). Gate 1 approval grants
  standing authority for scoped GitHub Issue and Milestone writes, landing verified
  work onto the captured branch, pushing the PR branch, Draft-to-Ready PR delivery
  and CI/review-bot repairs. It never grants merging (unless `--yolo` is explicitly
  requested), releases or other publication.
- Run records never enter Git. Plans, snapshots, receipts, decisions and logs stay
  in git-ignored local state (`.agents/dreamwork/<run-id>/` by default). The
  captured branch only ever receives reviewed product commits. Durable summaries go
  to GitHub: one summary comment per landed issue and the Dreamwork PR summary
  (which includes the UAT checklist and evidence).
- Between gates, never block on the human. Park and continue (autonomy manual).
  Only out-of-authority decisions or human-only inputs (secrets, physical actions,
  taste) need them. If any issue parks, the run pauses on the run branch before
  landing or opening a PR and notifies the human to unblock parked work or approve
  partial delivery. Stay quiet on GitHub mid-run.
- Never merge with pending or failing checks or unresolved review-bot threads.
  Never use `--admin`, bypass branch protection or dismiss reviews, even with
  `--yolo`.
- Fallback targets come only from the approved config snapshot. Never improvise a
  provider, model or option.
- Only the role that raised a finding (or the council, under its dispute rule)
  withdraws or verifies it. The human decides findings escalated on parked issues or
  PR review.
- Product edits invalidate review. A changed candidate needs fresh review.
- One Architect per run. Competing Dreamwork runs targeting the same captured
  branch block execution until reconciled.

## 1. Plan (interactive)

1. Resolve configuration, running the onboarding wizard when no config file exists,
   and call `orchestrator_capabilities` once per thread (again only after an error).
   Validate every configured target, including fallbacks; mark unavailable ones in
   the plan. Do not validate the Architect. A catalog listing does not prove the
   account's entitlements or quota, so offer an optional read-only live ping of
   the role targets and council seats during onboarding, and optionally again
   before Gate 1 (configuration manual).
2. Check the GitHub entry preconditions (GitHub remote, authenticated `gh`, T3 issue
   tools); stop and report the fix if one fails (issues manual). Resolve the project
   contract from `AGENTS.md`. Ask only about missing or conflicting facts, one at a
   time with a recommendation, and offer the exact `AGENTS.md` text that would
   settle them.
3. **Clean up before you start.** T3 Code settles a thread when its linked PR
   merges, so an earlier run's post-merge cleanup may never have run. Before
   creating any run state, list leftover run branches (`dreamwork/<run-id>` by
   default), temporary worktrees and `<local_state_dir>/<run-id>/` directories of
   earlier runs whose status is terminal (`completed`, `partial` or `abandoned`).
   Never include an active, paused or awaiting-merge run, or one competing for the
   current branch. A run whose records stop short of terminal although GitHub
   shows its PR merged is not swept; offer `resume <run-id>` to finish its closure
   first. Orphan run branches or worktrees with no readable run status are never
   swept automatically: list them separately and leave them untouched unless the
   human confirms each one. Offer the human one-step cleanup of the list and delete
   only on their yes (records manual, retention).
4. Capture the initiating checkout, repository identity, branch ref and full HEAD
   as `base_commit`. That branch is the landing destination and PR head branch.
   Never infer a default or upstream branch. A detached checkout needs an explicit
   destination. For a delivery run with PR delivery (the default), if the captured
   branch equals `pr_base_branch`, stop during planning before Gate 1 and ask the
   human to switch to a feature/worktree branch or name the feature branch to open
   the PR from, so delivery never blocks mid-run.
5. Establish outcome, kind (`delivery` or `audit`), constraints, non-goals and
   acceptance. Resolve the selection on GitHub (issues, milestone, labels or a
   parent's sub-issues) with its native `blockedBy` dependencies and `### Dependencies`
   body sections, and confirm any informal `Blocked by #N` links with the human. A
   fresh goal gets draft issues (and a draft milestone per phase if needed) in the
   local `plan.md`. Nothing is written to GitHub before Gate 1.
6. Investigate directly or with Researchers in parallel. Pin evidence to revisions;
   separate facts, inference and gaps.
7. Write the plan in local state: goal, research, ordered issues with dependencies,
   acceptance, per-issue scope (initial paths plus declared boundaries for
   autonomous growth), gate plan and preflight inventory, automation of human-only
   checks, PR UAT checklist per issue, and the run branch name. Walk each user
   journey end to end (entry, exit, adjacent destinations, every adapter or
   transport) when deriving scope. Flag issues too broad for one review cycle and
   propose a split.
8. Give every leaf issue a GUARDS-compatible body (issues manual, issue body
   shape): `### Files` for existing paths it modifies, `### Owns` for paths it
   creates, and `### Dependencies` mirroring its `blockedBy` links, so the
   milestone can also run through `plugin-agy-guards` without triage. Existing
   selected issues get a planned body edit; never invent a path to fill a section.

Planning may read a dirty checkout. Execution needs a clean one. Never stash or
commit unrelated edits.

## 2. Council plan review

Snapshot the proposal under `proposals/<proposal_hash>/` (records manual) and
dispatch the council on it. Fix blocking findings and repeat while the human is
present; each revision is a new snapshot. Plan review does not enforce
`council.min_score`: show the human the score table, open disagreements and
anything you declined as scope creep so they can judge trade-offs at Gate 1.

## 3. Gate 1: approval

Present the `proposal_hash`, the issue list and order (existing `#<number>` issues
and drafts), the milestone, scope boundaries, gates, standing authority (including
autonomous landing, pushing and Draft-to-Ready PR delivery; autonomy manual),
effective config with fallbacks and `council.min_score`, and the planned PR UAT
checklist. Approval must be an explicit human message naming or clearly accepting
that proposal; invocation alone is not approval.

The approved `proposal_hash` becomes the run's `approval_hash`. Write
`approval.json`, freeze the four proposal files, and, for a delivery run, create
the run branch at `base_commit` with no other commits (records manual). An audit
creates no run branch. Then use the scoped GitHub write authority: create the
approved milestone, then the draft issues one at a time in dependency order, each
already assigned to its milestone, recording each number in `run.json` before
creating the next. Set labels and `blockedBy` links, keep each issue's
`### Dependencies` section equal to its `blockedBy` links, write the planned scope
sections into existing issues, apply `active_label`, and link the issues to the
thread (issues manual). Create no tracking or `guards-epic` issue for a milestone
unless the human asked for one. An audit's proposed follow-up issues are not
created here; they wait for Gate 2 report review (sweep and landing manual).

When the run has a milestone, end the write summary with the GUARDS handoff
(issues manual), then continue without the human:

```text
/guards-run-milestone <milestone-number> --yolo --merge        interactive (TARS)
agy-guards factory . --milestone <milestone-number> --merge    unattended factory
/guards-triage-backlog --milestone <milestone-number>          only if an issue has no ### Files
```

## 4. Execute each issue

Dispatch issues whose dependencies are staged, up to `workflow.max_parallel_issues`.

1. **Implement.** `delegate_task`, role `implementation`, `isolation: "worktree"`.
   The brief carries the GitHub issue, its acceptance criteria, the `approval_hash`,
   `base_commit` and absolute local-state paths. The child resets its fresh checkout
   to the task base (current run-branch head), runs preflight, implements within
   scope, commits at milestones, runs the gates its brief names and captures visual
   or verification evidence such as screenshots.
2. **Validate the handoff.** Check the receipt against the child contract: exact
   commit/tree, changed paths within scope, every required gate assigned to that
   role (`run_by`) with reliable exit evidence, clean worktree, services stopped. A
   terminal provider event is not a finished handoff; incomplete handoffs go to
   recovery (records manual).
3. **Review loop.** Fresh Reviewer per round (round 0 first) in its own worktree on
   the exact candidate. On `changes_requested`, increment the repair round, send
   findings to the Implementer (continue its thread with `t3_thread_send` once its
   previous turn stopped), validate, and dispatch a new Reviewer. A finding disputed
   in two consecutive rounds goes to the council.
4. **Final council.** When the Reviewer accepts, dispatch the council on that exact
   candidate with the Reviewer's gate evidence, screenshots, disputes and Tier A
   amendments to ratify. Passing requires every responding seat (at least
   `council.min_seats`) to return `accepted`, zero open blocking findings, and a
   score of at least `council.min_score` (default `9/10`). A seat scoring below
   `min_score` must return `changes_requested` with concrete, in-scope blocking
   findings. Blocking findings go back through repair and a Reviewer fix check, then
   a new council round, up to `workflow.max_council_rounds`.
5. **Stage.** If the accepted candidate descends from the current run-branch head,
   fast-forward the run branch to it (records manual). Otherwise the Implementer
   rebases onto the run-branch head. A mechanical rebase (no conflicts, changed
   paths disjoint from every commit staged since the old base, and a byte-identical
   diff) is staged once the Architect verifies byte-identity itself, without
   another Reviewer round; Stage 5 final sweep covers the combined tree. Any other
   rebase needs a fresh Reviewer on the rebased candidate and its conflict
   resolutions, and council re-review only if the reconciliation changed product
   behaviour (records manual, mechanical rebase).

Non-convergence (repair budget exhausted after any extension, council rounds
exhausted, infrastructure budget exhausted) parks the issue with full evidence and
marks its dependents `blocked_by_parked`. Parking changes only GitHub labels, never
comments (issues manual). Independent issues continue.

For audits, Researchers write the report, the Reviewer checks it against the plan's
coverage and acceptance, and the final council reviews it. No implementation is
dispatched and audit findings are reported, not fixed.

## 5. Final merged sweep and partial-run check

When every issue is staged or parked:

- **If any issue is parked:** stop before landing or opening a PR. Keep completed
  work staged on `dreamwork/<run-id>`, leave the captured branch untouched, record
  status `paused`, and notify the human with each parked issue's evidence, options
  and recommendation. Do not land or open a PR until the human either unblocks the
  parked work or explicitly approves shipping the completed subset (sweep and
  landing manual).
- **If all issues are staged (or the human approved shipping a partial subset):**
  first reconcile any advance on the captured branch onto `dreamwork/<run-id>`, then
  dispatch the Reviewer target in a fresh worktree at the run-branch head to run
  every `final`-tier gate (and any gate whose `run_by` includes `run_verification`)
  plus a cross-issue code review sweep of the combined diff from the reconciled
  captured-branch head to `run_head` (which equals `base_commit..run_head` when
  the captured branch has not advanced), checking for cross-issue integration bugs,
  conflicting assumptions, duplication and end-to-end journey gaps. On a
  single-issue run with no rebase or reconciliation, run the `final` and
  `run_verification` gates only without duplicating code review. Any failing gate
  or blocking sweep finding goes through Implementer `sweep_repair` and a fresh
  Reviewer code review + gate run on that exact repair candidate (plus council in
  `final` mode if the fix changes product behaviour or expands scope via Tier B),
  then stages onto `dreamwork/<run-id>`. Stop owned services before moving on.

For an audit, run verification checks the accepted report at `base_commit` with no
run branch, then hands the report straight to the human as Gate 2 (sweep and landing
manual).

## 6. Land

Automatically after Stage 5 passes (authorized by Gate 1 for delivery runs, or by
explicit human partial-delivery approval when issues were parked):

1. Verify the source checkout is still on the captured branch and clean. Fast-forward
   `captured_branch` to the verified run-branch head (`git merge --ff-only <run-branch>`).
   Landing adds no commit of its own.
2. For each landed issue, remove `active_label`, check off verified
   acceptance-criteria Markdown checkboxes in its GitHub body (never ticking
   unverified items or planned human-only checks, and flagging any remaining
   non-human-only unchecked box), post one landing summary comment, and apply
   `closing_policy`:
   - `pr_merge` (default, PR delivery): leave the issue open for the PR's
     `Closes #N` and continue straight to Stage 7.
   - `close_on_landing` (direct delivery without a PR, for projects that push
     directly without pull requests): with `yolo: false`, stop here for Gate 2
     human acceptance before closing the landed issues (leaving the run `landed`
     until the human confirms acceptance, verifies any human-only checks and
     authorises closing the issues). Only once human acceptance is recorded (or
     under explicit `--yolo` with zero unresolved checkboxes) close the landed
     issues and mark the run `completed` or `partial` (sweep and landing manual).

## 7. Deliver the pull request (Draft -> Ready -> bots)

Runs automatically after Stage 6 under Gate 1 standing authority:

1. Resolve the base and push remotes, fetch and pin the base, and pin the verified
   head. Inventory commits since `pr.base_sha`; if any commit outside the run's
   reviewed work is present, stop and ask the human before pushing. Otherwise push
   that exact head of `pr.head_branch` (normally the captured branch) and open a PR
   against `pr_base_branch` whose body is the Dreamwork PR summary: `Closes #N` for
   landed issues, per-issue summary, PR UAT checklist (user-facing steps, expected
   results and any human-only checks), final gate results, council score tables,
   repair and fallback counts, and key Tier A and B decisions. Open it as a Draft
   unless `pr_draft_first: false` or the repository rejects Draft PRs. Record `pr`
   in `run.json`, including `draft`, and link the PR to the thread.
2. **Draft stage:** while `pr.draft` is `true`, wait for draft-triggered CI checks.
   Promote immediately only when workflow triggers prove no check will run on a
   Draft head (one empty read is not proof). Real Draft CI failures go through
   Implementer (`ci_repair` mode) and a fresh Reviewer, and are pushed while still
   in Draft so review bots never scan a broken build.
3. **Promotion:** once every expected Draft check on `pr.head_sha` is green, mark
   the PR ready for review (`pr.draft: false`). Wait until both ready-stage checks
   and every `required_review_bots` login (such as Copilot) have settled on
   `pr.head_sha`.
4. **Ready-stage repairs (Copilot and ready CI):** batch every verified ready-stage
   CI failure and every verified review-bot finding into one `ci_repair` pass that
   runs **Implementer -> Reviewer -> Council (`>= council.min_score`)** with all
   local `final` gates. Decline false positives with evidence and no push. Whenever
   the repository runs Draft CI (`pr_draft_first: true` and Draft-triggered checks
   exist), demote the PR back to Draft before pushing the batched fix, wait for
   Draft CI to go green, and mark Ready again so Copilot never scans an unverified
   commit. Reply to each fixed thread with the commit SHA and resolve it. Never
   resolve a thread without a reply, and never touch human reviewer threads without
   human direction.
5. Before handing the PR to Gate 2, re-verify linked issue checkboxes: every
   automated/verifiable acceptance-criteria checkbox on issues linked by
   `Closes #N` must be checked, while explicitly planned human-only checkboxes
   may remain unchecked for Gate 2 PR UAT (and must be verified or waived before
   merge or `--yolo` auto-merge).

See the [pull request](resources/manual/pull-request.md) manual.

## 8. Gate 2: PR UAT, approval and merge

- **Default (`yolo: false`):** when the Ready PR is CI-green, required review bots
  have reviewed `pr.head_sha` with all bot threads resolved, and all automated
  acceptance-criteria checkboxes on linked issues are resolved (only explicitly
  planned human-only checks may remain unchecked for UAT), set
  `pr.status: awaiting_merge`, unwatch, and notify the human with the PR link,
  check summary, UAT checklist summary (including any remaining human-only items)
  and Milestone status. The human performs UAT on the PR, approves and merges. If
  the human requests changes on the PR (or reports PR UAT findings in the thread),
  address them through the Ready-stage PR repair pipeline (Implementer -> Reviewer
  -> Council `>= min_score`, demoting to Draft first when Draft CI exists), then
  notify the human once the repaired head is CI-green and bot-clean so they can
  re-review and clear their review (merge stays blocked until their review is
  updated).
- **`--yolo` (`yolo: true`):** explicitly opts out of Gate 2 human PR UAT. Requires
  zero unresolved task-list checkboxes on linked issues (including human-only
  items, unless explicitly waived) and no open human `CHANGES_REQUESTED` review.
  Perform a fresh normal merge guarded by `expectedHeadSha: pr.head_sha`, using
  GitHub auto-merge only when branch protection enforces the full readiness policy
  on any head, never `--admin`. If branch protection still requires a human
  approval, stop at `awaiting_merge` and tell the human plainly.

## Status, resume and stop

- Follow T3's returned `next`. When a completion will wake the thread, end the
  turn. Never poll, sleep, schedule loops or add ad-hoc watchers. The one exception
  is T3 Code's native `watch_pull_request` during PR delivery (stage 7), which the
  [pull request](resources/manual/pull-request.md) manual requires.
- `status` is read-only: reconcile local state with Git, GitHub and T3, then report
  each issue's stage, candidate, repair and recovery budgets, open findings, parked
  reasons, child links, recent child progress lines, any PR's checks and threads,
  and the next action. It never writes to GitHub, pushes or merges. Silence never
  proves completion; an empty task list never proves nothing is running.
- `resume` reconciles records, local handles, Git, GitHub issues and any PR, and
  provider state before any dispatch. Consume each receipt once. Missing local data
  means reconstruction, not replaying ambiguous side effects.
- `stop` cancels active children with `task_cancel`, stops owned services,
  preserves worktrees, branches and evidence, and marks the run paused. During PR
  delivery it first disables any armed auto-merge (`gh pr merge <n> --disable-auto`)
  and unwatches the PR. Resuming needs an explicit request, and fresh readiness
  checks on the current head before any merge or auto-merge is armed again.
- Request secrets with the host's secret-request tool, never chat or files. Store
  no secrets in records.
