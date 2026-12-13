---
name: gov-backfill
description: 'Mines an existing repo and its git/.mz/Claude/Codex/Antigravity history to backfill ADRs covering the system, clustered by meaning. Use when bootstrapping ADRs on an ungoverned repo ("backfill ADRs", "document existing decisions").'
argument-hint: '[scope or area] [with-design] [no-history] [resume[:<task_name>]] [advisor:off]'
allowed-tools: Agent(pipeline-advisor), Agent(gov-archaeologist), Agent(gov-clusterer), Agent(gov-router), Agent(gov-provenance-recorder), Agent(gov-critic-alternatives), Agent(gov-critic-reversibility), Agent(gov-critic-blast-radius), Agent(gov-critic-assumptions), Agent(gov-critic-quick), Agent(gov-discussion-synthesizer), Agent(gov-critic-consistency), Agent(gov-design-composer), Agent(gov-coverage-auditor), Agent(gov-coverage-prober), Agent(gov-coverage-answerer), Agent(gov-artifact-writer), Agent(pipeline-researcher), AskUserQuestion, Read, Write, Edit, Glob, Grep, Bash(python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gov-history.py *), Bash(${CLAUDE_PLUGIN_ROOT}/scripts/gov-program.sh *), Bash(git rev-parse *), Bash(mkdir *), Bash(date *), Bash(printf *), Bash(mv *), Bash(cp *), Bash(diff *), Bash(grep *), mcp__t3-code__send_to_user, mcp__t3-code__delegate_task, mcp__t3-code__task_status, mcp__t3-code__task_cancel, mcp__t3-code__orchestrator_capabilities, mcp__t3-code__t3_background_wait, ToolSearch
---

# Gov Backfill: Retroactive ADRs for an Existing Repository

## Overview

Takes an existing, ungoverned (or partially governed) repository, mines both its codebase and its decision history — git log, local `.mz/` artifacts, and auto-detected Claude Code, Codex, and Antigravity project transcripts — using parallel subagents, groups the discovered decisions **by meaning** into semantic clusters scaled to project size (no fixed cap on cluster or ADR count), drafts and pressure-tests every ADR through `govern`'s full weight-scaled critic panel plus cross-ADR consistency and codebase coverage checks, and records the human-signed ADRs to `docs/decisions/`. By default it writes ADRs only; passing `with-design` also composes and verifies one covering design doc per semantic cluster in `docs/design/`.

### Agent dispatch

You are the orchestrator. The Agent tool's general advice, to do small work yourself and to skip spawning when in doubt, does not apply inside this skill: the user chose it for its agents, so every dispatch its steps name is required however small the task looks; a conditional one follows its condition. Dispatch in the foreground (`run_in_background: false`), wait for each result, and send a parallel wave in one message. Don't end your turn while an agent runs. Run every phase before the final message.

## When to Use

- Bootstrapping ADRs for an existing codebase built without `/govern`: "backfill ADRs for this repo", "document all existing architectural decisions", "retroactively govern this project".
- Bringing a partially governed repository up to full architectural coverage, reusing accepted ADRs already in `docs/decisions/`.
- Backfilling one subsystem or area of a larger repo by passing a scope (e.g. `/gov-backfill auth and billing`).

### When NOT to use

- Designing a brand-new system or splitting an existing design doc into ADRs: use `gov-program`.
- Making or recording a single decision: use `govern`.
- Auditing existing records one by one: use `gov-review`, or checking an already-governed set for conflicts and drift: use `gov-validate`.
- Installing the `CLAUDE.md` governance policy for future work: use `gov-init`.

## Input

Parse `$ARGUMENTS` for these optional modifiers; any remaining text is the `Scope` (default: `whole repository`):

- `with-design` — in addition to ADRs in `docs/decisions/`, compose one covering design doc per semantic cluster in `docs/design/` (with claim audit and blind coverage probe).
- `no-history` — skip external Claude Code, Codex, and Antigravity session history directories; mine only code, git log, and local `.mz/` artifacts.
- `resume` or `resume:<task_name>` — continue an unfinished backfill run (newest `gov-backfill` task dir if unnamed) at its recorded phase, cluster, and decision rows. Gates never auto-resume.
- `advisor:off` — skip advisor consults (`<PLUGIN_ROOT>/shared/advisor.md`).
- `reviewer-family:claude` — under T3 Code, skip the extra cross-family critic during discussion (`<PLUGIN_ROOT>/shared/host-t3.md`).

## Constants

- **PROJECT_ROOT**: resolved once in setup with `echo "${MZ_MEMORY_ROOT:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}"`; expand `<PROJECT_ROOT>` everywhere.
- **TASK_DIR**: `<PROJECT_ROOT>/.mz/task/<task_name>/`, with `history/`, `discovery/`, `clusters/<Km>/`, and `decisions/<Dn>/`.
- **MAX_WAVE**: 6 agents per parallel wave | **MAX_DISCUSS_ITERATIONS**: 4 per ADR | **MAX_CONSISTENCY_ITERATIONS**: 6 | **MAX_COVERAGE_ITERATIONS**: 6 (when `with-design`) | **MAX_PROBE_QUESTIONS**: 40 per cluster design doc | **MAX_CONSISTENCY_SET**: 40 ADRs per consistency pass.
- **Cluster & ADR count**: **unbounded** — scaled dynamically to project size and semantic domain boundaries; never artificially capped.
- **DECISIONS_DIR**: `docs/decisions/` | **DESIGN_DIR**: `docs/design/` (when `with-design`).
- **HISTORY_SCRIPT**: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/gov-history.py`. **PROGRAM_SCRIPT**: `${CLAUDE_PLUGIN_ROOT}/scripts/gov-program.sh`. **SKILL_DIR**: `${CLAUDE_SKILL_DIR}`. **PLUGIN_ROOT**: `${CLAUDE_PLUGIN_ROOT}`. Phase files write `<HISTORY_SCRIPT>`, `<PROGRAM_SCRIPT>`, `<SKILL_DIR>/...`, and `<PLUGIN_ROOT>/...` because files opened with Read get no variable substitution; expand them before running a command or passing a path to an agent.

## Core Process

### Phase Overview

| Phase | Goal                                                                       | Details                        | Loop?                            |
| ----- | -------------------------------------------------------------------------- | ------------------------------ | -------------------------------- |
| 0     | Setup and resume check                                                     | inline below                   | —                                |
| 1     | Discover: inventory, history extract, parallel archaeology waves           | `phases/discover.md`           | —                                |
| 2     | Cluster by meaning, clarify missing rationale, Gate 1                      | `phases/cluster.md`            | Gate 1 feedback loop             |
| 3     | Draft, full critic panel, consistency, coverage (and optional design docs) | `phases/draft_and_critique.md` | critics max 4; consistency max 6 |
| 4     | Gate 2: per-cluster human sign-off (resumable across clusters)             | `phases/signoff_and_record.md` | per-cluster Revise loop          |
| 5     | Record: provenance, write ADRs (and optional design docs), resolve, verify | `phases/signoff_and_record.md` | —                                |

### Phase 0: Setup (inline)

1. Resolve `PROJECT_ROOT` with the command in Constants before any `cd`.
1. Parse `$ARGUMENTS`: `Scope` (`whole repository` if none), `WithDesign` (`yes` | `no`, default `no`), `History` (`yes` | `no`, default `yes` unless `no-history`), `Advisor` (`on` | `off`), `ReviewerFamily` (`auto` | `claude`), and optional `resume[:<task_name>]`.
1. For `resume`, find the matching or newest unfinished `*_gov-backfill_*` task dir, read `state.md`, and re-enter at its recorded `Phase` (gates still need a human answer). No unfinished run → say so and stop.
1. Derive `task_name` = `<YYYY_MM_DD>_gov-backfill_<slug>`, where `<slug>` is a snake_case summary of `Scope` (default `repo`, max 20 chars); append `_v2`, `_v3` on same-day collision.
1. **Resume check** on `<TASK_DIR>/state.md`: `complete` or `aborted_by_user` → auto-suffix `_v2` and start fresh; unfinished → AskUserQuestion (`header: "Resume"`) with **Resume**, **Restart** (archive to `<task_name>_archived_<YYYY_MM_DD_HHMMSS>/`), or **New**. Unattended → report path, `Status`, and `what_remains`, then stop.
1. Create `<TASK_DIR>` and write `state.md`: `schema_version: 2`, `Status: running`, `Phase: 0`, `PhaseName: setup`, `Started: <ISO>`, `FilesWritten: []`, `phase_complete: false`, `what_remains: ["discover", "cluster", "Gate 1", "draft_and_critique", "Gate 2", "record"]`, `Scope`, `WithDesign`, `History`, and empty `## Clusters` and `## Backfill Decisions` tables per `<SKILL_DIR>/references/backfill-ledger.md`.
1. Emit a setup block (`task_name`, `Scope`, `WithDesign`, `History`, `TASK_DIR`), then read `<SKILL_DIR>/phases/discover.md`.

### Phase 1: Discover

Run `<HISTORY_SCRIPT> discover` to build the repo inventory, git signals, `.mz/` signals, and redacted Claude/Codex/Antigravity history chunks. Partition the repo into semantic code slices scaled to project size, and dispatch `gov-archaeologist` in parallel waves (≤ `MAX_WAVE`) across both code slices and history chunks. See `phases/discover.md`.

### Phase 2: Cluster and Gate 1

Dispatch `gov-clusterer` to merge all archaeology reports into `<TASK_DIR>/ledger.md` clustered by meaning, with no artificial limit on clusters or ADRs. Ask the user (after an optional advisor consult) about major `code-only` decisions lacking rationale. Present Gate 1 (disclosing all history sources read, clusters, decisions, reused ADRs, and open rationale questions); on approval, populate `state.md` and reserve artifact numbers via `<PROGRAM_SCRIPT> reserve`. See `phases/cluster.md`.

### Phase 3: Draft, Critique, Consistency and Coverage

Route each decision with `gov-router`, draft each ADR grounded in code evidence and history citations, and run `govern`'s full weight-scaled critic panel (four opus critics + synthesizer for every `heavy` ADR; `gov-critic-quick` for `light` ADRs) packed into parallel waves ≤ `MAX_WAVE`. Then run within-cluster and cross-cluster `gov-critic-consistency`, followed by a codebase coverage scan via `pipeline-researcher` to confirm no major implemented decision is missing. When `WithDesign: yes`, compose and verify one covering design doc per semantic cluster. See `phases/draft_and_critique.md`.

### Phases 4 and 5: Per-Cluster Sign-off and Record

Present Gate 2 **one semantic cluster at a time** (verbatim drafts, verdicts, consistency, coverage, and open caveats), saving each cluster's approval in `state.md` so large backfills can pause and resume cleanly between clusters. Nothing is written to `docs/` until every active cluster is approved (or explicitly dropped by the user). Then record provenance, stamp `human_signoff`, write every ADR (and optional cluster design docs), resolve all `{{gov:<key>}}` cross-links with `<PROGRAM_SCRIPT> resolve`, run `<PROGRAM_SCRIPT> graph` (and `stamp`/`check` for design docs), append a journal entry, and emit the closing summary. See `phases/signoff_and_record.md`.

## Red Flags

- You wrote to `docs/` before Gate 2 sign-off passed, or recorded a decision with `human_signoff: pending`.
- You imposed an artificial cap (such as 15 ADRs) and dropped real architectural decisions to stay under it.
- You fabricated historical rationale for a `code-only` decision instead of marking the rationale inferred or asking the user.
- You skipped the four-critic heavy panel on a `heavy` ADR, or skipped `review-isolation.md` qualification for isolated critics.
- You read external agent history directories directly without `<HISTORY_SCRIPT>` redaction, or failed to disclose the read sources at Gate 1.
- You dispatched more than `MAX_WAVE` agents in one message or started a wave before the previous wave returned.

## Verification

The final block lists the cluster count, every written ADR path with its number and cluster (plus design doc paths when `WithDesign: yes`), the codebase coverage result, the `<PROGRAM_SCRIPT> graph` output (`ok:`), the closing `check` output per design doc when `WithDesign: yes`, the human sign-off signature, and `state.md` marked `Status: complete` with `what_remains: []`.

## References

- `${CLAUDE_SKILL_DIR}/references/backfill-ledger.md`: cluster and decision tables in `state.md`, `map.tsv`, `{{gov:<key>}}` cross-cluster tokens, and resume rules. Read in Phase 2 and after compaction.
- `${CLAUDE_PLUGIN_ROOT}/skills/govern/references/artifact-router.md`, `adr-nygard-template.md`, `adr-madr-template.md`, `design-doc-template.md`, `status-vocabularies.md`: shared routing algorithm, templates, and status sets.
- `${CLAUDE_PLUGIN_ROOT}/skills/govern/phases/discuss.md` and `propose.md`: shared drafting criteria and heavy/light critic loops reused in Phase 3.
- `${CLAUDE_PLUGIN_ROOT}/skills/gov-design-sync/references/coverage-check.md`: shared claim audit and blind probe engine used when `with-design` is active.
- `${CLAUDE_PLUGIN_ROOT}/shared/review-isolation.md`, `approval-gate.md`, `advisor.md`, and `host-t3.md`: shared isolation, two-surface gate, advisor, and optional T3 Code contracts.

## Error Handling

- `<HISTORY_SCRIPT>` exits non-zero → surface stderr via AskUserQuestion; do not silently skip discovery.
- An agent returns `NEEDS_CONTEXT` → supply what it names and re-dispatch once. `BLOCKED` or missing output file → retry once, then escalate via AskUserQuestion (or mark the slice as a disclosed gap if user elects to continue).
- Reviewer isolation unavailable → follow `<PLUGIN_ROOT>/shared/review-isolation.md`; do not treat an unavailable review as PASS.
- A decision hits `MAX_DISCUSS_ITERATIONS` without convergence → escalate with AskUserQuestion (`Accept with unresolved`, `Guidance`, `Abort`); unattended → mark `unresolved` and carry open findings to Gate 2.
- Consistency or coverage hits its cap → escalate via AskUserQuestion; never auto-approve Gate 1 or Gate 2.

## State Management

State persists to `.mz/task/<task_name>/state.md` under the project root, `${MZ_MEMORY_ROOT:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}`, resolved once at the start of the run. Schema is **v2**: line 1 is `schema_version: 2`; line 2 is `Status:` with one of `pending`, `running`, `blocked`, `complete`, `aborted_by_user` or `failed`, lowercase and unquoted; then `Phase`, `Started`, `phase_complete` (boolean) and `what_remains` (YAML list of strings), with skill-specific keys below them. Milestones go in `Phase`; the reason for `blocked` or `failed` goes in `what_remains`. Set `phase_complete: false` on phase entry and `true` once the phase's artifacts are written and its gates pass. Refresh `what_remains` on every phase transition; it is `[]` when `Status` is `complete`. Write the file after every phase and before every gate, and re-read it after compaction. Record decisions worth recalling under a heading that reads exactly `## Decisions`, placed before `## Notes`; mz-memory harvests them only once `Status` is `complete`. Under a heading that reads exactly `## Lessons`, add one line whenever a review finding is accepted and fixed, a step fails, gate feedback corrects a mistake, or an approved approach is reversed, in the form `- (review|failure|correction|change) WHEN <situation> → <what to do> — WHY <cause>`, concrete and under about 40 words; mz-memory harvests lessons whatever the `Status`. Treat a legacy `completed` as `complete`. On reading a `schema_version: 1` or unversioned file, put `schema_version: 2` on line 1 and `Status` on line 2, add the missing keys, and log the upgrade. Leave a file with a higher `schema_version` untouched: ask whether to Restart (archive it), start New (`_v2`) or Abort, and stop if nobody can answer.

The `## Clusters` and `## Backfill Decisions` tables in `state.md` are the run's durable memory across phases and resumes: update each row on every transition (and keep `## Decisions` reserved for recorded human decisions harvested by `mz-memory`). Append every produced file to `FilesWritten`.
