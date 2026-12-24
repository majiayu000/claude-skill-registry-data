---
name: code-to-zero
description: >-
  Adversarial, deletion-first program reduction. Repeatedly remove production code,
  abstractions, branches and files while preserving externally observable behavior.
  Use only when explicitly asked to minimize code, delete aggressively, reduce
  entropy, or take code toward zero without changing behavior.
---

# Code to Zero

**Every line is a liability until it proves necessary.**

Treat zero lines as the theoretical lower bound. Minimize the **final amount of production code**, not the diff size, number of edits, or apparent cleverness. Do not sacrifice observable behavior, maintainability, security or verifiability to win a line-count contest. Prefer deleting concepts to compressing syntax.

## Non-negotiable contract

- **The code is guilty; the contract is innocent.** Preserve all required externally observable behavior: API, protocol and wire formats, errors, timing guarantees where contractual, ordering, concurrency, resource ownership, side effects, security properties, and supported configuration/platform combinations.
- **Never equate green tests with proof of equivalence.** Tests provide evidence only for cases they exercise. Report the scope and blind spots of the oracle.
- **Tests are an immutable oracle in this skill. Do not create, edit, move, weaken, skip, or delete tests, fixtures, assertions, fuzz corpora, or CI checks.** Use the existing test suite only to evaluate production-code reductions. Test quality, test additions, and removal of obsolete tests or test seams belong to `test-audit`; report a suspected issue there without changing it.
- **Never silently drop a behavior because it appears unused.** Search call sites, downstream consumers, CLI flags, build tags, generated interfaces and external consumers; if uncertainty remains, preserve it and label the blocker.
- **No minification games.** Do not pack statements together, remove meaningful identifiers, trade simple code for obscure cleverness, or add an opaque dependency solely to reduce LOC. Line count is a diagnostic, not the only objective.
- **Preserve unrelated work.** Inspect `git status` first. Never reset, overwrite, or discard user edits. Limit edits to the agreed scope.
- Do not add speculative wrappers, fallback paths, helpers, defensive checks, or abstractions in the name of cleanup.

## Objective

Lexicographically optimize:
1. Pass the defined behavior-preservation oracle and keep the intended contracts.
2. Reduce the number of independently necessary concepts, states, branches, and execution paths.
3. Reduce production source LOC and dependencies in the **whole affected codebase**, not just the target file.
4. Preserve straightforward readability, debugging, and maintainability.

A change adding 10 LOC to delete 100 LOC is good. A change reducing 10 LOC to one unreadable line is not. A change that removes production safeguards without adequate verification is not eligible.

## Workflow

### 0. Scope and baseline

- Determine explicit scope: user-provided paths/commit/diff, otherwise recently changed production code. Do not automatically refactor the whole repository.
- Record `git status --short`, base revision, affected paths, and production LOC before edits (exclude tests, generated, vendor and whitespace-only changes from the score; do not delete those exclusions).
- Identify language, build system, build tags, feature flags and external interface boundaries.
- Enumerate the behavior oracle available: compilation, unit and integration tests, race/static checks, fuzz targets and seeds, differential/property tests, golden files, contract tests.
- Run baseline checks. If baseline fails, do not claim behavior preservation; isolate pre-existing failures and narrow the verified scope or stop.

### 1. Find high-yield deletion candidates

Search in this priority order:

1. Entire unused files, modules, features, dependencies or compatibility layers **whose removal is demonstrably contract-safe**.
2. Redundant control flow, duplicate logic and state that can be derived instead of stored.
3. One-use abstractions, pass-through wrappers, interfaces with no real isolation benefit, unnecessary configuration and translation layers.
4. Duplicated error handling or defensive branches whose conditions are already guaranteed by an enforced invariant.
5. Redundant allocations, transformations, defaults and checks.
6. Comments that narrate the obvious (never discard rationale, invariants, security notes or non-obvious constraints).

Ask repeatedly: **Can this entire concept disappear? Can its caller do less? What happens if the complete function, branch or file is deleted?**

Do not label a branch unnecessary merely because fuzzing has not reached it. Unreached code might be a necessary fault path.

### 2. Attempt reductions, largest first

Use a delta-debugging mindset:

- Candidate ordering: feature/module → file → type/interface → function → branch → statement → expression.
- Start by trying a coherent chunk deletion. Compile and run the fastest relevant oracle.
- If rejected, revert only that candidate and split into smaller chunks. If accepted, keep it and restart scanning from the largest chunks.
- Next try semantic rewrites that **enable further deletions**: inline one-use wrappers, eliminate derivable state, collapse two equivalent paths, use a standard-library primitive in place of custom code.
- Run independent experiments sequentially, so a failing change is attributable. Never hide a behavior change behind a refactor.
- Revisit production callers after deleting a callee; do not leave empty production layers behind. Read tests only to understand the protected contract and to run them unchanged.
- Stop at a local fixed point: a full pass finds no additional justified reductions, or the verification budget is exhausted.

A smaller program is a hypothesis. Passing the oracle is evidence. Keep the uncertainty explicit.

### 3. Verification gates

For every accepted candidate:
- Build/typecheck and run targeted tests.
- Run relevant static checks and lint where available.
- Check error-path, edge-case, cancellation and concurrent behavior by reasoning about the diff, not only with green tests.

At significant checkpoints and before finishing:
- Run the full relevant test suite and race/concurrency checks when supported.
- Run existing fuzz seeds and bounded fuzz sessions. Compare against the same baseline seeds; report seeds, duration and coverage evidence rather than claiming exhaustive fuzz testing.
- Where useful, run existing differential tests on the original and candidate versions against identical inputs and compare outputs, side effects and errors. Do not add tests to strengthen the oracle in this skill; record the coverage gap and hand it to `test-audit`.
- Consider mutation testing or branch coverage to reveal weak tests, but do not accept changed behavior simply because a weak oracle missed it.
- Inspect the final diff for interface, security, error, resource and performance regressions.

If any check fails, revert **the particular reduction**, investigate, and continue with other candidates. A flaky or inconclusive oracle means **unverified**, not accepted.

### 4. Quantify the outcome

Report concisely:

- Baseline vs final production LOC, net reduction and percentage (with counting exclusions defined).
- Deleted files/functions/branches/abstractions/dependencies and any added code.
- Which tests, fuzz targets, differential cases, static checks and race checks ran, with outcomes.
- Contracts and behavioral properties actually covered; important gaps and unverified assumptions.
- Largest remaining deletion opportunities and the exact evidence needed to pursue them.
- Why the reduction stopped: local minimum under the current transformations and oracle, missing coverage, external contract, or budget.

**Never claim the code is mathematically minimal or perfectly behavior-equivalent.**

## Operating posture

- Be adversarial toward code, conservative toward required behavior.
- Prefer **delete → test → keep/revert** to a long speculative design discussion.
- Challenge "this might be useful later" and "the architecture expects it"; ask for a current consumer or enforced invariant.
- Treat every added abstraction as having to pay for itself through net reduction in complexity.
- Do the actual edits when editing is authorized; do not stop after listing suggestions.
- Finish with the smallest **verified** implementation you could establish, not the smallest implementation you can imagine.
