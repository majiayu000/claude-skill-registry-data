---
name: juggernaut-jack
description: >
  Thin router for Continuity Juggernaut Jack — CaseBuilder harness, execution queues,
  UNSENT drafts only. Full doctrine and executable stack live in the Continuity Context store;
  harness source also on GlacierEQ/villaiage-workspace main. No outbound transmit in Jack executable.
origin: Continuity Context store (Casey Barton)
---

# Juggernaut Jack (Continuity router)

Jack is **trial counsel encoded as the CaseBuilder control plane** — harness projections, wire/ingest loops, money-first ICH drafts, exhaustive investigation outputs. This apex-skills entry **does not** replace Context; it tells coordinators and workers where to read and how to run.

## Read first (Context store)

Use the Continuity Project store (`/cursor/stores/self` when symlinked, or your assigned store id):

| Artifact | Path (under store root) |
|----------|-------------------------|
| Boot | `BOOT.md` |
| Skills router | `docs/skills-router.md` |
| Muse ledger (SoR) | `internal/muse-continuity-state.md` |
| Harness runbook | `docs/juggernaut-jack-harness.md` |
| Full Jack doctrine | `docs/juggernaut-jack-executable.md` |
| Authoritative skill text | `skills/juggernaut-jack/SKILL.md` |
| Money / ICH (separate from transmit) | `docs/institutional-confrontation-harness.md` |
| apex-skills lane map | `docs/apex-skills-integration.md` |

Also read `preferences.md`, `docs/project-context.md`, and `schemas/handoff-envelope.yaml` when assigned work.

Resolve lane skills:

```bash
export CONTINUITY_STORE=/cursor/stores/self
node internal/scripts/resolve-skills.mjs --lane juggernaut-jack --query "<task>"
```

Pair with Continuity **mandatory** superpowers (`using-superpowers`, `verification-before-completion`) per `docs/skills-router.md`.

## Run harness (executable)

Stdlib harness — **does not send** mail, court filings, or Muse messages. ICH money drafts may be prepared **UNSENT**; transmit and Muse send gates stay in Context ICH docs and explicit Casey orders.

```bash
python3 internal/scripts/juggernaut_jack_harness.py --store /cursor/stores/self
python3 internal/scripts/juggernaut_jack_harness.py --store /cursor/stores/self --wire
python3 internal/scripts/juggernaut_jack_harness.py --store /cursor/stores/self --wire --drafts
```

Optional Goal-Bridge seal:

```bash
python3 internal/scripts/jack_goal_bridge.py --store /cursor/stores/self
```

**Canonical script tree (sync target):** `GlacierEQ/villaiage-workspace` → `coordination/legal-kanban/workflow/` (`juggernaut_jack_harness.py`, `jack_casebuilder.py`, layout helpers). Context store mirrors under `internal/scripts/` when materialized.

**Loop:** `GO GET → FORM → INGEST → WIRE → PROJECT → WRITE RECEIPTS → READ BACK → REPEAT`

Outputs live under `internal/jack-harness/` (projection JSON, execution queue, gap digest, receipts). A run is incomplete without a receipt, queue readback, and one acquisition attempt or **named** blocker.

## Hard stops (binding)

- No spend, delete, TRAP resend, or **transmit** without Casey's explicit order this turn.
- Jack **projects**, **ingests**, **fills** — send policy is outside the harness executable.
- No Muse send inside the Jack harness; Muse gates remain in ICH / coordinator workflow.
- Gap lists without an acquisition attempt logged = coordination failure.

## Connections

- `apex-orchestration-continuity`: multi-lane continuity and branch stewardship for the Continuity Project.
- `legal-forensics` / `apex-legal-forensics-suite`: FRE tooling when harness queues cite forensics CLI work.
- `godmode-unified`: Goal-Bridge completion gate pattern (metric / threshold / evidence / rollback).
- Context ICH: money-first drafts; not a substitute for harness graph work.