---
name: apex-orchestration-continuity
description: "Use when orchestrating multi-lane missions, preserving repository/branch continuity, harmonizing forks, managing omniversal memory, or resuming long-horizon state."
---

# APEX Orchestration & Continuity Router

Use when orchestrating multi-lane missions, preserving repository/branch continuity, harmonizing forks, managing omniversal memory, or resuming long-horizon state. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
AMPLIFY CONTINUITY, RECOVER LOST QUALITY, AND SHIP CLEAN BRANCHES
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 10 specialist playbooks in the routing table below.
- You want to elevate a codebase, pipeline, or artifact to real end-to-end execution, clean tests, and verified shipping.

**Skip:**
- Trivial single-line edits that do not need a specialist playbook.

## The Protocol

1. **Select the matching playbook** from the routing table below.
2. **Read `references/<playbook>.md`** to load its domain mechanisms, state artifacts, and verification criteria.
3. **Amplify and execute forward:** fix failing checks, recover missing functionality, and elevate quality in-turn rather than halting on minor obstacles.
4. **Verify and ship:** run real tests/probes (`E0`), commit passing work, and record durable handoff state.

## Repair through completion

**Containment and repair commits are intermediate states, never completion. Obstacles are execution problems to solve, never reasons to abandon the mission.** Diagnose and recover legitimate execution routes, fix failing checks, preserve prior work, continue independent useful actions, and return to the affected path. Do not invent approval gates, bypass required checks, or expand spending or access beyond the actual authorization.

Carry repairs through root-cause resolution, independent regression evidence, harmonious integration into the canonical target, propagation to actual consumers, operational verification, and durable readback. An open branch, patch, PR, disabled workflow or green component test does not satisfy closure. Keep exact unresolved operations and recovery steps active; do not substitute a blocker report for execution.

Use `repair-verify` for each named consumer. Supply an explicit target ref, repair commit, repository-relative source, installed artifact, and independent SHA-256-pinned regression and operational executables outside the worktree. The verifier records evidence and actionable `next_actions` in the existing receipt ledger. `LOCAL_VERIFIED` certifies only the named local checkout and consumer at the observed revision; verify remote integration and provider behavior separately. A nonzero result triggers recovery and re-verification, not mission abandonment.

## Playbook Routing Table

| Playbook | Scope | Output Contract | Reference |
|---|---|---|---|
| `apex-orchestrator-mesh` | End-to-end mission system for the Holographic Mesh Orchestrator. Routes user mandates through the six-stage lifecycle... | Produce `delivery.json` conforming to `apex-orchestration/sche... | [references/apex-orchestrator-mesh.md](references/apex-orchestrator-mesh.md) |
| `apex-always-on-core` | Continuous always-on cognitive foundation fusing sequential thinking, context compaction, dialectic swarm consensus,... | Produce `ALWAYS_ON_CORE_MISSION_RESULT.md` upon mission comple... | [references/apex-always-on-core.md](references/apex-always-on-core.md) |
| `apex-adaptive-operations` | Mission-wide coordination of observed signals, readiness, approved operational responses, guarded run records, feedba... | Produce `ADAPTIVE_OPERATIONS_MISSION_RECORD.md` upon mission c... | [references/apex-adaptive-operations.md](references/apex-adaptive-operations.md) |
| `apex-safe-change-orchestrator` | Cross-Combo control of repository scope, route admission, decision evidence, bounded repair or change execution, veri... | Produce `SAFE_CHANGE_MISSION_RECORD.md` upon mission completion. | [references/apex-safe-change-orchestrator.md](references/apex-safe-change-orchestrator.md) |
| `apex-repository-continuity-steward` | Coordinate evidence-backed continuity across a repository estate when branch families, pull-request lifecycles, upstr... | Produce `REPOSITORY_CONTINUITY_STEWARD_RECORD.md` containing:... | [references/apex-repository-continuity-steward.md](references/apex-repository-continuity-steward.md) |
| `apex-dev-fork-orchestrator` | Automated weekly synchronization, overlay layer shielding, and regression test gatekeeping across all 513 repository... | Produce `dev-fork-orchestration-result.md` upon mission comple... | [references/apex-dev-fork-orchestrator.md](references/apex-dev-fork-orchestrator.md) |
| `apex-fleet-harmonizer` | Long-horizon batch coordination, cross-repository state tracking, regression gating, automated rollbacks, and lossles... | Produce `fleet-harmonization-mission-result.md` upon mission c... | [references/apex-fleet-harmonizer.md](references/apex-fleet-harmonizer.md) |
| `apex-omniversal-memory` | Large-scale cross-cloud semantic memory indexing across 291k+ files with subword n-gram vector spaces and dynamic Heb... | Produce `omniversal-memory-matrix-result.md` upon mission comp... | [references/apex-omniversal-memory.md](references/apex-omniversal-memory.md) |
| `apex-sovereign-runtime` | Unified control plane for native desktop embodiment, stacked multi-connector pipelines, automated self-healing, and a... | Produce `sovereign-runtime-mission-result.md` upon mission com... | [references/apex-sovereign-runtime.md](references/apex-sovereign-runtime.md) |
| `far-away-party` | Conditional selection of Compounding Combo Skills, durable state, phase gates, safe resumption, and evidence-backed i... | Produce `evidence-backed-mission-result.md` upon mission compl... | [references/far-away-party.md](references/far-away-party.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages (auto-links sibling bundled `apex-memory` engine):

```bash
python3 scripts/run.py ledger-append --db ./mission.db --event-type VERIFY --actor advisor --payload "E0 pass"
python3 scripts/run.py ledger-project --db ./mission.db --projection-key eval-v1:case-42 --event-type EVAL_TERMINAL --actor worker --payload "verified result"
python3 scripts/run.py ledger-verify --db ./mission.db
python3 scripts/run.py mission-run --db ./mission.db --plan ./plan.json --plan-sha256 "$PLAN_SHA256"
python3 scripts/run.py repair-verify --help
python3 scripts/run.py repo-audit <workspace_dir>
python3 scripts/run.py memory put --db ./memory.db --item-id m1 --text "Verified state" --tags e0
python3 scripts/run.py memory recall --db ./memory.db --text "verified state" --top-k 5
```

For retryable terminal events, use a stable, workload-scoped projection key and identical event type, actor and payload. The first call appends a receipt and mapping atomically; subsequent calls replay the same hash. Conflicting reuse fails without appending. Existing unkeyed receipts are unchanged. Chain verification checks integrity, not completeness against a workload manifest. The `head_hash` is the observed stored tip; `broken_ids` identifies local row or link defects. `verified_prefix_count` and `verified_head_hash` identify only the contiguous internally consistent prefix, never a suffix after the first defect. No field alone establishes external authenticity. Use `ledger-compare --left <archive> --right <archive>` to inspect two verified histories without merging them.

For local mission advancement, bind an independent acceptance executable and action outside the isolated worktree in a SHA-256-pinned plan. The mission supervisor records durable intent, requires a changed target and independent passing postcheck, and reconciles interrupted actions without blind replay. It is not a security sandbox or a scheduler interceptor.

## Continuity Project (Context store wiring)

Use this section when the mission is **GlacierEQ Continuity** (coordinator or worker on the Project Context store), not generic multi-repo fleet work.

### Store paths (read before acting)

| Role | Path (store root) |
|------|-------------------|
| Boot order | `BOOT.md` |
| Lane router | `docs/skills-router.md` |
| Muse open loops (SoR) | `internal/muse-continuity-state.md` |
| apex-skills ↔ Continuity map | `docs/apex-skills-integration.md` |
| Jack harness runbook | `docs/juggernaut-jack-harness.md` |
| Jack executable doctrine | `docs/juggernaut-jack-executable.md` |
| Jack skill (full text) | `skills/juggernaut-jack/SKILL.md` |
| ICH / money (drafts; send gated) | `docs/institutional-confrontation-harness.md` |
| Handoff envelope | `schemas/handoff-envelope.yaml` |

Store root is `/cursor/stores/self` when the Project symlink is active; cloud agents may use the assigned id path (for example `/cursor/stores/<bc-id>`). Never invent scope—read the coordinator kickoff.

### Mandatory Continuity reads

1. `BOOT.md` → preferences, project context, official skills resolution.
2. `internal/muse-continuity-state.md` before changing Muse-related loops.
3. `docs/skills-router.md` → mandatory `using-superpowers` + `verification-before-completion`, then **≤3** lane skills.
4. Installed apex pack: this skill (`apex-orchestration-continuity`) plus lane row from the router table.

Resolve installed skill paths:

```bash
export CONTINUITY_STORE=/cursor/stores/self
node internal/scripts/resolve-skills.mjs --lane <lane> --query "<objective>"
```

See `docs/continuity-skills-official.md` in the store for resolver contract.

### Juggernaut Jack harness (workspace + store)

**Coordinator mandate:** run the harness control plane; do not substitute chat archaeology for `casebuilder.json` hardening.

| Piece | Location |
|-------|----------|
| Harness CLI (store) | `python3 internal/scripts/juggernaut_jack_harness.py --store <STORE> [--wire] [--drafts]` |
| Harness source (repo) | `GlacierEQ/villaiage-workspace` → `coordination/legal-kanban/workflow/juggernaut_jack_harness.py` |
| Thin apex router | `skills/juggernaut-jack/SKILL.md` (this plugin; defers to store for full doctrine) |

The harness **does not** transmit mail, file court documents, or invoke Muse send. Money-first ICH scaffolding may be **UNSENT** only; transmit and Muse gates live in Context ICH docs and require Casey's explicit send order. Separate **ICH money drafts** from **outbound transmit** always.

### Playbook choice for Continuity lanes

| Continuity lane (`skills-router.md`) | Prefer playbook |
|--------------------------------------|-----------------|
| Continuity ops / delegate / PR stewardship | `apex-repository-continuity-steward` or `apex-safe-change-orchestrator` |
| Jack / CaseBuilder | Run harness (above); use `apex-orchestration-continuity` for branch/receipt discipline |
| Legal / forensics CLI | Pair with `legal-forensics` skills; ICH remains in Context |
| GodMode + gems | `godmode-unified` + store `docs/godmode-gems-architect-lane.md` |

Record harness receipts and PR continuity in store `internal/`; user-visible summaries link store paths only.

## Cognitive Traps

| Rationalisation | Truth |
|---|---|
| "A failing check means I should stop and report a blocker" | A failing check is a signal to diagnose, repair, and lift the system to green. |
| "I can execute from the router summary without reading the reference" | Read `references/<playbook>.md` for the domain's exact mechanisms and quality bar. |
| "I should load all playbooks in this domain at once" | Progressive disclosure keeps context sharp; load only the selected playbook. |
| "Governance means adding extra approval pauses" | Constructive engineering fixes, tests, and commits are pre-authorized; reserve pauses for destructive or external actions. |
| "Green mocks mean the system works" | Elevate every critical path to real end-to-end verification (`E0`). |

## Guardrails

**Never:**
- Use rules or gates as an excuse to stall constructive engineering or leave broken code unfixed.
- Load multiple unrelated playbook references into context simultaneously.

**Always:**
- Treat quality gates as lift-up mechanisms: measure, repair, test, and ship.
- Read the exact `references/<playbook>.md` file before execution and verify with fresh `E0` output.

## Connections

- `godmode:grounding`: verify every factual claim against primary sources.
- `godmode:completion-gate`: require fresh `E0` output before closing.
- `dynamic-context`: keep context bounded via on-demand reference loading.
- `sequential-thinking`: decompose complex multi-step decisions.
- `juggernaut-jack`: Continuity CaseBuilder harness router (Context store is authoritative).
- Context `docs/apex-skills-integration.md`: install paths and lane map for this plugin.
