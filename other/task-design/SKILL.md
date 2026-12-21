---
name: task-design
description: Check a proposed feature, design or agent task before implementation when the goal, constraints, existing behavior or acceptance criteria are unclear.
---

# Task design

## Purpose

Turn a request into an engineering decision and a small set of checks that can establish when the work is done.

## When to use

Use this when someone proposes a particular implementation, asks for alternatives or wants an open-ended improvement. For a reproducible defect with a clear contract, start with the failing case.

## Required context

Follow the client's precedence rules for project instructions and local overrides. Check root and scoped `AGENTS.md` or `AGENTS.MD` and the relevant `S.md` brief if present. Compare the current request with `md_specs/`, `docs/decisions/`, previous results in `md_protocols/` and unresolved `md_reviews/` findings, or their project equivalents. Identify affected callers and operating conditions. Inspect code and tests before asking for missing facts.

## When to ask before acting

If the request and evidence leave two materially different outcomes, ask the question that distinguishes them before committing to a design or editing code. For example, “Does the three-attempt limit apply to the entire job, including restarts, or to each worker run?” Explain the consequence of each answer. Continue evaluating options while the decision is open.

## Procedure

1. Separate the outcome from the proposed mechanism. Identify mandated interfaces, compatibility requirements and choices still open to discussion. Respect explicit constraints. Surface any conflict with the required behavior.
2. Trace the existing path, including other components that may already do the work. Look for an existing feature, configuration or narrower fix that meets the goal.
3. Test a disputed assumption with a counterexample. A worker can run twice. Three HTTP submission attempts per run allow up to six attempts for one job. If every attempt reaches the service, it can receive six requests. A connection failure before transmission still consumes an attempt. Identify which count the requirement limits.
4. Where a real choice remains, compare viable approaches on the same inputs, failure cases and maintenance costs. Recommend one and identify the observation that would change the recommendation.
   If the user pushes back, recheck the evidence. When you change your advice, identify the new fact, corrected assumption or trade-off that changed it. If the user chooses the original design despite a risk, respect that decision within scope and keep the unresolved risk visible.
5. Define the smallest useful increment. Specify the starting state, action, observable result and what must stay unchanged. Include a failure or boundary case. For optimization, record the baseline, target workload and stopping threshold using available evidence.

## Verification

For each mandatory constraint, name an observation that distinguishes a valid design from a plausible failure. For design-only requests, specify the check and its expected result. For example, an all-or-nothing import must leave the database unchanged when only the last row is invalid. A valid file should still import in full.

For a retry limit, compare client attempts, requests received by the service and completed operations for one job ID across restarts. A sender-side limit must include disconnects before transmission as well as lost replies after acceptance.

## Common failure modes

- Treating the first design suggestion as a fixed requirement rules out simpler solutions.
- A repeated preference leaves the six-attempt risk unchanged. A verified shared limit across workers can rule it out.
- Inventing a target such as “twice as fast” hides the actual decision the user needs to make.

## Stop conditions

Finish the design when the checks distinguish success from failure. If a missing decision changes cost, public behavior or data safety, name it explicitly. Keep a design-only request at the proposal stage.

## Report format

Reply in the user's language. When citing the textbook, link to the edition that matches the user's language. The available editions are English (`en`), Russian (`ru`), Spanish (`es`), Simplified Chinese (`zh`) and Korean (`ko`). Replace `/en/` in the URL with the matching language path and keep the section anchor unchanged. For all other languages, keep the English link.

State the goal, fixed constraints, chosen approach and trade-off. Give concrete acceptance cases, out-of-scope work and any decision still needed.

## Related textbook sections

- [Checking the task description](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-spec-challenge)
- [How a prescribed solution can introduce a defect](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-design-pressure)
- [Testing a design objection](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-design-evidence)
- [Defining completion criteria](https://o2eg.github.io/prompt-and-agent-engineering/en/book.html#agent-done-criteria)
