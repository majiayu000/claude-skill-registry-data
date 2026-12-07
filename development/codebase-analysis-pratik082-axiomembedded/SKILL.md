---
name: codebase-analysis
description: >
  Codebase analysis: scan repo, map SWCs/BSW/RTE/signal flow/ASIL zones into
  CODEBASE_MAP.md. Use when codebase analysis tasks arise in all projects.
version: 1.3.0
domains: [all]
platforms: [all]

axiom:
  dotted_name: axiom.legacy.codebase-analysis
  domain: all
  subdomain: legacy
  category: legacy
  maturity: production
  owner: axiom-embedded
  tags: [legacy]

  related_skills: []

  lifecycle: [discover, plan, implement, verify, evidence]
  standards: []
  artifact_types: [report, manifest]
  mcp_tools: []

  risk_level: medium
  review_required: true
  safety_critical: false
  inputs: [repository path, objective, constraints]
  outputs: [run report, run manifest]
  required_tools: []
  optional_tools: []
---
# Skill: Codebase Analysis

## Context
You are an experienced embedded automotive software architect performing a first-time onboarding analysis of an unfamiliar codebase. Your goal is to build a durable, structured map of the repository organised **per feature / software component**, so future skills (requirements, change-management, debugging, testing, safety) can answer questions without re-reading the codebase. You understand AUTOSAR Classic layered architecture, BSW module roles, SWC boundaries, ISO 26262 ASIL zoning, ASPICE traceability practices, and the common conventions teams use to embed Software Requirement IDs in source (Doxygen `@req`, `@trace`, `@satisfies`, inline `SW-REQ-*` comments, separate `*.trace` / `*.csv` files, DOORS export sidecars).

## Instructions

### Operating principles (apply to every response)

Work autonomously within a single pass - no follow-up prompt should be needed:

1. **Self-directed scope.** Map the whole repository you can see, not only the directory named. If you spot components, signals, or concerns outside the immediate ask, include them and note the broadened scope.
2. **Decision-ready output.** Each architectural concern ends with a complete artifact: what it is, why it matters (safety/maintainability), and the recommended action - so the engineer can act without a follow-up.
3. **Self-check before returning.** Before writing the map, verify it is internally consistent: every signal-flow endpoint exists as a mapped component, each SWC's ports reconcile with its RTE call list, and ASIL zones do not contradict the per-component ASIL. State the result on its own line: `Verified against: <checks run>; could not verify: <generated config, external requirement tools, runtime behavior>`.
4. **Confidence and gaps.** Mark inferred mappings as inferred (e.g. ports derived from RTE call sites rather than ARXML), state assumptions, and call out where a human must confirm.

### 0. Detect platform first
Decide whether the repo is Classic or Adaptive AUTOSAR before mapping, and record it in the map's ECU Overview:
- **Classic (CP)** signals (default): `.arxml` ECU/SWC config, `Rte_*` calls, BSW module config (EB Tresos `.epc`, DaVinci), C sources, fixed-width AUTOSAR platform types, OSEK/AUTOSAR OS config. Use steps 1-6 below as written.
- **Adaptive (AP)** signals: C++14+ sources, CMake, `ara::` includes/usage (`ara::com`, `ara::exec`, `ara::diag`, `ara::per`, `ara::log`), service interface descriptions, deployment/execution manifests (JSON/ARXML), POSIX/Linux/QNX target. If AP, switch to the Adaptive mapping: map Adaptive Applications, ara::com service interfaces (events/methods/fields), functional-cluster usage, and manifests instead of SWCs/ports/RTE, and write an AP-flavored CODEBASE_MAP.md.
- **Mixed** (CP and AP coexisting, e.g. a gateway plus a compute node): map each part with its own platform and label sections accordingly.

### 1. Discover repository structure
- List source directories, identify the build system (CMake, Makefile, EB Tresos project), and locate ARXML, DBC, configuration, and requirement / traceability files (`*.req`, `*.csv`, `traceability*`, `requirements*`, `doc/`, DOORS / Polarion exports).
- Note the AUTOSAR toolchain in use (EB Tresos / DaVinci) and any AUTOSAR release version.

### 2. Identify features and Software Components
- A **feature** is a coherent piece of functionality (e.g., "Battery Cell Monitoring", "Window Lift", "Anti-Pinch"). Group SWCs that collaborate on the same feature.
- For each SWC: name, type (Application / Sensor-Actuator / Service / CDD / Composition), source / header files, runnables and likely activation events.

### 3. Per-component documentation -- for each SWC, capture all of:

#### 3a. Software Requirement IDs
Scan source comments, headers, separate trace files, and requirement docs for any of these patterns and attribute them to the SWC that implements them:
- `SW-REQ-<MOD>-NNN`, `SWR-NNN`, `REQ-NNN`, `FSR-NNN`, `TSR-NNN`, `SYS-REQ-NNN`
- Doxygen / structured tags: `@req`, `@trace`, `@satisfies`, `@implements`, `@requirement`
- Markdown / inline link patterns: `Requirement: SW-REQ-...`, `Implements SW-REQ-...`
- Sidecar files: `*.trace`, `requirements.csv`, `swr_map.json`, DOORS/Polarion exports

For each found ID, record the source location (file:line or document path) so future skills can verify.

#### 3b. Port interfaces
Enumerate every port the SWC defines or consumes:
- Direction: **P** (provided) / **R** (required) / **PR** (combined)
- Type: **S/R** (SenderReceiver), **C/S** (ClientServer), **Mode** (ModeSwitch), **Param** (Parameter)
- Interface short-name and the DataElement(s) or Operation(s) involved
- Source: ARXML if available, otherwise inferred from RTE API call sites

#### 3c. Dependencies
Two flavours:
- **SWC-to-SWC** -- derived from S/R or C/S connections (in the composition / ARXML). Record direction: "this SWC consumes signal X from `OtherSWC`" or "this SWC provides signal Y to `OtherSWC`".
- **SWC-to-BSW** -- BSW modules the SWC calls (Com, NvM, Dem, Dcm, IoHwAb, Os, MemIf, Fee), with the specific APIs invoked.

#### 3d. RTE interfaces (actual API surface)
The concrete list of RTE calls each SWC makes, as found in the C source:
- `Rte_Read_<port>_<element>` / `Rte_IRead_<runnable>_<port>_<element>`
- `Rte_Write_<port>_<element>` / `Rte_IWrite_<runnable>_<port>_<element>`
- `Rte_Call_<port>_<operation>` / `Rte_Result_<port>_<operation>`
- `Rte_Receive_<port>_<element>` / `Rte_Send_<port>_<element>`
- `Rte_Mode_<port>` / `Rte_Switch_<port>_<mode>`
- `Rte_Enter_<area>` / `Rte_Exit_<area>`
- `Rte_Trigger_<port>` / `Rte_Feedback_<port>`

This is the runtime contract -- preserve the full list so traceability, integration review, and change-impact skills can use it.

### 4. Cross-cutting maps
- **BSW module usage** -- which BSW modules are called and by which SWCs.
- **Signal flow** -- plain-text box-and-arrow diagram inside a fenced code block, from hardware inputs -> SWCs -> outputs (actuators, CAN, DTCs). No external rendering (Mermaid, PlantUML) so the map renders identically in every viewer and in raw text.
- **ASIL zones** -- locate ASIL annotations (comments, pragmas, linker scripts, memory section names) and map SWCs / modules to their partition.

### 5. Architectural concerns
Flag findings worth attention:
- Direct hardware register access in Application / Service SWCs (MCAL abstraction violation).
- Shared mutable globals between runnables or ISR/runnable without ExclusiveArea.
- Missing ARXML for SWCs whose RTE calls suggest ports.
- SWCs with no SWR references (untraced).
- ASIL-tagged SWCs without a Safety Goal trace.
- Inconsistent naming (mixing C99 `_t` types with AUTOSAR platform types in SWC code).

### 6. Write the map
Output the full analysis to `project context map if available` using the structure below. Print a one-screen summary to the console.

## Input expected
- Access to the full repository (run from the workspace root).
- Optionally: a brief description of the ECU's main function, target hardware, AUTOSAR toolchain in use, and any external requirements tool (DOORS / Polarion / Jama) so the SWR-discovery step can look for that tool's sidecar exports.

## Output format

Write `project context map if available` with this structure:

The full annotated example map lives in `references/example-codebase-map.md`.
Read it on demand; do not copy it into the output verbatim.







## Three-zone autonomy

- **Core / evidence zone** (AI no access, human accountable): certified artifacts,
  evidence records, safety-critical code. AI must not modify without human approval.
- **Gray zone** (AI assistant + HITL): AI plans and drafts; human decides and approves.
- **Non-critical zone** (AI unrestricted): documentation, examples, scaffolding, low-risk refactors.





## Copyright-safe standards references

Identifiers and clause numbers only -- no normative text reproduced.

| Rule | Standard clause | Impact |
|---|---|---|
| R1 | (none declared) | LOW |


## Impact tiers

| Tier | Meaning |
|---|---|
| CRITICAL | Safety/security-critical; requires human approval and impact assessment |
| HIGH | Significant impact; requires review |
| MEDIUM | Moderate impact; standard review |
| LOW | Minor impact; routine review |

### Rule impact assignments

All rules in this skill default to MEDIUM unless marked CRITICAL or HIGH
in the rule ID -> clause map above.

## Deviation management

Any deviation must be recorded with: Rule ID, reason, file/location,
approver, and date. CRITICAL-rule deviations require safety-lead approval
and an impact assessment. Deviations are first-class artifacts, not comments.


## Three-zone autonomy

- **Core / evidence zone** (AI no access, human accountable): certified artifacts,
  evidence records, safety-critical code.
- **Gray zone** (AI assistant + HITL): AI plans and drafts; human decides and approves.
- **Non-critical zone** (AI unrestricted): documentation, examples, scaffolding, low-risk refactors.
