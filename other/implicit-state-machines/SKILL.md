---
name: implicit-state-machines
description: >-
  Finds implicit and explicit state machines in a codebase, specifies their
  real states and transitions, models high-risk ones in TLA+ and reports
  unspecified cases and invariant breaks. Use for state-machine audits,
  lifecycle bug hunts or TLA+ modeling of existing code.
metadata:
  category: development
---

# Implicit state machines

Do not edit product code, add types or commit specs unless asked. Write scratch notes and TLA+ specs outside the repo.

## 1. Scope

If the user named a module, package or flow, start there. Otherwise cover the repo and skip vendored, generated and build output. Record the commit hash.

## 2. Find the machines

Inspect real control flow, not field names. A machine exists wherever current state constrains the next legal action. Find both explicit machines (enums, sealed types, reducers, workflow fields) and implicit ones:

- Boolean, nullable or optional combinations encoding phases (`paid && !shipped`, `token != null && !confirmed`)
- Free strings, ints or magic numbers branched on in scattered conditionals
- One entity's lifecycle enforced across multiple layers (UI, domain, database, jobs)
- Retry, loading, error or cancel flags that gate later actions
- `null`, missing rows or defaults acting as hidden states
- Concurrency guards: locks, queues, in-flight flags, idempotency checks
- Resumable persistence: outboxes, pending rows, checkpoints, partial migrations

## 3. Specify each machine on paper

For every machine, write:

- Name, classification (explicit, implicit or mixed) and code locations that define or branch on it
- Reachable states in code, including unnamed combinations (where flags encode phases, map each flag tuple to its intended phase and list reachable combinations with no intended phase)
- Events or calls that move it, with the code path for each transition
- Illegal states or transitions and whether code enforces them
- Concurrent writers (other threads, jobs, services or direct database updates)

## 4. Rank and model the high-risk ones in TLA+

Rank by harm if a bad state or transition occurs: money, checkout or order flow, auth, data loss, stuck records, concurrent writes. Model the top few, not all. State what you skipped and why.

For each chosen machine, write a TLA+ spec of what the code actually does, not an idealized design:

- Variables matching the real representation (raw flags and nullables, not a cleaned-up enum the code lacks)
- Actions matching real code paths, including failure, retry, cancel and concurrent callers where they exist
- Invariants taken from code checks, comments, tests or user rules. Never weaken an invariant to make a model pass.
- Small finite bounds in the `.cfg` so checking terminates, with omitted behaviors noted explicitly

Run TLC (`tlc` or `tla2tools.jar`) or Apalache if available and inspect counterexamples. If no checker is installed, say so, walk unspecified transitions by hand and label those findings as reasoned, not model-checked.

A model that finds nothing is unfinished until you check for missing transitions, unnamed states and invariants the code never stated.

## 5. Verify each finding as a hypothesis

Never pad findings or count unconfirmed hypotheses as bugs. For every unspecified case or invariant break:

- Cite the exact code that allows it and trace the path in the code's terms
- Check whether callers, types, database constraints or existing tests already block it
- Label the finding `confirmed` (proven by trace or existing test) or `suggested` (model or partial reading only)

## 6. Report

Lead with the commit hash and top findings, then include:

- Inventory of every machine (explicit, implicit or mixed), locations and confidence
- Explicit spec for each important machine (states, transitions, illegal combinations)
- TLA+ specs written (scratch paths), model-checked vs reasoned status, finite bounds and omissions
- Findings with code citations and `confirmed` vs `suggested` labels
- Scope skipped or not covered

End by asking whether the user wants to make any machine explicit in code or keep the TLA+ specs.
