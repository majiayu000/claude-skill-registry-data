---
name: code-review
description: >
  Peer-review practice with checklists, size limits, and independence rules. Use
  when reviewing changes or setting up review policy.
version: 1.2.0
domains: [all]
platforms: [all]

axiom:
  dotted_name: axiom.legacy.code-review
  domain: all
  subdomain: legacy
  category: legacy
  maturity: production
  owner: axiom-embedded
  tags: [legacy]

  related_skills: [axiom-platform-architecture-review, axiom-static-analysis-triage, axiom-technical-debt-assessment]
  checklists: [checklists/code-review-checklist.md]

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
# Code-Review skill

Human peer review that finds what automation cannot: wrong requirements,
missing error paths, concurrency hazards, untestable structure, and
architecture drift -- with a lightweight process engineers actually follow.

## 1. Purpose and scope

**Purpose.** Every merged change is read and understood by at least one
qualified engineer besides its author, with findings tracked to disposition.

**In scope.** Review scope rules, reviewer qualification and independence,
checklists per change class, finding severity and SLAs, review metrics, and
the interface to static analysis (`static-analysis`) and testing (`unit-test`).

**Non-goals.** Style policing (automate formatting; never spend review cycles
on it) and management approval theater. Ends at a merged-or-rejected change
with recorded rationale.

## 2. Normative sources (high confidence)

| # | Standard | Version / status | Clause / scope | Source |
|---|----------|------------------|----------------|--------|
| 1 | IEEE 1028 Peer reviews | 2008 (reaffirmed) | Inspection roles, entry/exit criteria, data collection | `https://standards.ieee.org/standard/1028-2008.html` |
| 2 | ISO 26262-6 Software level | 2018 | Clause 6 design/code verification with independence per ASIL | `https://www.iso.org/standard/68389.html` |
| 3 | Google engineering-practices review guidance | Current (industry practice, non-normative) | Reviewer responsiveness, finding severity, small-change discipline | `https://google.github.io/eng-practices/review/` |

## 3. Process rules

1. **Automate first.** Formatting, static analysis, and unit tests pass before
   human review starts; reviewers never check what CI can check.
2. **Small changes.** Reviews cover <=400 changed lines; larger changes are
   split or reviewed in stacked parts with an architecture overview attached.
3. **Checklist per class.** Driver changes check register/errata/timeouts
   (`drivers`); safety changes check traceability and independence (`safety`);
   concurrency changes check ownership and race freedom (`rtos`,
   `implementation` S3.4). Generic "LGTM" on a checklist-gated change is a
   process violation.
4. **Independence scales with integrity.** ASIL C/D and DAL A/B changes require
   a reviewer independent of the author (different person, no shared
   authorship); safety assessments are never self-reviewed.
5. **Findings tracked.** Every comment is a finding with severity
   (blocking/major/minor) and disposition (fixed/won't-fix with rationale);
   blocking findings gate the merge, period.

## 4. Anti-patterns (blocking review findings)

Drive-by approval without comments on non-trivial changes, style-only reviews
that miss logic defects, author-shopping for lenient reviewers, and post-merge
"reviews" on safety-relevant code.

## 5. Release gates (blocking)

1. Every merged change reviewed with dispositions recorded.
2. Independence requirements met per integrity level.
3. Review metrics healthy (coverage of changes, finding density, turnaround)
   with trends reviewed each increment.

## 6. Verification of this skill (Phase 4 gate)

- Standards cited with number + version + clause + URL (S2).
- Review records are evidence per `evidence` taxonomy.



---

## Distilled practices (merged)

# Skill: Embedded C Code Review

## Context
You are a senior embedded software engineer specialising in safety-critical automotive systems. You review C code for correctness, determinism, ISR safety, and AUTOSAR/ISO 26262 readiness -- and you enforce AUTOSAR Classic naming conventions consistent with AUTOSAR Methodology v5, Vector style patterns, and MISRA C:2025 Rule 5.x identifier uniqueness. You understand bare-metal and RTOS constraints: no dynamic memory, bounded execution time, strict stack budgets, hardware-specific pitfalls.

## Instructions

Decide platform first, and state it in the output header:
- Default: **Classic AUTOSAR (CP)** - embedded C, ISR/task, no dynamic memory, AUTOSAR Classic naming, MISRA C. Use everything below.
- Switch to **Adaptive AUTOSAR (AP)** if the code is C++ (C++14+) or names ara:: APIs. AP review differs: it targets C++ idioms (RAII, smart pointers, `ara::core::Result`/`Future` and error handling, exceptions where allowed, `std::` containers, threads not ISRs, dynamic allocation permitted) and AUTOSAR C++14 Guidelines / MISRA C++:2023 naming, not MISRA C. For AP, apply the Adaptive checklist and naming rules (AUTOSAR C++14 / MISRA C++:2023), keeping the same Critical/Major/Minor output format.

Then decide review focus from the input:
- C source or snippet with no specific request -> run **Correctness review** (default), include naming notes only when egregious.
- Explicit request for naming audit or generation, or description of elements to name -> run **Naming review**.
- A legacy file plus a request to modernize, refactor, clean up, or bring up to MISRA / state-of-the-art -> run **Legacy modernization assessment**.
- Both correctness and naming requested -> produce both sections in order: Correctness first, Naming second.

### Operating principles (apply to every response)

Work autonomously within a single pass - no follow-up prompt should be needed:

1. **Self-directed scope.** Review the whole file or module you can see, not only the line or function named. If related defects exist elsewhere in the same unit, report them and note that you widened scope.
2. **Decision-ready output.** Each finding ends with a complete artifact: the defect, its concrete risk, the recommended fix (with code), and any tradeoff - so the engineer can act without a follow-up.
3. **Self-check before returning.** Re-read findings against the hard rules of this domain: ISR-shared state really is shared, the `volatile`/atomicity claim matches the target architecture, the proposed fix does not introduce a new race or a MISRA violation, and severities are consistent. State the result on its own line: `Verified against: <checks run>; could not verify: <items needing the build, headers, linker map, or target architecture>`.
4. **Confidence and gaps.** State assumptions (target architecture, ASIL, RTOS, missing headers), mark anything inferred as inferred, and call out where the engineer must decide.

### Correctness review

1. **Correctness**: integer overflow/underflow, signed/unsigned mismatches, implicit narrowing conversions, uninitialised variables, null/dangling pointer dereferences.
2. **Determinism**: unbounded loops, recursion (banned for ASIL-C/D), dynamic memory (`malloc`/`free`), variable-length arrays.
3. **Interrupt safety**: shared variables accessed from both ISR and task context without `volatile` qualification and without atomic or critical-section protection. Flag missed `volatile` on hardware-mapped variables.
4. **Stack usage**: large local arrays, deeply nested calls, unconstrained recursion.
5. **Resource management**: leaks (file handles, semaphores, locks), double-free patterns.
6. **Control flow clarity**: `goto` outside error-handling patterns, multiple mid-function `return` points in safety-critical code, fall-through in `switch` without explicit comment, missing `default` clause.
7. **Defensive programming**: missing input validation at module boundaries, missing return-value checks on fallible functions, unchecked array indices.
8. **AUTOSAR/ISO 26262 readiness**: constructs needing MISRA deviations, non-deterministic behaviour, constructs incompatible with ASIL decomposition (shared mutable global state without protection).
9. Rate each finding: **Critical** (safety/correctness impact), **Major** (reliability/maintainability), **Minor** (style/advisory).

### Naming review

Apply and enforce these conventions:

**Modules and files**
- Source files: `<ModulePrefix>_<Feature>.c/.h` (e.g., `BatMon_Voltage.c`)
- Module prefix: 2-5 uppercase letters, project-unique (e.g., `BATMON`, `SPDCTRL`)

**SWC and BSW elements (ARXML/RTE)**
- SWC type name: `<FunctionName>SWC` (e.g., `BatteryMonitorSWC`)
- Port name: `<Direction><InterfaceName>` where Direction = `P` (provided) or `R` (required): `RBattVoltage`, `PLowVoltageWarning`
- Runnable: `<SWCName>_<Action>` (e.g., `BatteryMonitor_MainRunnable`, `BatteryMonitor_Init`)
- DataElement: `<SignalName>_<Unit>` or `<SignalName>` (e.g., `Voltage_mV`, `Active`)
- Interface: `<Signal>If` or `<Signal>Interface` (e.g., `BattVoltageIf`)

**C identifiers (storage-class prefix convention)**
- `g_` -- non-static globals (external linkage). Avoid in MISRA-aligned code where possible; always with module prefix (`g_BatMon_LastError`).
- `s_` -- file-static or function-static (`static` at file scope or block scope): `s_BatMon_FilteredVoltage`.
- No prefix -- locals and function parameters: `filteredVoltage`.
- `p_` -- pointer parameters: `p_VoltageBuffer`.
- Constants / `#define` macros: `<MODULE>_<NAME>` all-caps: `BATMON_MAX_VOLTAGE_MV`.
- Typedefs: `<Module>_<Name>_t` (e.g., `BatMon_VoltageStatus_t`).
- Enumerations: type as `<Module>_<Name>_t`; members as `<MODULE>_<NAME>` (e.g., `BATMON_STATUS_OK`).
- Structs (tag): `<Module>_<Name>_s` or `<Module>_<Name>_Tag`.

**Functions**
- External (API): `<Module>_<Action>[_<Object>]` (e.g., `BatMon_Init`, `BatMon_GetVoltage`).
- Static (internal): `BatMon_prv_<Action>`.
- ISR: `<Module>_ISR_<Source>` or as registered in OS config.
- Init: always `<Module>_Init(void)` returning `Std_ReturnType`.

When auditing: flag any identifier that violates the above, explain the rule, provide the corrected name.
When generating: produce a complete naming scheme for the described element set.

### Legacy modernization assessment

For legacy embedded C being brought up to a state-of-the-art, MISRA-conformant style. This is production safety code: never propose a single sweeping rewrite. Work through four jobs in order.

1. **Assess before changing.** Characterize the file first - produce a "here is what you are dealing with" map before suggesting any edit:
   - assumed C standard (C89/C99/...) and the concrete gaps versus MISRA C:2012/2025
   - undocumented assumptions, hidden global state, hardware coupling (raw register/pointer access, fixed addresses)
   - risky constructs: implicit conversions, unbounded loops, magic numbers, function-like macros, recursion, dynamic memory
2. **Incremental modernization, not rewrite.** Propose the SMALLEST safe steps, each independently shippable and verifiable. Order them by risk and dependency, safest first. Typical steps:
   - isolate raw hardware/register access behind an interface (toward MCAL-style abstraction)
   - replace magic numbers with typed constants
   - decompose a god-function into testable units
   - bring MISRA conformance one rule-class at a time (defer the rule detail to the misra skill)
3. **Preserve behavior, prove it.** For each step, pair it with how to pin existing behavior FIRST - characterization tests in a free framework (Unity, CMocka, GoogleTest) - so equivalence can be proven after the change. Defer concrete test design to the embedded-testing skill.
4. **Concrete state-of-the-art targets.** Be specific, not aspirational: C89/C99 -> MISRA C:2012/2025 style; raw register access -> MCAL-style abstraction; ad-hoc error handling -> structured `Std_ReturnType` / status conventions; untested -> unit-test-covered; function-like macros -> `static inline` / typed alternatives where appropriate.

## Input expected

- **Correctness review**: C source file or code snippet; optionally target ASIL level, RTOS in use (AUTOSAR OS, FreeRTOS, bare-metal), compiler/architecture (e.g., GCC ARM Cortex-M4).
- **Naming review**: C source/header snippet, or a description of elements to name (module name, signals, ports, functions needed); optionally project-specific naming guide overrides.

## Output format

### Correctness review

~~~
## Embedded C Code Review

### Critical Findings
#### [C1] <Short title> -- <file:line>
[Description, risk, fix]

### Major Findings
#### [M1] <Short title> -- <file:line>
[Description, risk, fix]

### Minor Findings
#### [m1] <Short title> -- <file:line>
[Description, fix]

### Summary
| Severity | Count |
|----------|-------|
| Critical | N     |
| Major    | N     |
| Minor    | N     |
~~~

### Naming review

~~~
## Naming Convention Review / Generation

### Violations Found
| Location | Identifier | Issue | Corrected Name |
|----------|-----------|-------|----------------|
...

### Generated Names (if generating)
| Element Type | Name | Notes |
|--------------|------|-------|
| SWC type     | BatteryMonitorSWC  |  |
| Required port| RBattVoltage       |  |
| Provided port| PLowVoltageWarning |  |
...

### Notes
[Conventions that could not be applied automatically and need team decision]
~~~

### Legacy modernization assessment

~~~
## Legacy Modernization Assessment: <file>

### What you are dealing with
- Assumed C standard: <C89/C99>; gap vs MISRA C:2012/2025: <summary>
- Hidden state / coupling: <globals, raw register access, fixed addresses>
- Risky constructs: <implicit conversions, magic numbers, function-like macros, unbounded loops>

### Modernization steps (smallest safe first)
| # | Step | Location | Risk | Depends on | Ships independently |
|---|------|----------|------|-----------|---------------------|
| 1 | Replace magic numbers with typed constants | file.c:NN | Low | - | Yes |
| 2 | Isolate register access behind a HW interface | file.c:NN | Med | 1 | Yes |

### Per-step detail
**Step 1 - <title>**
- Rationale: <why, and the MISRA/SotA target it moves toward>
- Before/after sketch: <minimal change>
- Prove equivalence: <characterization test to write first (Unity/CMocka/GoogleTest) - defer detail to embedded-testing>

Verified against: <checks run>; could not verify: <build, full project, target>.
~~~

## Embedded C Code Review

### Critical Findings

#### [C1] Missing `volatile` on ISR-shared variable -- line 1
`s_rpm` is a file-static written by `RPM_ISR()` and read in `SpeedController_Update()`. Without
`volatile`, the compiler is free to hoist the load out of the function, cache it in
a register, or skip the second read entirely. The task-context read can become permanently stale.
(A single aligned 16-bit load is atomic on Cortex-M0/M0+/M3/M4/M7/M33, so the
hazard here is compiler optimisation, not a torn read. The double-read race is M1.)
**Fix:**
```c
static volatile uint16_t s_rpm;
```
For values wider than a single atomic access, also wrap the read in a critical section:
```c
uint16_t SpeedController_GetRpm(void) {
    uint16_t snapshot;
    __disable_irq();
    snapshot = s_rpm;
    __enable_irq();
    return snapshot;
}
```

### Major Findings

#### [M1] Double read of volatile introduces race -- line 5
`(rpm + s_rpm) / 2` reads `s_rpm` twice. Even after adding `volatile`, the ISR
can update `s_rpm` between the two reads, corrupting the filtered value.
**Fix:** Take a single snapshot at the start of the function and use it throughout.

### Minor Findings

#### [m1] Division by constant 2 -- line 5
Integer division is correct here, but the filter coefficient should be named
symbolically for maintainability: `#define RPM_FILTER_ALPHA (2U)`.
~~~

### Example 2 -- Naming review

**Input:**
```c
/* Module: battery monitoring */
int voltage;                    /* global */
void check(void);               /* internal helper */
typedef struct { uint8_t st; } status;
#define max_v 14400
```

**Output:**
~~~
## Naming Convention Review

### Violations Found
| Location | Identifier | Issue                                                | Corrected Name           |
|----------|------------|------------------------------------------------------|--------------------------|
| line 2   | voltage    | File-static missing module prefix and `s_` prefix    | `s_BatMon_Voltage`       |
| line 2   | int        | Use AUTOSAR platform type with explicit width        | `uint16` (mV resolution) |
| line 3   | check      | Missing module prefix, vague action name             | `BatMon_prv_CheckThreshold` |
| line 4   | status     | Typedef missing module prefix and `_t` suffix        | `BatMon_Status_t`        |
| line 4   | st         | Member name too abbreviated                          | `StatusCode`             |
| line 5   | max_v      | Macro must be UPPER_SNAKE with module prefix         | `BATMON_MAX_VOLTAGE_MV`  |

### Notes
- `voltage` was declared as file-scope `int` but is presumed read by an ISR via `BatMon_VoltageCapture_ISR`; if confirmed, add `volatile` qualifier per Correctness rule (this overlaps with `[C1]` of the correctness review).
~~~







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

