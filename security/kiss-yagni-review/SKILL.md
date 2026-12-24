---
name: kiss-yagni-review
description: Review code or diffs for unnecessary complexity using KISS, YAGNI, and Dave Cheney’s design principles, replace hand-rolled code with the standard library or a well-known library, and report only findings verified against the repository's own rules (CLAUDE.md, REVIEW.md, linters). Use for simplification, maintainability, or overengineering reviews (simplificar, revisar sobreingeniería, reinventar la rueda, usar la stdlib), including Go-specific guidance when relevant.
license: MIT
metadata:
  version: "1.3"
  type: workflow
  principles: kiss,yagni,dave-cheney,stdlib-first,verified-findings
---

# KISS + YAGNI Code Review

Review code to make it smaller, clearer, and cheaper to maintain. Apply **KISS** (prefer the simplest readable solution that works), **YAGNI** (do not keep speculative features, unused paths, or premature abstractions), and **stdlib first** (do not keep code the standard library or an already-present library has already written). Preserve current behavior and safety.

Every review applies Dave Cheney's criteria from [references/dave-cheney.md](references/dave-cheney.md): the general ones to every language, the Go ones to Go code. Read that file before the passes below; each finding names the criterion it rests on. Reading it is not optional, and it is bundled, so no browsing is needed.

This skill produces a ranked review plus concrete compact alternatives, each with its measured line delta, and only findings that survived an independent verification against the code and the repository's own rules. Few verified findings beat many plausible ones: an author who has to argue down a wrong finding stops reading the right ones. It is not a full security audit and not a license to delete error handling, validation, or tests.

## When this skill applies

Use for reviews whose goal is reducing complexity, reducing surface area, or improving maintainability, including "is there a library for this?" questions.

Do **not** use this skill as the primary path when the user only wants a security audit, performance tuning with measurements, or a large behavior-changing rewrite.

## Workflow

Follow these steps in order. Do not skip scope, context, intent, the reuse pass, or verification.

### 1. Lock scope

Identify exactly what is under review:

- Pasted snippet
- Named files or directories
- Working tree or staged diff (`git diff`, `git diff --staged`)
- Branch vs base (`git diff BASE...HEAD`)

Use scope already established in the conversation. If none is established, inspect repository status and use staged plus unstaged tracked changes when present, stating that assumption. Include untracked files only when relevant to the task. If no review target can be inferred, ask for files, a diff, or a base branch. Do not invent a whole-repo rewrite or assume a branch base.

Default to **diff-scoped** review. Read surrounding code only when needed to judge whether an abstraction, flag, or helper is actually used, or whether a dependency is already present.

For Go, also record two facts the reuse pass depends on: the `go` directive in `go.mod` (it bounds which standard library APIs are allowed; `go vet`'s `stdversion` check fails on newer ones) and the direct dependencies in `go.mod`. For other languages, record the runtime version and the lockfile's direct dependencies.

### 2. Load repository context and set the risk tier

Read what the repository says about itself before judging its code, in the order given in [references/review-context.md](references/review-context.md): `CLAUDE.md` and `AGENTS.md` for stack, conventions and the commands that define "verified"; `REVIEW.md` from the code owners, which overrides this skill's defaults wherever it speaks (what counts as a failure here, the cap on optional findings, paths to ignore, idioms that are intended); linter configuration, because whatever a configured linter already enforces is not a finding; `go.mod` or the lockfile for the reuse pass.

Then set the risk tier from the paths touched: **low** (docs, config, tests only, generated code, additive behind an off flag), **medium** (everything else), **high** (auth, money, crypto, concurrency lifecycle, migrations, consensus, anything `REVIEW.md` names). The tier sizes the review, as the reference describes. It never lowers the correctness gate. A low-tier change gets the reuse pass and the obvious YAGNI, and a one-paragraph report when there is nothing to fix. A high-tier change gets the correctness gate first and strict, compactions only with a pinning test, and *leave as-is* as the default when in doubt.

State the tier and which files set it in the report.

### 3. Recover current requirements

State the requirement that the code must satisfy **today**:

- What inputs, outputs, and failure modes are in play now?
- Which paths are exercised by existing tests, callers, or product behavior?
- What is explicitly out of scope?

Infer requirements from callers, tests, documentation, and the request. Ask only when unresolved ambiguity changes the recommendation; otherwise state the assumption and continue.

YAGNI is judged against **current** requirements, not a hypothetical roadmap.

### 4. Correctness gate before compacting

Scan first for issues that simplification must not hide:

- Logic bugs, off-by-one, broken edge cases
- Dropped error handling or validation
- Race, partial-update, or resource-leak risks introduced by a "simpler" path
- Tests that would go stale if structure changes

If a compact rewrite would change behavior, say so explicitly and keep the behavioral change optional.

For every change you will propose, know how it is verified: the test, command, or check from `CLAUDE.md` or the build files that proves the behavior stayed. A proposal without a verification path is marked as such in the report.

### 5. Reuse pass: delete code someone already wrote

Run this pass on every function in scope before judging its shape. A hand-rolled loop that `slices.Contains` replaces is not a KISS problem to restructure; it is a deletion.

For each block that parses, searches, sorts, deduplicates, retries, synchronizes, formats, encodes, joins paths, walks files, builds URLs, routes HTTP, or wraps errors, ask: **who has already written this?** Resolve in this order and stop at the first level that fits:

1. **Language built-in or standard library.** Always preferred. In Go, read [references/go-stdlib-replacements.md](references/go-stdlib-replacements.md): it maps hand-rolled patterns to the standard library call, the minimum Go version, and the `go fix` analyzer that detects it. For other languages apply the same question against that language's standard library.
2. **A dependency already in the module or lockfile.** Zero new cost. Check `go.mod` (or the lockfile) before writing a helper that `golang.org/x/sync/errgroup`, `testify`, `cobra`, or whatever is already there provides.
3. **A well-known, maintained library not yet present.** Only when it replaces non-trivial, error-prone code: parsing a real format, retry with jitter and budgets, rate limiting, concurrency primitives, crypto, time zones, a wire protocol. The reference lists the libraries that count as well-known and the criteria. A new dependency for a few lines fails the Go proverb "a little copying is better than a little dependency": leave the copy and say so.

Mechanical first, judgment second. In a Go module on Go 1.26 or newer, run the toolchain's modernizers on the scope and read the diff; it is cheap and finds the boring cases so the review can spend attention on the rest:

```bash
go fix -diff ./...            # Go 1.26+: minmax, slicescontains, stringscut, mapsloop, rangeint, waitgroup, ...
go tool fix help              # the analyzer list in the installed toolchain
```

Treat its output as findings with evidence attached, not as a substitute for the review. On older toolchains, or outside Go, run the pass by hand against the catalog.

Before proposing a replacement, verify it: the API exists at the module's Go version (`go doc strings.CutPrefix`), its edge cases match the hand-rolled code (empty input, missing separator, trailing newline, nil map), and existing tests still pass with the replacement in place. Note any edge case where behavior differs and classify it under step 4.

Also run the pass in reverse: a dependency whose only use the standard library now covers (`pkg/errors` wrapping, `golang.org/x/exp/slices` and `maps`, `io/ioutil`, a router used only for method and path matching that `net/http` 1.22 patterns handle) is surface to remove, one `go mod tidy` away.

### 6. KISS pass

Ask, for each function/module in scope that survived the reuse pass:

- Can a new teammate understand this in one sitting without the author?
- Does nesting obscure the main path? Consider guard clauses or a named helper when they improve comprehension (Cheney: return early rather than nesting deeply).
- Does a function mix unrelated responsibilities? Keep cohesive orchestration together; split only when it reduces reasoning effort.
- Is there a clever one-liner, bit-trick, dense regex, or implicit control flow that should become boring explicit code?
- Are names describing *what* instead of *how*?
- Is an extra layer (wrapper, factory, generic helper, middleware) earning its keep, or is it indirection?
- Is repeated error handling hiding a missing helper type (Cheney: eliminate error handling by eliminating errors)?

KISS target: fewer concepts in the reader's head, not fewer characters at any cost.

Read [references/smells.md](references/smells.md) when you need examples of KISS smells vs legitimate complexity.

### 7. YAGNI pass

Ask, for each abstraction, parameter, flag, type, or module in scope:

- Is this used by a current requirement, test, or caller, or only by a future story?
- Does a parameter/config/option only ever take one value?
- Is there an interface/protocol/base class with a single implementation?
- Is there a plugin/event/strategy system with one subscriber?
- Are there dead branches, unused exports, feature flags that never flip, or "just in case" fields?
- Does an abstraction express a useful present concept or merely anticipate reuse? Usage counts are clues, not thresholds.
- Does a package exist for one type, or a constructor exist for a type whose zero value could be made useful (Cheney: fewer, larger packages; make the zero value useful)?

Propose removing speculative surface area only with evidence. Check callers, exports, configuration, dynamic registration, and compatibility obligations before calling code unused. No local caller does not prove a public API is dead. If evidence is incomplete, mark the uncertainty and avoid an unconditional deletion. A single implementation can still support a useful consumer contract, test boundary, or dependency boundary.

YAGNI does **not** mean skip architecture boundaries, error handling, or input validation. Those are current production costs, not future features.

### 8. Resolve principle tension

When principles collide, use this order:

1. **Correctness and safety stay.** Never strip a real failure mode to look simple.
2. **Standard library beats hand-rolled.** An existing dependency beats a new one. A new dependency must replace enough error-prone code to pay for its own supply-chain, upgrade, and reading cost.
3. **YAGNI beats premature DRY.** Duplicate a small block twice rather than invent the wrong shared abstraction. Extract when the shared concept and maintenance benefit are clear, regardless of count.
4. **KISS beats clever compression.** A few extra clear lines beat a compact puzzle.
5. **Delete beats rearrange.** Prefer removing a layer, flag, branch, or dependency over moving the same complexity around.
6. **Match local style** when the codebase already has a simple idiom. Do not introduce a new pattern for one call site.
7. **The owners' rules win.** When `REVIEW.md` says a shape is intended, it is intended; name the disagreement once under *Left alone on purpose* and move on.

### 9. Verify every candidate finding before it is reported

Treat the output of the passes as candidates, not findings. For each one, re-derive it from the source with fresh eyes, without rereading your own notes, and when the host offers an independent agent, hand that agent the code and the claim, not your reasoning. A candidate is reported only if all of these hold:

- The evidence is still true at `path:line` as the code stands now, not as remembered.
- Behavior is preserved, including the edge cases the correctness gate listed, or the behavioral change is named and kept optional.
- No configured linter, `go vet`, or `go fix` already reports it. If one does, the finding is "run the linter", or a proposal to enable a rule.
- Nothing in `REVIEW.md` or `CLAUDE.md` marks it as intended.
- The maintenance benefit fits in one sentence a new teammate would accept, and the net line delta is measured on the sketch.
- A blocker demonstrates a failure: an input, a state, and the wrong result. A principle alone is not a blocker.

Drop what fails. Then apply the caps: optional findings at most three, or the cap `REVIEW.md` sets; taste-only remarks none. Everything that was dropped for being a nit is not mentioned. What was dropped for uncertainty goes, in one line each, under *Requirements and limits* as a verification gap, so that the author knows what was considered.

### 10. Propose compact alternatives

For every finding you want the user to act on, give:

- Location (`path:line` or diff hunk)
- Principle (`stdlib`, `KISS`, `YAGNI`, a named Cheney criterion, or correctness)
- Evidence from callers, tests, or control flow and the concrete maintenance cost
- How it was verified (step 9) and how the user verifies it after applying: the test or command
- A smaller design in words; for a replacement, the exact call and the minimum language version
- Net lines: lines removed minus lines added, measured on the sketch, plus any type, file, package, or dependency removed
- A before/after sketch when the rewrite is local enough to show

Cap the proposal to the reviewed scope. Do not "improve" unrelated files unless a tiny extract is required to delete complexity in-scope.

Prefer remedies in this order: delete unused code, replace hand-rolled code with the standard library or a present dependency, flatten control flow, inline a useless wrapper, replace an interface that serves no current contract with a function, extract a short named helper, then split a file.

### 11. Report

Use the structure in [references/report-template.md](references/report-template.md).

Always include:

- A first line with the counts: blockers, replacements, should-fix, optional, and the round; or "nothing to fix" when that is the result
- Scope, risk tier and the files that set it, inferred current requirements, and for Go the module's Go version
- Verdict (`compact as proposed` / `compact after correctness fixes` / `leave as-is`)
- Surface removed: total net lines and the count of types, files, packages, and dependencies the proposals delete
- Ranked findings (`blocker`, `should-fix`, `optional`)
- The Cheney checklist outcome for Go code: package-level state, goroutine exit conditions, errors handled once, zero values, nesting, API misuse
- What you deliberately did **not** simplify, and why
- A suggested apply order (correctness blockers first, then proven safe deletes and replacements, then simplifications)

If the code is already simple enough and reuses what exists, say so in one paragraph. Do not invent nits to look thorough.

## Rounds

A review thread converges or it stops: at most three rounds on the same change, as [references/review-context.md](references/review-context.md) lays out. Round 2 and 3 review only the delta since the previous round and list the earlier findings by number as fixed, still open, or declined, one line each. A finding the author declined with a reason is not raised again unless new code made it worse. After round 3 the verdict is final and the thread is closed from this skill's side. "Nothing new since <sha>" is a complete and successful report.

## When a review misses

A compaction that introduced a bug, an over-engineered change that passed, or a false positive the author had to argue down: when the user reports one, ask what context would have caught it, and propose the cheapest durable fix in this order: a linter or `go vet` rule or a `go fix` modernizer, a test that pins the behavior, one line in `REVIEW.md`, a line in this skill's references. Prefer the deterministic forms. The reference has the details.

## Output rules

- Lead with the counts line, then the verdict, then ranked verified findings. Reserve blockers for demonstrated correctness or safety issues. Keep uncertain suggestions optional, within the cap; omit taste-only nits entirely.
- Concrete beats generic. "Replace the 14-line loop at `scan.go:40` with `slices.ContainsFunc`" is useful. "Consider using the standard library" is not.
- Report the net line delta of every finding and the total. Smaller is the default goal. A proposal that adds lines needs the benefit stated in the finding: fewer concepts, a clearer contract, or explicit ownership. Do not accept a shorter puzzle over a longer plain version.
- Remove redundant narration, but preserve useful API documentation, invariants, examples, and explanations of intent.
- Do not apply edits unless the user asked to apply them. Default deliverable is the review report plus proposed patches. The decision to land a compaction is the user's, and the report says what to run before landing it.
- If the user asks to apply, change one concern per patch when possible. Run the checks `CLAUDE.md` or the build files name, and in Go at least `go build ./... && go vet ./... && go test ./...`, then `go mod tidy` when a dependency was removed; add tests only for meaningful uncovered behavior. Report what ran, with its output when it failed, and any verification gap.

## Boundaries

Stop or downgrade a suggestion when:

- The domain is inherently complex (authz rules, money, timezones, crypto, consensus) and the extra code is the model, not ceremony
- Performance, security, or compliance constraints require the current shape, with a benchmark or a documented constraint as evidence
- Tests or callers outside the snippet prove a "dead" path is live
- The standard library call differs on an edge case the code depends on, and the difference is not covered by a test you can add
- A replacement needs a Go version newer than the module's `go` directive, unless bumping it is already on the table
- `REVIEW.md` or `CLAUDE.md` marks the shape as intended, or a previous round's author declined it with a reason
- Simplifying would require an unbounded rewrite outside the agreed scope

## Language and tone

Match the user's language. Be direct and specific. Do not soften a real YAGNI violation or a reinvented standard library call into a style nit. Do not be rude.
