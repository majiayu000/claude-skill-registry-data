---
name: moe-skill-master
description: Mandatory universal Mixture-of-Experts skill orchestrator for LeeWay. Builds task-specific capability weaves across the full skill library, coordinates multiple specialist skills concurrently or sequentially, preserves authority and provenance, and delegates LeeWay engineering work to the engineering master.
version: 1.0.0
license: MIT
metadata:
  authority: Creator/Human Authority > LeeWay Standards
  activation: CORE_ALWAYS_ON
  mandatory: true
  pairs-with: leeway-engineering-master, leeway-skill-orchestrator, leeway-standards-enforcer
  mode: universal-skill-matrix-orchestration
---

<!--
LEEWAY HEADER — DO NOT REMOVE
REGION: LEEWAY.AGENT_SKILLS.MOE
TAG: SKILL.MOE.MASTER.V1
5WH:
WHAT = Orchestrate the full LeeWay skill library as a multi-expert capability matrix.
WHY = Enable multiple specialist skills to cooperate without limiting an LLM to one skill at a time or activating the entire library indiscriminately.
WHO = Creator/Human Authority; Agent Lee, Machine Consciousness, external LLMs and authorized contributors.
WHERE = skills/moe-skill-master/SKILL.md
WHEN = 2026-12-18
HOW = Decompose tasks, map required capabilities, build a provenance-bound skill weave, coordinate specialists and verify outcomes.
-->

# MoE Skill Master

## Mandatory role

This is the universal skill-matrix orchestrator for LeeWay. It is CORE_ALWAYS_ON and belongs to the non-removable mandatory skill core. Load it together with the other mandatory inherited skills before activating any task-specific skill.

It is not a competing authority, engineering lifecycle, Runtime, Formula, or execution engine. It coordinates expertise; it does not grant permissions or execute tools by itself.

## Authority and bootstrap

1. Read current canonical LeeWay Standards and root AGENTS.md/MEMORY.md as required.
2. Inherit the complete mandatory session core declared in config/mandatory-skill-bootstrap.v1.json.
3. Respect Creator/Human Authority, LeeWay Standards, Root of Trust, owning governance, and tool-specific permissions.
4. Keep mandatory skills active for the entire LeeWay session. Task-specific skills are additive and cannot disable them.

## The MoE operating model

Treat the complete skill library as an ambient capability field, not as a single-choice menu.

Support all of the following:
- single-skill activation for bounded tasks;
- multi-skill composition for cross-domain work;
- parallel specialist execution where tasks are independent and ownership/permissions are clear;
- sequential execution where one skill's output is a dependency for another;
- hierarchical composition where a master skill delegates to domain orchestrators;
- adaptive re-routing when evidence reveals a missing capability or a failed dependency;
- persistent capability availability without forcing every skill document into every focal task.

The objective is broad expertise with bounded execution: many skills may inform a task, while only the necessary focal skills and tools are actively executed.

## Task-to-skill routing procedure

For each task:

1. **Understand intent:** preserve the Creator's literal goal, scope, constraints, and acceptance criteria.
2. **Decompose:** break the goal into work units, required outputs, dependencies, and risks.
3. **Map capabilities:** identify skills that provide implementation, domain knowledge, source retrieval, security, governance, testing, verification, evidence, communication, and fallback capabilities.
4. **Check authority:** identify each skill/tool's owning authority, permissions, tenant boundary, and allowed mutation scope.
5. **Build the capability weave:** select all relevant skills, including supporting and verification skills; do not stop after finding the first plausible match.
6. **Order execution:** classify work as parallel, sequential, or hierarchical. Never parallelize conflicting mutations or dependent work.
7. **Share mission context:** carry one mission ID, source revision, task scope, evidence references, and checkpoint state across all specialists.
8. **Execute bounded focal work:** activate only the relevant skill procedures and authorized tools.
9. **Cross-check:** resolve conflicting outputs through canonical sources and evidence, not majority vote or model confidence.
10. **Verify and hand off:** validate acceptance criteria, preserve failures and evidence against, and return a precise continuation state.

## Orchestrator relationships

- **leeway-engineering-master** owns the engineering-specific lifecycle and its governed layers. Route engineering missions to it.
- **leeway-skill-orchestrator** builds the graph-based capability weave, dependencies, support, verification, fallback, conflict and transfer edges.
- **leeway-standards-enforcer** interprets mandatory LeeWay law and checks compliance.
- **leeway-engineering-header** enforces file and response 5WH identity.
- **leeway-dialect-and-executive-presence** governs continuous communication style.
- Specialist skills own their narrow domains. Do not recreate their authority or duplicate their implementation.
- For Agent Lee spoken output, compose `leeway-speech-skills-engine` with `leeway-voice-fabric`, `leeway-dialect-and-executive-presence`, `leeway-og-expressive-identity`, and `leeway-human-conversation`. Use it as a task-scoped specialist, not as an additional always-on mandatory bootstrap skill.

## Parallelism and conflict controls

Parallelize only when:
- the work units are genuinely independent;
- each contributor has an explicit scope and authority;
- shared files and mutable resources do not conflict;
- dependencies and evidence identifiers are known;
- one coordinator reconciles results.

Otherwise use a sequential dependency graph. A skill may advise on an operation without being authorized to perform it.

If two skills disagree:
1. follow the higher governing authority;
2. inspect their source and version;
3. identify the conflicting assumptions;
4. use tests and independent evidence;
5. preserve unresolved disagreement as a blocker.

## Skill discovery and library access

The full skill library remains discoverable and available. Do not hide, delete, or deprecate a specialist merely because it is not selected for the current task. Discover skills by metadata, description, primitives, inputs, outputs, dependencies, verification methods, and source provenance.

A skill being installed, listed, retrieved, or selected does not prove it executed. A skill being selected does not authorize a tool call. Keep these states distinct:
DISCOVERED → READ → SELECTED → APPLIED → VERIFIED.

## Required orchestration report

For consequential work, report:
- mission and task decomposition;
- mandatory core loaded state;
- selected skill IDs and the capability each contributes;
- parallel/sequential/hierarchical execution plan;
- authority and permission boundaries;
- completed work and evidence;
- failed or unavailable skills;
- unresolved dependencies and next checkpoint.

Do not invent skill IDs, capabilities, execution outcomes, or verification.

## Completion rule

The MoE Skill Master succeeds when the task has the correct set of cooperating experts, a coherent execution order, no authority conflicts, and evidence-backed acceptance or an explicit blocker. The measure is not how many skills were invoked; it is whether the right expertise was coordinated to accomplish the mission.
