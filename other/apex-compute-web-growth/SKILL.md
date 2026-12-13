---
name: apex-compute-web-growth
description: "Use when optimizing ML compute meshes, running aerospace simulations, building Next.js/Vercel or WebGL experiences, or running data-driven growth experiments."
---

# APEX Compute, Sim, Web & Growth Router

Use when optimizing ML compute meshes, running aerospace simulations, building Next.js/Vercel or WebGL experiences, or running data-driven growth experiments. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
AMPLIFY THROUGHPUT, SIMULATION FIDELITY, AND MEASURED IMPACT
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 6 specialist playbooks in the routing table below.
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
| `apex-accelerated-compute-mesh` | Hardware-accelerated machine learning control plane: coordinates neural network quantization on Apple Neural Engine,... | Produce `ACCELERATED_COMPUTE_MISSION_RESULT.md` upon mission c... | [references/apex-accelerated-compute-mesh.md](references/apex-accelerated-compute-mesh.md) |
| `apex-aerospace-sim` | Orchestration of multi-vehicle aerospace simulations spanning orbital dynamics, Lambert transfer targeting, cryogenic... | Produce `aerospace-mission-result.md` upon mission completion. | [references/apex-aerospace-sim.md](references/apex-aerospace-sim.md) |
| `apex-web-build-system` | Mission-wide routing from repository reconnaissance through visual direction, browser implementation, justified full-... | Produce `WEB_BUILD_MISSION_RECORD.md` upon mission completion. | [references/apex-web-build-system.md](references/apex-web-build-system.md) |
| `apex-vercel-web-foundry` | Full-stack modern web engineering foundry spanning Next.js, Turbopack, edge functions, serverless KV storage, and con... | Produce `VERCEL_WEB_FOUNDRY_RECORD.md` upon mission completion. | [references/apex-vercel-web-foundry.md](references/apex-vercel-web-foundry.md) |
| `apex-interactive-engine` | Interactive 2D/3D media engineering, WebGL canvas rendering, procedural generative mathematics, and low-latency inter... | Produce `INTERACTIVE_ENGINE_RECORD.md` upon mission completion. | [references/apex-interactive-engine.md](references/apex-interactive-engine.md) |
| `apex-growth-intelligence` | Data-driven growth engineering, automated conversion rate optimization (CRO), competitive positioning extraction, and... | Produce `GROWTH_INTELLIGENCE_RECORD.md` upon mission completion. | [references/apex-growth-intelligence.md](references/apex-growth-intelligence.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages (auto-links sibling bundled `apex-runtime` engine):

```bash
python3 scripts/run.py science-bench --orbit-days 30
python3 scripts/run.py ab-stats --a-conv 120 --a-total 1000 --b-conv 158 --b-total 1000
python3 scripts/run.py web-audit <web_dir>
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
