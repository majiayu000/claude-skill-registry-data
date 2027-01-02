---
name: compare-products
description: Compare our product with competitors or adjacent products on user tasks, parity, benchmarks, and where we could stand out.
argument-hint: "[products] [user task or decision]"
---

## Instructions

**The one rule: compare the same user outcome and limit each verdict to what the evidence supports.** A great comparison gives the reader a decision that a named test could reverse. Before reporting, open [examples/comparison.md](examples/comparison.md), and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. **Identify the decision**, the audience, and the alternatives from `$ARGUMENTS` or the conversation, with our current product as the baseline. To survey or adapt one design, interaction, or API pattern, suggest `mirror-reference` when installed.
2. **Size the work.** For more than a few minutes, give the scope and a time estimate before research, run `date` at each step, and report any step that exceeds twice its estimate. Mark a skipped step with `skip: <reason>`.
3. **Define each task before inspecting features**: the starting state, the successful result, recovery from failure, and the difference that would change the decision. Weight frequent or costly outcomes ahead of feature counts.
4. **Collect evidence** for each product, including ours, and keep documented claims, code paths, and observed behavior separate.
   - Cite manuals, plan limits, and release notes by link, version, and date, or by the evidence ID you were given. Cite source by path and line at the shipped revision, with the flags and permissions that gate the feature.
   - Trace reposts to their origin and set sponsored material apart. Complaints help choose what to check, and never show how common a problem is.
5. **Walk the same task** in each product from its defaults, with equivalent plans, permissions, inputs, and settings. Try it unaided first, then check help, search, and alternate entry points. Classify what happened:

   | What the trial showed | Report it as |
   |---|---|
   | The task succeeded only after a hint | A discoverability issue |
   | Positive evidence of a limit, with its scope | A gap |
   | The trial could not be accessed | Blocked |
   | The search was inconclusive | Unknown |

6. **Benchmark only equivalent successful outputs**, with hardware, software, network, workload, and cache state matched, cold and warm runs kept apart, and repeated runs in alternating order. Check that each output is complete before comparing its time. Show sample size, median, spread, and failures. Where conditions differ, withhold rankings and ratios, and give the confounders and a fair retest instead.
7. **Report the decision first**, then each task across products, with the evidence and confidence for each finding and what could reverse the call.
8. **Recommend** what to adopt, what to skip, and where we can exceed the alternatives, each tied to an observed cost or benefit. Give the next test a measurable threshold that decides what to do.

### Rules

- Keep research read-only. Use public or authorized evidence, and synthetic inputs in trials that leave nothing behind. Stop at an access, payment, or mutation boundary and report what it prevents.
- Take lessons about user outcomes, never layouts, controls, wording, assets, code, or logic. Implementation waits for a separate explicit request.
