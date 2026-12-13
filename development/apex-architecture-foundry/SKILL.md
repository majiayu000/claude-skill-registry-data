---
name: apex-architecture-foundry
description: "Use when designing multi-agent architectures, refactoring codebases, building agent foundries, running polyglot IPC, or executing full-lifecycle software engineering."
---

# APEX Architecture & Foundry Router

Use when designing multi-agent architectures, refactoring codebases, building agent foundries, running polyglot IPC, or executing full-lifecycle software engineering. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
ELEVATE EVERY ARCHITECTURE TO PRODUCTION RIGOR AND VERIFIED EXECUTION
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 8 specialist playbooks in the routing table below.
- You want to elevate a codebase, pipeline, or artifact to real end-to-end execution, clean tests, and verified shipping.

**Skip:**
- Trivial single-line edits that do not need a specialist playbook.

## The Protocol

1. **Select the matching playbook** from the routing table below.
2. **Read `references/<playbook>.md`** to load its domain mechanisms, state artifacts, and verification criteria.
3. **Amplify and execute forward:** fix failing checks, recover missing functionality, and elevate quality in-turn rather than halting on minor obstacles.
4. **Verify and ship:** run real tests/probes (`E0`), commit passing work, and record durable handoff state.

## Playbook Routing Table

| Playbook | Scope | Output Contract | Reference |
|---|---|---|---|
| `apex-agent-architect-core` | End-to-end AI agent design, multi-agent mesh topology synthesis, dynamic tool generation, bounded fan-out, and contra... | Produce `AGENT_ARCHITECT_RECORD.md` upon mission completion. | [references/apex-agent-architect-core.md](references/apex-agent-architect-core.md) |
| `apex-architectural-evolution-engine` | Continuous autonomous codebase modernization: diagnoses architectural bottlenecks, designs formal Architecture Decisi... | Produce `ARCHITECTURAL_EVOLUTION_MISSION_RESULT.md` upon missi... | [references/apex-architectural-evolution-engine.md](references/apex-architectural-evolution-engine.md) |
| `apex-autonomous-agent-foundry` | End-to-end agent manufacturing mission control: orchestrates multi-agent system architecture, persistent memory topol... | Produce `AGENT_FOUNDRY_MISSION_RESULT.md` upon mission complet... | [references/apex-autonomous-agent-foundry.md](references/apex-autonomous-agent-foundry.md) |
| `apex-autonomous-software-engineering` | Orchestrates the entire software engineering lifecycle across architecture mapping, syntax-aware refactoring, automat... | Produce `AUTONOMOUS_ENGINEERING_MISSION_RESULT.md` upon missio... | [references/apex-autonomous-software-engineering.md](references/apex-autonomous-software-engineering.md) |
| `apex-capability-foundry` | A controlled mission sequence that converts repeated evidence into a reusable, governed capability increment with rep... | Produce `CAPABILITY_FOUNDRY_MISSION_RECORD.md` upon mission co... | [references/apex-capability-foundry.md](references/apex-capability-foundry.md) |
| `apex-genius-mastery` | Forge, validate, and receipt Genius entities through the Genius-Mastery kernel with a live mind chassis: 6-tier epist... | Produce `GENIUS_MASTERY_MISSION_RESULT.md` upon mission comple... | [references/apex-genius-mastery.md](references/apex-genius-mastery.md) |
| `apex-polyglot-rosetta` | Multi-language systems compilation, translation, zero-copy IPC integration, and formal truth verification across 51 T... | Produce `polyglot-systems-result.md` upon mission completion. | [references/apex-polyglot-rosetta.md](references/apex-polyglot-rosetta.md) |
| `apex-strong-smart-execution-engine` | apex-strong-smart-execution-engine | `HANDOFF.md` | [references/apex-strong-smart-execution-engine.md](references/apex-strong-smart-execution-engine.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages:

```bash
python3 scripts/run.py ast-audit <target_path> --max-complexity 15 --strict
python3 scripts/run.py dep-graph <python_src_dir> --fail-on-cycles
python3 scripts/run.py polyglot-map <repo_dir>
```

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
