---
name: gha-optimize
description: Audit and optimize GitHub Actions feedback time and runner cost. Use for slow or expensive CI, workflow refactors, required checks, merge queues, sharding, caching, affected tests, or CI timelines. Use run history and ghatrace when available to find the bottleneck and choose the smallest reviewable change that preserves required checks.
---

# gha-optimize: GitHub Actions optimization

Goal: maximize `feedback / runner-minute` while preserving correctness, reliability, and maintainability.
Two metrics rule, and every change must state which one it targets:

1. **Feedback latency**: time until the set of checks that blocks the PR or merge queue finishes (p50/p90).
2. **CI cost**: runner-minutes per PR and per test, runners started, wasted work.

Core principle: **optimize the critical path, not the YAML**. Do not start with shards, caches, or bigger runners before showing that the bottleneck is there.

Second principle: **a run stops at its first failure**. Every minute a run spends after its first red job is billed and teaches nothing. Every proposal states where the run stops when something fails, and the baseline measures the minutes that run past the first failure today (`references/fail-fast.md`).

Common opportunities, grouped by area. Rank them by local evidence and implementation cost:

```text
P0 reliability / flakes / hangs on the critical path
P1 stop the run at the first failure (step order, timeouts, fail-fast, gate, cancel)
P2 move non-blocking work off the critical path
P3 reduce checkout and setup
P4 remove repeated work; run only what the change can affect
P5 consolidate short jobs (parallel steps make this cheap)
P6 optimize toolchain
P7 balance tests (slowest shard)
P8 add shards
P9 change runner infrastructure (arm64, slim, larger)
```

Each job is billed in whole minutes rounded up, so a job's count is a cost in itself; a parallel step inside a job costs nothing extra (`references/platform.md`).

Files in this skill. The working directory is the user's repository, not the skill directory, so always invoke them by absolute path. Set `SKILL_DIR` to the absolute directory containing this `SKILL.md`, using the skill path supplied by the host. In Claude Code it is normally `${CLAUDE_PLUGIN_ROOT}/skills/gha-optimize`; in Codex use the installed skill's directory. Do not assume a host-specific environment variable exists.

- `references/directive.md` — full principles per area (why, criteria, cost models). Read the relevant section when diagnosing that area.
- `references/gh-data-collection.md` — detailed `gh` commands, branch protection, merge queue, flakes, A/B comparison.
- `references/fail-fast.md` — the layers that stop a run at its first failure: step order, timeouts, matrix `fail-fast`, gate before fan-out, cancel step, summary job, change-based skipping.
- `references/test-selection.md` — whether tests are the bottleneck, the order to spend in, change and graph selection per stack, guardrails and shadow period, what CI says about the test code, many repositories.
- `references/platform.md` — what the platform offers as of November 2026 and how it moves the cost model: parallel steps, `queue: max`, prices and runner types, cache and artifact changes, workflow lockfiles (`actions.lock`).
- `scripts/collect_runs.sh` — downloads runs + jobs + steps to JSON (read-only).
- `scripts/gha_metrics.py` — computes p50/p90/max, runner-minutes, per-phase breakdown, superseded runs, flake indicators, and the fail-fast table (time to first failure, runner-minutes after it).
- `scripts/ci_timeline.py` — one run as a timeline for https://ui.perfetto.dev: a row per job, steps nested, the wait for a runner, billed minutes.
- `scripts/collect_test_logs.sh`, `scripts/test_signals.py` — per-test evidence from job logs or JUnit/`go test -json` artifacts: time per lane, the same test in several lanes, concentration, failures.
- `scripts/selection_estimate.py` — what selection would have skipped on merged PRs: change classes, Go test binaries and binary closures, the packages whose changes rerun the most. Anything it does not understand runs everything.
- `scripts/scan_repos.py` — one row per repository of a checkout: tests, runner, selection today, safety nets.
- `references/ghatrace.md` — a second pass for repositories that already run ghatrace: what runs one after another inside jobs, steps, spans and Go tests, why, and what overlap would save at most.
- `scripts/collect_ghatrace.sh`, `scripts/ghatrace_serial.py` — the last runs' `trace.html` pages (written again with `ghatrace run` when expired), and per node across runs: sum, union, concurrency, ceiling, share of runs on the critical path.

---

## Start with the bottleneck

For a targeted optimization, use this pass first. Use the full procedure for a broad audit or when the first pass leaves competing explanations.

1. **Find the expensive path.** Start with existing `ghatrace` output from go-tools, CI summaries, or comparable Actions jobs. Follow the required check back to the job or wait that drives feedback time. Separately find where runner-minutes accrue. Read only the workflow, actions, and scripts needed to explain those observations. Distinguish queueing, setup, execution, and retries. Check what the repository already optimizes before proposing anything new.
2. **Estimate the payoff before editing.** For each credible candidate, record the cause, upper bound on savings, realistic latency and runner-minute deltas, and the effort to implement, review, validate, and maintain it. For overlap, subtract remaining dependencies and any new setup or contention. Stop digging when the plausible savings cannot justify the refactor, or when further detail would leave the same next action. Give the evidence and the stop reason. Avoid building a selector, planner, or instrumentation layer until existing evidence shows a material opportunity and a narrower change cannot capture it.
3. **Move in reviewable steps.** When implementation is requested, propose the highest-value change and apply the smallest reversible slice with one measurable hypothesis. Prefer a change to an existing command, job, or script where it preserves workflow semantics. Keep check names, triggers, and failure propagation intact. Run the full suite whenever affected-test selection is uncertain. Verify correctness first, then compare feedback time and compute cost using equivalent runs. Report any pending measurement with its specific dependency.

If the user supplies an external CI case study, read it and its linked implementation. Treat each technique as a hypothesis. Check the local equivalent, required checks, toolchain, runner constraints, and likely savings before adopting it.

### Continue with partial access

- If `gh` authentication or artifact access fails, try existing local traces, logs, run exports, and summaries first. For public repos, try read-only public Actions data. Use available samples to locate the bottleneck, label estimates and sample limits, and mark missing measurements unavailable. Historical comments can guide the search. Use a scoped local timing when it answers the specific question.
- If Git has a missing HEAD, a bare configuration, or local edits, inspect the target files and available refs before deciding what is blocked. Continue the audit from readable files. Preserve user edits. If a trusted file base or clear edit boundary is available, use an isolated copy or a focused diff against a saved pre-edit snapshot and verify it against that base. Stop only the edit whose ownership or behavior cannot be established. Ask for the specific missing input after completing independent work.

## Procedure

### Phase 0 — Scope (don't ask what you can measure)

Determine from context or the repo, and ask only for what is missing:

- repo and default branch; whether a merge queue is used (`merge_group` in triggers);
- what hurts: PR wait time, runner-minute bill, or both;
- workflows in focus (default: those running on `pull_request` / `merge_group`);
- whether the user wants analysis only, proposals, or also a PR;
- one repository or every repository of a checkout: for many, start with `scripts/scan_repos.py` (`references/test-selection.md` §7).

### Phase 1 — Static CI inventory

Read `.github/workflows/*.yml`, reusable workflows (`workflow_call`), composite actions, Dockerfiles/images used in CI, the package manager, and monorepo tooling (pnpm workspaces, turbo, nx, bazel...).

Build a **job table** per event with these columns:

```text
job | event(s) | needs | matrix/shards (fail-fast) | runs-on | timeout-minutes | concurrency | checkout (fetch-depth, filter, sparse) | caches (key) | artifacts | sequential steps that could overlap | classification
```

Note the runner version where self-hosted runners are in use: the parallel-step syntax and recent cache changes need a recent `actions/runner` (`references/platform.md`).

Note how actions are pinned: a `.github/workflows/actions.lock` with `@vX.Y.Z` tags, SHAs with a version comment, or mutable tags; and whether zizmor or a `gh actions-lock --verify` job runs. Every YAML you propose follows that convention, and with a lockfile every change to `uses:` or a new workflow file is relocked (`references/platform.md`, workflow lockfiles).

Classify each job as `required | blocking | parallel | post-merge | informational`. A job is *blocking* if others depend on it via `needs`, even if it is not required. Always distinguish a **slow job** from a **job on the critical path**: a 20 s job that blocks 20 shards matters more than a 5 min job running in parallel at the end.

Draw the DAG per event (text):

```text
pull_request:
  changes (25s) ─┬─> test[8 shards] (6m) ─> required: test-summary
                 └─> lint (2m)  ─────────────> required
  post-merge: publish-coverage, notify
```

### Phase 2 — Real data with `gh` (primary source)

Source priority: real Actions history > job/step logs and timings > YAML > repo structure > estimates. If a value can be measured with `gh`, don't estimate it and don't ask the user for it.

```bash
command -v gh && gh auth status && gh repo view --json nameWithOwner
"$SKILL_DIR/scripts/collect_runs.sh" -n 100 -j 60 -o /tmp/gha-data          # all events
"$SKILL_DIR/scripts/collect_runs.sh" -e pull_request -n 100 -o /tmp/gha-pr   # or per event
python3 "$SKILL_DIR/scripts/gha_metrics.py" /tmp/gha-data --event pull_request
python3 "$SKILL_DIR/scripts/gha_metrics.py" /tmp/gha-data --event merge_group
python3 "$SKILL_DIR/scripts/ci_timeline.py" <run-url> -o /tmp/trace.json     # a representative run, for Perfetto
```

If the repository already runs ghatrace (`rg -l ghatrace .github/workflows`), it also holds what happens inside steps. Start with available representative traces of the suspect lane, then collect comparable runs to quantify how often it matters (`references/ghatrace.md`):

```bash
"$SKILL_DIR/scripts/collect_ghatrace.sh" -w <workflow> -n 20 -o /tmp/gha-ghatrace
python3 "$SKILL_DIR/scripts/ghatrace_serial.py" /tmp/gha-ghatrace
```

Rules:

- Use a small sample to locate a suspect lane. Use 20–50 comparable runs per population to quantify its effect when available, and more if variance is high. Report smaller samples as preliminary.
- **Do not mix populations**: split by event (`pull_request` / `push` / `merge_group` / `schedule`), workflow, runner type, and matrix. Each event has its own critical path.
- Read `/tmp/gha-data/protection.json` for required checks and rulesets. If permissions are missing, say so and don't invent it.
- For failures: `gh run view <id> --log-failed`. Classify as real failure / flake / timeout / network stall / registry error / runner failure / checkout failure. An intermittent failure is a flake only if it repeats historically.
- **`gh` is read-only**: never cancel runs, re-run, edit secrets/variables, change branch protection or rulesets, trigger workflows, or merge, unless explicitly instructed.
- Never commit the downloaded JSON.
- If `gh` is unavailable or lacks permissions, follow **Continue with partial access**.

Command details and special cases: `references/gh-data-collection.md`.

### Phase 3 — Baseline

Fill this table (per event in focus). Mark each row `measured`, `estimated`, or `unavailable`:

```text
PR wait p50 / p90 / max              (duration of the workflow that blocks merge)
critical path p50 / p90
runner-minutes per PR (p50, mean)
runner-minutes per test (as the suite grows: machine-time / test)
runner startup overhead
checkout p50 / p90 per job
dependency install p50 / p90
cache restore / save p50 / p90 and hit rate (check logs for "Cache restored from key")
setup time per shard vs test execution time per shard
slowest shard p50 / p90
cancelled / superseded run rate
failure rate, flake indicators
time to first failure p50 / p90 (failed runs)
runner-minutes consumed after the first failure (mean, total) and jobs still running at that moment
jobs per run × 1 minute (the rounding floor of the bill)
```

Don't rely on total workflow duration alone: a workflow that stays at 5 min while the number of tests grew is a real efficiency gain.

### Phase 4 — Critical path

Using the DAG and timings, identify jobs that:

- block fan-out or shards;
- block the merge queue;
- serialize work that could run in parallel;
- do unnecessary I/O before releasing other jobs.

Look for **non-blocking work inside the required path** and propose moving it out: cache save, artifact upload, reporting, telemetry, coverage upload, notifications, statistics, cleanup. If it doesn't affect the merge decision, it must not delay it.

### Phase 5 — Diagnosis by area

Go through this checklist in order; for each area, read the indicated section of `references/directive.md` when you find signals.

| Area | Signal in the data | Directive |
|---|---|---|
| Reliability | high fail rate, SHAs with fail+success, timeouts, stalls | §3, §4 Network, §17 |
| Work after the first failure | fail-fast table: runner-minutes after the first failure > 0, jobs still running, `fail-fast: false`, `timeout-minutes` absent or ≫ p90, summary job with `if: always()` that does not read `needs.*.result` | `references/fail-fast.md` |
| Lanes in sequence (ghatrace) | `ghatrace_serial.py`: `conc` ≈ 1 with a large `ceiling` on the critical path; one shard on the critical chain in most runs | `references/ghatrace.md` |
| Sequential steps that could overlap | toolchain setup, `docker pull`, `apt`, cache restore, uploads one after another in the same job; a service started with `&` or `-d` plus a sleep loop | `references/platform.md`, parallel steps |
| Full suite on every change | tests of every package on a docs-only or single-package change; required workflows with `paths` filters (checks stay pending) | `references/test-selection.md`, `references/fail-fast.md` §6 |
| Test surface | the same test in several lanes; a few tests hold most of the time; tests that may no longer earn their place | `references/test-selection.md` §6, then the `test-audit` and `test-performance` skills |
| Non-blocking work in required path | uploads/cache save/reporting in required jobs | §3 |
| Checkout | checkout > ~15 s, `fetch-depth: 0` without using history, monorepo without sparse | §4 |
| Network without timeout/retry | git fetch / registry / apt / docker pull / artifact download without `timeout-minutes` or retry | §4 |
| Caches | restore ≥ rebuild, key on a highly mutable lockfile, low hit rate, save on critical path | §5 |
| Setup vs parallelism | per-shard setup comparable to or larger than per-shard test time | §6 |
| Repeated setup | apt/toolchain/migrations/codegen/checkout in every shard | §7 |
| Excessive install | whole-monorepo install for one package | §8 |
| Small jobs | many jobs < 30–60 s each with their own setup | §9 |
| Unbalanced shards | slowest shard ≫ median; one file dominates | §10 |
| Test isolation | worker reuse without opt-in | §11 |
| Toolchain | CPU dominated by compiler/typechecker/linter/bundler/test runner with a much faster alternative | §12 |
| Stale runs | superseded > 0, old runs alive after new pushes | §13 |
| Merge queue | `merge_group` with a different critical path or work duplicated with PR | §14 |
| Runners | only after identifying the limiting resource (CPU / disk / network / startup / install / cache / test) | §15, `references/platform.md` prices |

Anti-patterns that require justification (not automatically wrong): `fetch-depth: 0` everywhere; `actions/cache` without a benchmark; caching `node_modules` with a highly mutable lockfile; `apt install` in every shard; installing the whole monorepo for one package; full migrations per shard; many jobs under 60 s; artifact uploads in required checks; cache writes before releasing the merge; more shards when setup > test time; one test file dominating a shard; no timeouts on git/registry/network; old runs still running after new commits; `fail-fast: false` on a required matrix; `continue-on-error` on a required step; a summary job that passes when a dependency failed; `timeout-minutes` missing or at the 360 default; expensive steps before cheap, frequently failing ones; `paths` filters on a required workflow; a background process started with `&` or `-d` and a sleep loop.

### Phase 6 — Proposals

Rank by expected benefit, confidence, and effort. For a targeted change, summarize the evidence, proposed diff, savings, risk, and validation. For a full audit, use this structure:

```markdown
### <short title> — P<n> — targets: latency | cost | both

**Observed problem**
Concrete description.

**Evidence**
Metrics (p50/p90, n runs, event) or workflow excerpt. Mark measured/estimated.

**Critical path**
Does it block the PR, merge queue, or other jobs? How much of the critical path does it explain?

**Proposed change**
Minimal change (conceptual diff or YAML).

**Expected impact**
PR wait: Δ p50 / Δ p90
runner-minutes: Δ per PR
reliability:
complexity:

**Risk**
What can break; how it would be detected.

**Validation**
What to measure before/after, with how many runs, and the `gha_metrics.py --split-at` command.
```

Never propose more parallelism without estimating `Δ wait` and `Δ runner-minutes` with this model:

```text
total_runner_cost ≈ number_of_shards × setup_time + test_execution_cost
PR_wait          ≈ critical_setup + duration_of_slowest_shard
```

Account for repeated setup and runner startup before adding shards.

### Phase 7 — Implementation (only if requested)

One hypothesis per PR. Don't mix runner migration, cache redesign, job consolidation, test sharding, and toolchain migration in the same change: it makes improvements impossible to attribute.

**Acceptance criteria for an optimization PR** (check each before calling it done):

- [ ] The PR records a single hypothesis and how it will be measured.
- [ ] Invariants preserved: correctness, necessary coverage, determinism, security, reproducibility. No required check removed, no assertions relaxed.
- [ ] No new flakes: worker/state reuse only with explicit opt-in and teardown.
- [ ] Every network operation (fetch, registry, apt, docker pull, artifact download) has `timeout-minutes` and/or retry with backoff.
- [ ] No new job lacks `timeout-minutes`, and every timeout is about two to three times the job's measured p90, not the 360 default.
- [ ] The run stops at the first failure: cheap and frequently failing steps come first; required matrices keep `fail-fast`; a summary job reads `needs.*.result` and fails on failure, cancellation, or an unexpected skip; a cancel step, if any, grants `actions: write` to that job only and never where untrusted code runs.
- [ ] Background and `parallel` steps are waited for where their result is needed, nothing in a group writes the same path or port, and the runner fleet supports the syntax.
- [ ] Required workflows carry no `paths` filters; change-based skipping happens with a job-level `if` so the required check still reports.
- [ ] Test selection: estimated first, shadowed before it skips anything, fails open, runs everything on what configures CI, keeps a full run where code lands, and nothing reads a partial run as proof of the tree (`references/test-selection.md` §5).
- [ ] No test is deleted on CI signals alone: each one passes `test-audit`'s candidate evidence.
- [ ] Non-blocking work (uploads, cache save, reporting) is outside the required path or does not block it.
- [ ] `concurrency` + `cancel-in-progress` only where cancelling earlier runs is semantically safe (never on deploy/publish jobs without analysis).
- [ ] Minimal checkout compatible with the task (`fetch-depth`, `filter: blob:none`, sparse), with justification if history is needed.
- [ ] Every new or retained cache has a data-backed `rebuild − restore` justification; caches with `restore ≥ rebuild` are removed.
- [ ] Third-party actions referenced by immutable version per repo policy: with `.github/workflows/actions.lock`, `@vX.Y.Z` tags and the lockfile regenerated with `gh actions-lock` in the same PR (a new workflow file or a changed `uses:` without it fails `--verify`); without one, full SHAs. Reusable workflow calls (`jobs.<id>.uses`) are pinned by SHA either way. `permissions:` not broadened beyond the one job that needs `actions: write` for a cancel.
- [ ] Merge queue measured separately if the repo uses one; critical computation is not moved out of it to game metrics.
- [ ] PR description includes: baseline (n runs, p50/p90), expected impact, validation plan, and how to revert.
- [ ] If coding agents modify the repo: required guardrails (test file size limits, lint for unsafe patterns, workflow conventions) live in AGENTS.md/skills/linters, not only in someone's head.

### Phase 8 — Validation

Never declare success based on the run of the PR that introduces the change. Compare equivalent populations (same event, workflow, runner type):

```bash
"$SKILL_DIR/scripts/collect_runs.sh" -e pull_request -n 100 -j 80 -o /tmp/gha-ab
python3 "$SKILL_DIR/scripts/gha_metrics.py" /tmp/gha-ab --split-at <merge-time-utc>   # ISO-8601 merge time of the change
```

Compare at least `p50`, `p90`, `max`, `runner-minutes`, `flake rate`, and `slowest shard` where applicable. Use ≥ 20 runs on each side to confirm an improvement. Report earlier results as preliminary and name the remaining evidence needed.

---

## Analysis output format

When delivering an analysis (without a PR), use this structure:

```markdown
# CI analysis — <repo>

## Summary
3–5 lines: what hurts, how much (p50/p90, runner-min/PR), the 2–3 biggest levers.

## CI model
Job table + DAG per event + required/blocking/parallel/post-merge/informational classification.

## Baseline (n runs, event, period)
Phase 3 table, each row marked measured, estimated, or unavailable.

## Critical path
Which chain defines PR wait; which non-blocking work sits inside it. With ghatrace: what runs in sequence inside the lanes on that chain, each row classified as dependency, shared resource, deliberate, or no reason found (`references/ghatrace.md`).

## Prioritized opportunities
Proposals in the Phase 6 format, ranked by expected benefit, confidence, and effort.

## Test surface
What `test_signals.py` and `selection_estimate.py` found, as a reading list for the repository's owners: where to look first and why, duplicates between lanes, hub packages, hidden dependencies. Candidates for deletion name the `test-audit` evidence still missing.

## What NOT to change and why
Anti-patterns found that turned out to be justified; tempting changes that were rejected (e.g. more shards with high setup).

## Validation plan
Commands and thresholds for the A/B.

## Limitations
Unavailable data (permissions, missing gh), small populations, assumptions.
```

Use tables and numbers; avoid adjectives ("slow", "quite a lot") wherever a p50 exists.

---

## Final decision rule

For a broad workflow rewrite, answer:

1. What does the user wait today (p50/p90)?
2. What is the critical path?
3. Where is runner time spent?
4. How much is setup and how much is real execution?
5. What work is repeated?
6. What work can leave the critical path?
7. What work can be removed, or skipped because the change cannot affect it? Did you measure how many PRs that would really skip?
8. What work can be precomputed?
9. Where does a run stop today when something fails, and how many minutes run past that point?
10. Only then: is more parallelism needed, and does it fit inside existing jobs as parallel steps before it needs new jobs?
11. How will we prove it improved?

For a focused change, answer the questions that could change its expected payoff, correctness, or validation. If a missing answer still changes the decision, collect that evidence or choose a smaller slice.
