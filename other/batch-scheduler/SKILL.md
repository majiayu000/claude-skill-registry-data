---
name: batch-scheduler
user-invocable: true
version: 5.0.3
argument-hint: "[--json-only] [--issues-file <json>] [--no-state] [--remote <url>]"
description: >
  Deterministic batch planner: read the live work graph and emit
  parallel-execution batches (order-respecting, collision-free) as the fixed
  `batch-plan@4` machine envelope — which issues can run together now, which
  are blocked and by what, which unit is really in flight, which pairs would
  rewrite the same file, which surface each lane occupies, what changed.
  Triggers: "batch scheduler", "what can run in parallel", "plan the
  batches", "batch plan".
---

# Batch Scheduler (the parallel planner's sensor)

One pass that answers the parallel question the single-next sensor cannot:
**which open issues can run together right now, in which lane, in which
order** — emitted as the fixed `batch-plan@4` machine envelope. The **script is
the deterministic producer**: `runner batch-scheduler` reads the live work
graph and prints the document. This skill runs the script, reads the JSON, and
interprets it against [the plan grammar](references/PLAN.md) — it never
assembles the envelope by hand.

## Turn contract

Load and verify the **canonical** [Turn contract](../orchestration-envelope/references/TURN_CONTRACT.md) before ending every turn; the **read-only profile** substitutes boxes 1–5 (the one sanctioned side effect is the planner's own untracked state file, declared here). Skill-specific additions:

```
✓ The script was RUN — `runner batch-scheduler [--json-only] [--root
  <dir>] [--issues-file <json>] [--no-state] [--remote <url>]` (node is the
  fallback when bun is absent); the envelope is the script's stdout, never
  assembled by the model
✓ Every degraded dimension is named in the envelope `degraded[]` and reported
  to the human — a degraded plan is never presented as complete truth
✓ Every finding (`cycle`, `orphaned-soft-dep`, `prose-native-mismatch`,
  `file-overlap`, `stale-claim`, `blind-spot`, `lane-probe`) is reported with its issue numbers
  — findings are never silently dropped, never auto-fixed, and a serialization
  the planner already made is reported as the deferral it is, never re-planned
  here
✓ A `surface-unknown-issue-<n>` row is *run serially*, never as a free lane;
  a `blind-spot` names the batch nobody can call safe
✓ `worktree` and `command` are REPORTED, never executed — the planner plans,
  it does not launch (no worktree creation, no session spawn, ever)
✓ The human-readable summary is printed (unless `--json-only`), then the
  machine envelope is the ABSOLUTE last output
✓ Nothing was edited, committed, pushed, or created except the script's own
  state file (`.agentic-workflow/batches.json`, untracked) — read-only
  everywhere else
```

## When to use

- Before launching parallel work: "what can run together now, and on which
  surfaces?" — replaces the hand-computed batch plan that died every session.
- When starting a work session with several open issues: batch 1 is the
  runnable-now set; the per-issue `command` starts its lane.
- **Not** for sequential next-step recommendation (`workflow-status` owns
  that), for quality judgment (`review-change`/`audit-pr`), or for launching
  (you or the #295 panel own that).

## Step 0 — Discover the project (always first)

Per the agent guide's **Workflow conventions** + **documentation map**. The
script reads what it needs itself — the location index (`docs/ROADMAP.md`, via
the shared `index-document.ts` parsers), the open issues and their native
`blocked-by` relations from the forge, the prose `## Dependencies` rows, each
body's `## Surfaces` declaration and its `## Where`/`## In scope` prose, and
the unit docs under `docs/fix/` + `docs/features/`. Read them yourself only
to interpret a field the script emitted.

## Process

1. Run the script. Defaults read the current repository and the live forge —
   the issue list, the native `blocked-by` relations, **one** `gh pr list` for
   launch evidence, and the local git plumbing (branches, worktrees, the diff
   against the trunk) — and persist the plan's claimed lanes to
   `.agentic-workflow/batches.json` (untracked, durable) so the next run
   recognizes what is already claimed or launched. Flags:
   - `--json-only` — envelope alone (drivers, tests).
   - `--issues-file <json>` — inject a fetched issue cache instead of calling
     the forge; a cache without native relations fetches them live (one
     GraphQL call) or degrades declared.
   - `--no-state` — pure read; writes nothing. It cannot be combined with
     `--mark-launched` (that pair is a usage error, exit 2).
   - `--remote <url>` — name the forge explicitly when `origin` is not a
     GitHub URL (a scratch clone); it names it for the issue list and the
     relations call alike.
   - `--mark-launched <n>` — record that you launched issue N's lane outside
     the sensor (the only manual write).
2. Read the envelope against [the plan grammar](references/PLAN.md):
   `batches[]` in order (batch 1 = runnable now), each lane one surface with
   its size hint and its issue rows (`number`, `worktree`, `command`,
   `reason.kind` + `detail`, `claimed` — live only for that lane, `triaged`,
   `claimed_surface` — the declared surfaces a **live** branch leaves uncovered,
   so a merge conflict is possible; absent when there is no branch, the branch
   merged, or the diff could not be computed — which is a `degraded[]` entry),
   `blocked[]` with the open blockers that gate each issue, `launched[]` with
   the **evidence** that marked each unit in flight (an open PR or an unmerged
   branch — a unit doc never decides), `label_blocked[]` with the hold labels,
   `new_issues[]` and `closed_since[]` with the lifecycle delta, `findings[]`
   with the unresolvable spots, `degraded[]` with anything that could not be
   read, and `summary` as the totals.
3. Print the human summary: one line per lane in batch 1 (surface, size hint,
   issues with their commands), then the blocked issues with their blockers,
   then the label-blocked issues with their labels, then the untriaged issues
   (`triaged: false` — scope undetermined; co-scheduling provisional until
   their lane triage runs), then the co-live rehearsal lines (one per pair of
   in-flight lane branches), then every finding, then every degradation. **Launch nothing yourself** —
   hand the per-issue `command` to the user or the panel, and let them decide
   how many lanes to run (the size hints inform that choice; they are facts,
   not a lane-count policy).

## Guardrails

- **Findings are findings.** `cycle`, `orphaned-soft-dep`,
  `prose-native-mismatch`, `file-overlap`, `stale-claim`, `blind-spot` and
  `lane-probe` are work-graph defects the audit can feed; report them with
  numbers and detail, never fix them here (the prose rows belong to triage, per
  the #442 contract). A target that is open and in flight is a **state**, not a
  defect: `blocked[]` names it as in flight and no finding is emitted for it —
  and a wait behind that unit, directly or transitively, is the same state, never
  a `cycle` (a genuine loop and its downstream stay one).
- **`lane-probe` means the merge rehearsed a conflict.** Every co-live pair of
  live lane branches is merged headlessly with `git merge-tree`; a conflicting
  pair is one `lane-probe` finding naming both partners, the paths and the
  recommended merge order (the lower-numbered issue first), a clean pair is a
  human-summary line, and a pair that could not be rehearsed degrades by name
  (`unavailable-git-rehearsal-*`). Findings only: never write a branch, never
  merge, never re-plan — the owner merges per the recommendation.
- **`file-overlap` means the planner already serialized the pair.** A batched
  issue whose file claims intersect an earlier lane's waits one batch, and its
  `reason.kind` says `file-overlap` with the partner and the paths in `detail`;
  nothing here re-orders it. The finding survives for the pair no planner can
  settle — a unit already in flight beside another — so report it with its
  numbers and let the consumer decide, never re-plan the batches yourself.
- **`cohesion-split` means the lane already split.** A lane whose occupants'
  file tokens are provably disjoint is presented as collision-free sub-groups
  within the same batch; each sub-group row's `reason.kind` is `cohesion-split`
  naming its sub-group, and a residual serial pair names the hub token (claimed
  by three or more lane-mates) that gated it. Never re-serialize the sub-groups
  yourself: the split is already the plan's answer.
- **An unknown surface means serial, not parallel.**
  `surface-unknown-issue-<n>` marks a row whose body, unit doc and triage all
  declare nothing: report it, run it beside nothing, hand the declaration to
  triage; two or more in one batch are the `blind-spot` finding. Never guess a
  lane to make the plan look complete.
- **A lane key is the project's path, not this workflow's folder names.** The
  vocabulary is the shipped roots plus `batchScheduler.surfaces` in the
  project's config, else the project's own directories (owner:
  [PLAN.md](references/PLAN.md) § The surface vocabulary). When a plan on a
  project you do not recognize resolves nothing, the fix is that key — not a
  hand-written lane in an issue body.
- **In flight is evidence, never a unit doc.** A merged or parked unit doc is
  not a running lane; `launched[]` names the PR or branch that says otherwise.
  If the forge is unreadable, say so — the branch evidence is what remains.
- **Claims are per lane, and they expire.** `claimed: true` means this exact
  lane was claimed before; a `stale-claim` finding is a claim the run dropped
  (its unit landed, its worktree, branch and PR are gone, its issue closed, or
  it aged past 48 hours). Report it, never resurrect it by hand.
- **Untriaged is provisional, not launchable-as-usual.** `reason.kind:
  untriaged` (or `triaged: false`) has no triage anywhere — roadmap row or
  body verdict — so report it as co-scheduling-provisional, never as a plain
  ready lane. `soft-deps-open` rows start before their declared inputs exist:
  name the deps and their batches, and read `state unknown` as *unverified*,
  not as satisfied.
- **Hold labels win.** `postponed`, `backlog` and `human-revision-needed` are
  unlaunchable whatever the lane says; they are their own category.
- **Native relations are authoritative.** A prose row declared `hard` without
  a native `blocked-by` is reported as a mismatch; it never gates on its own.
- **No decision model.** The sensor is fully deterministic with no model
  configured; #444's optional signal layer may order groups later, never
  replace this computation.
- **Offline is declared.** A failed forge call degrades (`degraded[]`) and the
  plan still prints — from the cache and the docs that did read.

## Known limits (read these before trusting a quiet plan)

- **A file overlap nobody declared is invisible.** Claims come from the paths
  an issue's body names plus the paths its branch rewrites; a directory token
  claims nothing. Silence is not proof of no conflict — hence the
  `surface-unknown` degradation.
- **An issue without a branch has no file claims.** It is planned from its
  declared surfaces only.
- **A soft dep on a target never seen open is an orphan, not a resolution.**
  "Closed" needs the previous plan's seen set or a live forge read; with
  neither, the state is `unknown`.
- **A label block hides a running lane.** An issue carrying a hold label is
  reported as `label_blocked`, not as in flight, even if a branch exists.
- **A deleted worktree whose branch survives still reads in flight** — the
  branch is the work; only a claim with nothing left on disk expires.

## Portability

Preamble + no-slash-menu fallback: owned by
[`PORTABILITY.md`](../orchestration-envelope/references/PORTABILITY.md) — this
section keeps only this skill's own fallbacks:

- *no bun* → run the script with `node` (the shebang's fallback).
- *no forge access* → run with `--issues-file` carrying a cached issue export;
  the envelope then degrades on the relation source only when the cache lacks
  them.

## Relationship to other skills

- `workflow-status` is the sequential sibling: what is startable now and the
  single recommended next command. This sensor answers the parallel question
  over the same substrate; the two never write and never conflict.
- `unit-lane` is the consumer of each row's `command`
  (`/unit-lane --from-issue <N>`); it launches units, this sensor only names
  them.
- `triage-issue` owns the labels and verdicts this sensor reads (`postponed`,
  `backlog`, `human-revision-needed`; `fix-now`/`postponed`/`promoted`/
  `wontfix` in a body) **and the `## Surfaces` declaration** it reads for lanes.
- #295's panel is the planned renderer: it reads this envelope as data.
- Schema owner: `orchestration-envelope`'s package
  (`agentic-workflow/batch-plan`), validated by the script before printing.

## Done when

- The script ran; every claim in the report comes from its envelope.
- Batch 1's lanes were printed with their issues' launch commands; blocked,
  label-blocked, findings, and degraded dimensions were all reported, none
  silently dropped.
- Nothing was launched, spawned, or created except the script's own state
  file; the state write was reported.
- The envelope is the last output (unless `--json-only`).

→ Next: the per-issue `command` values of batch 1 — the user (or the #295
panel) picks how many lanes to launch from the size hints
  · one issue only → run its `/unit-lane --from-issue <N>` directly
  · a blocked or finding row first → `/triage-issue <N>` resolves the relation
  defect before launching anything it gates
