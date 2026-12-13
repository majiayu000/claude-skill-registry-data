---
name: apex-cloud-security
description: "Use when architecting PostgreSQL/DuckDB/Rclone backends, hardening cloud containers, running red-team security audits, or executing AST self-healing repairs."
---

# APEX Cloud, Backend & Security Router

Use when architecting PostgreSQL/DuckDB/Rclone backends, hardening cloud containers, running red-team security audits, or executing AST self-healing repairs. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
AMPLIFY SYSTEM RESILIENCE, TEST COVERAGE, AND SELF-HEALING REPAIRS
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 4 specialist playbooks in the routing table below.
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
| `apex-backend-infrastructure-engine` | Colossal backend infrastructure across PostgreSQL / Supabase, Cap'n Proto RPC, DuckDB, and Rclone multi-cloud storage. | Produce `BACKEND_INFRASTRUCTURE_MISSION_RESULT.md` upon missio... | [references/apex-backend-infrastructure-engine.md](references/apex-backend-infrastructure-engine.md) |
| `apex-secure-cloud-foundry` | Long-horizon cloud microservice lifecycle engineering: unifies typed API integration, multi-stage Docker containeriza... | Produce `SECURE_CLOUD_MISSION_RESULT.md` upon mission completion. | [references/apex-secure-cloud-foundry.md](references/apex-secure-cloud-foundry.md) |
| `apex-cybersecurity-sentinel` | Autonomous enterprise cybersecurity defense, red-team penetration modeling, privilege escalation detection, and zero-... | Produce `CYBERSECURITY_SENTINEL_RECORD.md` upon mission comple... | [references/apex-cybersecurity-sentinel.md](references/apex-cybersecurity-sentinel.md) |
| `apex-self-healing-forge` | Autonomous closed-loop code diagnosis, AST traceback localization, strong and smart surgical patching, and regression... | Produce `self-healing-forge-result.md` upon mission completion. | [references/apex-self-healing-forge.md](references/apex-self-healing-forge.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages:

```bash
python3 scripts/run.py secret-scan <target_path> --strict
python3 scripts/run.py hardening-audit <target_path> --strict
python3 scripts/run.py self-heal-check <target_path>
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
