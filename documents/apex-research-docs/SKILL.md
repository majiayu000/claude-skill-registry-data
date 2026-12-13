---
name: apex-research-docs
description: "Use when running deep multi-source research with contradiction probes and Diamond review, or generating living architectural documentation and OpenAPI specs."
---

# APEX Research & Documentation Router

Use when running deep multi-source research with contradiction probes and Diamond review, or generating living architectural documentation and OpenAPI specs. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
AMPLIFY RESEARCH DEPTH WITH PRIMARY SOURCES AND LIVING DOCS
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 2 specialist playbooks in the routing table below.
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
| `apex-max-research-engine` | Turn ordinary questions, strategic investigations, legal/evidentiary analysis, technical reconnaissance, and formal d... | Produce `MAX_RESEARCH_MISSION_RESULT.md` containing Executive... | [references/apex-max-research-engine.md](references/apex-max-research-engine.md) |
| `apex-docgen-synthesis` | Living architectural codex generation, AST docstring extraction, and OpenAPI contract synthesis. | Produce `DOCGEN_SYNTHESIS_MISSION_RECORD.md` upon mission comp... | [references/apex-docgen-synthesis.md](references/apex-docgen-synthesis.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages:

```bash
python3 scripts/run.py docgen <python_src_dir> --out CODEX.md
python3 scripts/run.py openapi-scan <python_src_dir>
python3 scripts/run.py epistemic-audit <report.md> --strict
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
