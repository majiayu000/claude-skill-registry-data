---
name: leo-diagnosing-bugs
description: First step for any bug, regression, error, crash, failing test or broken behavior, before reading or editing code, even when the fix looks obvious.
---

# Diagnosing Bugs

**Adapted from:** MattPocock `diagnosing-bugs` (MIT, https://github.com/mattpocock/skills) and Superpowers `systematic-debugging` (MIT, https://github.com/obra/superpowers).

**Adapter:** read `.agents/leo.md` first; if it is missing, run `leo-setup`.

Scale each phase to the bug; skip a phase only with a stated reason.

When exploring the codebase, read the file at `domain-terms` (if it exists) and check the records in `adr-dir` for the area you are touching. Run tests, lint, and typecheck with the `test`, `lint`, and `typecheck` commands from `.agents/leo.md`.

## Redact

Before you show any command, output or captured artifact, replace every secret with `<REDACTED>`. Build loops against env vars, so the credential stays in the environment. Captured artifacts carry auth headers: quote only the lines that carry the signal. If the redacted output is not enough to diagnose the bug, say so and ask the user.

## Phase 1: Build a feedback loop

This phase is the skill. A tight pass/fail signal that goes red on this bug is what finds the cause; bisection, hypothesis-testing and instrumentation only consume it. Without one, reading code will not save you. Try several loop types before concluding none works.

Read [feedback-loops.md](feedback-loops.md) when you build or improve the loop: eleven ways to construct one, how to tighten it, and how to raise a non-deterministic bug's reproduction rate.

### When you genuinely cannot build a loop

Stop and say so, listing what you tried. Do not hypothesise without a loop. Ask the user for: (a) access to whatever environment reproduces it, (b) a redacted captured artifact (HAR file, log dump, core dump, screen recording with timestamps), or (c) permission to add temporary production instrumentation.

### Completion criterion: a tight loop that goes red

Phase 1 is done when you can name **one command** (a script path, a test invocation, a curl) that you have **already run at least once** (show the invocation and its output, redacted), and that is:

- [ ] **Red-capable**: it drives the actual bug code path and asserts the **user's exact symptom**, so it goes red on this bug and green once fixed. "Runs without erroring" does not count. When you forced the red by mutating code, prove the mutation landed, as `leo-tdd`'s Verify GREEN describes.
- [ ] **Deterministic**: same verdict every run (flaky bugs: a pinned, high reproduction rate).
- [ ] **Fast**: seconds, not minutes.
- [ ] **Agent-runnable**: it runs unattended; a human joins only via `scripts/hitl-loop.template.sh`.

Reading code to build a theory before this command exists is the failure this skill prevents. No red-capable command, no Phase 2.

## Phase 2: Reproduce + minimise

Run the loop and watch it go red. Confirm it produces the failure the **user** described, not a different failure nearby, across multiple runs or at a high enough rate for non-deterministic bugs. Capture the exact symptom (error message, wrong output, slow timing) so later phases can verify the fix addresses it.

Then shrink the repro to the smallest scenario that still goes red. Cut inputs, callers, config, data and steps one at a time, re-running the loop after each cut, and keep only what is load-bearing. The minimal repro becomes the regression test in Phase 5. Done when removing any remaining element makes the loop go green. Do not proceed until you have reproduced and minimised.

## Phase 3: Hypothesise

Seed hypotheses from evidence, not intuition:

- The full error message and stack trace: file paths, line numbers, error codes.
- Recent changes on the paths in play: `git log` and `git diff`, new dependencies, config, environment.
- A working sibling: similar code in this repo that works. List every difference between it and the broken path, however small.

Generate 3-5 ranked hypotheses before testing any, because a single hypothesis anchors on the first plausible idea. Each must be falsifiable: state its prediction, as "If <X> is the cause, then <changing Y> will make the bug disappear / <changing Z> will make it worse." A hypothesis without a prediction is a vibe: discard or sharpen it.

Show the ranked list to the user before testing; they may know of a recent deploy or a ruled-out cause. Do not block on it: proceed with your ranking if the user is away.

## Phase 4: Instrument

Each probe maps to a specific prediction from Phase 3. Change one variable at a time.

1. **Debugger / REPL inspection** if the env supports it. One breakpoint beats ten logs.
2. **Targeted logs** at the boundaries that distinguish hypotheses. Do not "log everything and grep".

**Deep in the call stack:** trace the bad value backward to where it originates, per `root-cause-tracing.md`.

**Tag every debug log** with a unique prefix, e.g. `[DEBUG-a4f2]`, so cleanup is a single grep.

Read [special-cases.md](special-cases.md) for multi-component systems and performance regressions.

## Phase 5: Fix + regression test

Hand the fix to `leo-tdd`: the minimised repro is its failing test, and its red-green cycle governs the fix.

Write the regression test before the fix, but only at a **correct seam**: one where the test exercises the real bug pattern as it occurs at the call site. A seam that is too shallow (a single-caller test when the bug needs multiple callers, a unit test that cannot replicate the triggering chain) gives false confidence. If no correct seam exists, that is itself a finding: the architecture is preventing the bug from being locked down. Note it and flag it for the next phase.

With a correct seam: turn the minimised repro into a failing test there, watch it fail, apply the fix, watch it pass, then re-run the Phase 1 loop against the original (un-minimised) scenario.

### When the fix does not hold

Return to Phase 3 with the new evidence; do not stack another fix on a failed one. After 3 failed fixes, stop fixing. Each fix exposing a new problem elsewhere means the premise is wrong, not the hypothesis. Write down the assumption the 3 fixes shared, check which components actually hold it, and question that assumption or the design itself. Discuss it with the user before a fourth fix.

### When there is no root cause in the code

Read [special-cases.md](special-cases.md) when the evidence points to an environmental, timing-dependent or external cause.

## Phase 6: Cleanup

Before declaring done:

- [ ] Original repro no longer reproduces (re-run the Phase 1 loop)
- [ ] Regression test passes (or absence of seam is documented)
- [ ] All `[DEBUG-...]` instrumentation removed (`grep` the prefix)
- [ ] Throwaway prototypes deleted (or moved to a clearly-marked debug location)
- [ ] The hypothesis that turned out correct is stated in the commit / PR message, so the next debugger learns
