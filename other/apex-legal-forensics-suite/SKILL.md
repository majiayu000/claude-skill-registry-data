---
name: apex-legal-forensics-suite
description: "Use when organizing case meshes, dissecting dockets and transcripts, certifying FRE 902 digital/audio forensics, or coordinating litigation evidence workflows."
---

# APEX Legal & Evidentiary Forensics Router

Use when organizing case meshes, dissecting dockets and transcripts, certifying FRE 902 digital/audio forensics, or coordinating litigation evidence workflows. **Use standards to lift every deliverable to verified excellence—never to stall progress behind red tape.**

## The Prime Directive

```
AMPLIFY EVIDENTIARY PRECISION, PROVENANCE, AND COURT-READY RIGOR
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- The task matches one of the 5 specialist playbooks in the routing table below.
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
| `apex-casebuild-mesh` | Continuously organize a legal matter across repositories, cloud evidence stores, review systems, and task surfaces in... | Produce `CASEBUILD_MESH_MISSION_RESULT.md` with verified state... | [references/apex-casebuild-mesh.md](references/apex-casebuild-mesh.md) |
| `apex-forensic-litigation-sentinel` | Autonomous legal prosecution and investigative warfare: dissects judicial dockets, aligns minute-by-minute transcript... | Produce `FORENSIC_LITIGATION_SENTINEL_RECORD.md` upon mission... | [references/apex-forensic-litigation-sentinel.md](references/apex-forensic-litigation-sentinel.md) |
| `apex-legal-forensic-powerhouse` | Autonomous legal warfare and electronic cyber forensics command center enforcing FRE 902(13)/(14)-mapped, jurisdictio... | Produce `LEGAL_FORENSIC_POWERHOUSE_RECORD.md` upon mission com... | [references/apex-legal-forensic-powerhouse.md](references/apex-legal-forensic-powerhouse.md) |
| `apex-legal-warfare` | End-to-end litigation campaign orchestration, durable case evidence tracking, court filing deadlines, exhibit tetheri... | Produce `court-admissible-litigation-packet.md` upon mission c... | [references/apex-legal-warfare.md](references/apex-legal-warfare.md) |
| `apex-voice-forensics` | Evidentiary audio processing for Apple Voice Memos and court recordings with ENF acoustic grid analysis, WhisperX pho... | Produce `court-certified-voice-forensic-result.md` upon missio... | [references/apex-voice-forensics.md](references/apex-voice-forensics.md) |

## Executable Toolkit (Portable, Zero-Install)

Run directly from this skill directory with zero external packages (auto-links sibling bundled `legal-forensics` engine):

```bash
python3 scripts/run.py fre902 <file1> --case FEDERAL-CIVIL-ACTION
python3 scripts/run.py assertion-audit --text "Defendant committed wire fraud." --json
python3 scripts/run.py citations <filing.md> --json
python3 scripts/run.py damages --economic 100000 --treble --json
python3 scripts/run.py bates --pages 25 --prefix PLTF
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
