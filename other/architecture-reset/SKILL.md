---
name: architecture-reset
description: Reopens a structural decision and compares keeping, adapting, and replacing the current approach. Use when asked "would we choose this again", "is the structure holding us back", or "should we start over". Not for an isolated fix, routine review, or implementation of a settled design.
---

# Architecture reset

Produce a decision brief about the structure of a system, process, or creative work. A reset reopens the decision. Give the current approach a fair chance to win.

## Settings and inputs

On every invocation, read `.claude/shipyard/architecture-reset.md` at the project root if it exists. Consult [references/overlay-example.md](references/overlay-example.md) for its fields. Follow the current request, confirmed requirements, and binding commitments. Mark unconfirmed priorities as assumptions. Use the agreed comparison budget when available. Otherwise propose the smallest informative check and estimate its cost.

Recover the original goal and today's goal separately. Identify the unmet requirement, verified capabilities, affected people, dependencies, reusable assets, and commitments. Identify what must survive, who owns the decision, and which original assumptions may have expired. Use the available evidence when there is no project root. Ask only when a missing fact or reserved choice could materially change the recommendation.

## Steps

1. **Check the failure.** Reconstruct the smallest representative failure from available evidence. Check the fixture, measurement, requirement, implementation, operator knowledge, and tool fit before diagnosing a structural limit. Identify what would rule out that limit. If a local cause accounts for the failure, recommend a local remedy and stop at the requested depth. During ordinary work, flag a plausible structural limit without launching a redesign.
2. **Build comparable options.** Sketch the simplest credible arrangement from today's goal, then the cheapest credible route from the existing work. Consider continuing, repairing or changing one boundary, and replacing where viable. Consider pausing or dropping a requirement when the owner permits that choice. Give a reason for excluded options. Judge the candidates on the same representative workload, hard cases, and binding requirements. Cite a revision, case, or decision for consequential evidence and distinguish what was observed, reported, inferred, or chosen.
3. **Price the transition and decide.** Count reusable material and knowledge, training, migration, compatibility, parallel operation, validation, and recovery. Compare ongoing staffing, maintenance and operating costs over the same time horizon for every viable option. Separate these costs from one-time transition costs. Label estimates and unknowns, and show which could reverse the choice. Past spending is already incurred. Skipped hard cases leave parity and its cost uncertain. Eliminate options that fail binding requirements. Prefer the smallest viable change when benefits are comparable. Recommend replacement when smaller options cannot meet the goal or demonstrated benefits justify the transition. Give the strongest case for keeping the current approach, the strongest objection to the recommendation, and the assumption that would flip it.
4. **Make the next action reversible.** For thin evidence, propose a comparison with a budget, failure condition, and way back. If a change is warranted, identify the first separable piece, what it must preserve, how to compare old and new, and what would justify retirement. Keep probes and implementation within the scope the user authorized.

## Output

Lead with **keep**, **repair**, **replace part**, **replace**, or **investigate** and the main reason. Include the decision and owner where known, comparable evidence and costs, the strongest opposing case, and when to reopen the decision. Use a short answer for a narrow question and a brief for a consequential choice. Before handing off, check that candidates face the same requirements and hard cases. Correct the comparison where the evidence permits and mark the gaps.

Example. A publisher repeatedly fixes mismatched prices. If all mismatches trace to one stale import, repair the import and recheck all editions. If each edition independently maintains its own prices, compare a shared source for one product family while preserving each edition's layout. Measure correction time, missed updates, and recovery from a wrong price before considering retirement.

Close with one `next:` line suggesting the smallest action or a reason to stop. The line is a handoff suggestion.

`next:` experiment-design when a reversible comparison could change the decision, grill-plan when an agreed constraint needs a decision, or the smallest local action or reason to stop.
