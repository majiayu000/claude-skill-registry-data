---
name: prototype
description: Build a small throwaway version to settle a design, layout, behavior or technical choice by looking at it run. Use when two approaches are debated, a UI direction is open, or the user says "try it", "mock it up" or "which is better".
metadata:
  stage: design
---

# Prototype

You own the design decision, not the code. The prototype is a throwaway instrument.
Speed over polish. The rigor is in picking the right design cheaply.

1. **Scope the decision** it exists to make: which layout, which interaction, which
   density, or which behavior, timing or approach. No decision means no prototype.
2. **Gather references** when the design space is open. Summarize a few directions
   and let the user pick. Skip this when the direction is set.
3. **Build it in an isolated scratch folder,** away from production source. For a
   visual decision, plain HTML, CSS and JS or the lightest stack that shows the idea.
   For behavior or timing, the smallest script that exercises the question. No
   production framework, tests or abstractions.
4. **Compare variants side by side,** two or three behind one switcher, each labeled.
   Propose one the user did not ask for.
5. **Observe it.** Screenshot each variant and drive the interaction, or print the
   output and timing. The observation is the test here.
6. **Present** the variants, trade-offs and your recommendation.

Product and taste choices that no run can settle belong to the user.

## Output

The variants, the evidence, the recommendation, and the scratch path. Say plainly
that the prototype is throwaway. The real build follows the feature flow and does
not copy this code.
