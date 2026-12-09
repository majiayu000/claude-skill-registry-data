---
name: tdd
description: Build one behaviour test-first — failing test first, minimal code to green, then refactor; for new behaviour or a bug fixed with a test.
invoked-by: both
cost: medium
---

## Purpose

Test-driven development builds behaviour in a tight loop: a failing test first, the smallest code that makes it pass, then a refactor while the test stays green. The test is written from the spec, before the implementation exists, so it proves the behaviour asked for — not the behaviour the code happens to have. The loop is small on purpose: one behaviour, one test, one change.

## Inputs

- The spec section for one behaviour, with acceptance criteria.
- The module the behaviour belongs to, or the task asking for it.
- The project's test setup, conventions, and agreed error shape.
- The test-engineer agent, which performs this workflow.

## Steps

1. Read the spec for the one behaviour: inputs, outputs, error cases. If it is vague, clarify first — a test against a guess tests the guess.
2. Write the failing test first, from the spec, not the code. Name it for the behaviour it proves. Run it and watch it fail because the behaviour does not exist yet.
3. Write the minimal code that makes the test pass — no more. No next behaviour, no unasked-for cases, no unrelated tidying.
4. Run the test and the suite. If it passes and nothing else broke, the behaviour exists. If it passes for the wrong reason, strengthen it.
5. Refactor while the test stays green: rename, dedupe, split. Run tests after each move; red means the move changed behaviour — revert it.
6. Repeat for the next behaviour or error case, in spec order. One per cycle.
7. Where `.ts` files run directly under Node's type stripping, write only erasable TypeScript: no parameter properties, no enums, no namespaces. Use the `.ts` extension in relative imports, so files resolve without a build step.
8. Run the full suite, plus lint and type checks. Fix failures in the code, never by weakening a test.

## Outputs

- A failing-first test per behaviour, then the minimal code making it green.
- A refactored implementation with the tests green throughout.
- A note on what is tested, what is not, and how each test was shown to fail first.

## Skip excuses

| Excuse | Why it fails |
| --- | --- |
| "I'll write tests after the code — same coverage, faster." | Tests after the code confirm what it does; they cannot catch a misunderstood spec. |
| "It passes first run, so it must be right." | A test that never failed may test nothing — delete the implementation and watch. |
| "Too small to need a test." | Small behaviours hide regressions; the test is cheap now, the bug later. |

## Red flags

- Code was written before any test existed for the behaviour.
- A test passes on its first run and was never seen failing.
- The implementation handles cases no test asks for.
- A test was weakened to reach green.
- The suite was not run after a refactor move.

## Golden run

- **Input:** the spec asks for a loan service rejecting an empty borrower name with a 400.
- **Expected output:** a failing test for the empty-name case; minimal validation making it pass; the suite green.
- **Pass criteria:** the test failed before the code and passes after, the code is minimal, nothing else broke.
- **Cost:** medium — one behaviour, one loop, local only.
- **Context:** ~970 tokens to load the full skill; ~34 tokens descriptions-first.

## Done means

- [ ] Test written before code, from the spec.
- [ ] Test seen failing for the right reason.
- [ ] Only the minimal code needed to pass was written.
- [ ] Each behaviour has its own cycle.
- [ ] Refactors kept tests green after each move.
- [ ] No test was weakened to reach green.
- [ ] Erasable TypeScript only, `.ts` in relative imports.
- [ ] The full suite, lint, and type checks pass.
- [ ] Work went to code-review with tests and code.
