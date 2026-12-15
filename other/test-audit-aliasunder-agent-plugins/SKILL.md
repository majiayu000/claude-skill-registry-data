---
name: test-audit
description: >
  Audit test files against the project's AGENTS.md test conventions, ensuring tests
  meet the bar for high-quality behavioral specs. Also checks whether production code
  changes have adequate test coverage (coverage gap analysis). Use when asked to "audit
  tests", "check test quality", "review tests against AGENTS.md", "do a test pass",
  "check test conventions", "ensure tests are high quality", or "are there missing
  tests". Focuses on test design, assertion quality, and coverage gaps — not code
  coverage metrics.
  NOT for: production code quality (use code-quality) or full PR review (use pr-review).
skills:
  - fable-mode
allowed-tools:
  - mcp__sequential-thinking__sequentialthinking
---

# Test Audit

Systematic audit of test files against the project's test conventions and the user's
codified test quality standards.

## Review mindset

Approach each test as potentially wrong — not as a passing artifact to skim:

- **Don't assume correctness.** A test that exists and passes is not assumed correct.
  Every test is under audit — evaluate whether it actually proves what it claims.
- **Review every test individually.** Not per-file patterns — per-test. Each `it()`
  block gets its own evaluation against the audit dimensions below.
- **Default to thorough.** No shortcuts, no skimming, no "the rest look fine."
  If a test's reliability is in question, mutation-test it.
- **Follow fable-mode discipline.** Write a stage map (numbered stages, each
  with its expected output) before starting. Verify each stage with a check that
  can fail. Self-critique before delivering findings.

## Before starting

Load these sources fresh:

1. **Project test conventions**: Read `AGENTS.md` (or `CLAUDE.md`) from the project
   root. Focus on the test conventions section.

2. **Code standards + preference recall**: these calls are vault-cortex MCP tools.
   Discover the standards notes first — the set grows and hardcoded lists go stale:
   `vault_search({ query: "code standards", filters: { tags: ["code-standards"], type: "reference", properties: { lifecycle: "living" } } })`
   Then `vault_read_note` the audit-relevant results (currently
   `Reference/code-standards-testing.md`), plus any newer note matching this
   audit's focus or the repo's stack.
   Then recall the dated memory entries for the change's domain, which hold
   preferences newer than the notes:
   `vault_memory_recall({ query: "testing conventions <change domain>" })`, with
   `<change domain>` the area the changed files work in, such as `CLI parsing` or
   `file watching`.

## Scope

- **Default**: audit all test files changed in the range below (a `.test.` or
  `.spec.` file, or any file under a `__tests__/` folder, such as a helper or
  fixture). The range comes from the dispatch:
  - `Base: <REVIEW_BASE>` → `git diff --name-only <REVIEW_BASE>...HEAD`
  - `Range: <reviewed-sha>..<head-sha>` (a review limited to those commits) →
    `git diff --name-only <reviewed-sha>..<head-sha>`
  - Neither line → `git fetch origin <base-branch>`, then
    `git diff --name-only origin/<base-branch>...HEAD`, with `<base-branch>` the
    PR's base branch (`gh pr view --json baseRefName --jq .baseRefName`), or the
    default branch, usually `main`, when there is no PR. On the default branch
    itself, the diff is empty once that branch's commits are pushed: ask the user
    for a base instead of reporting 0 files.

  NEVER diff against local `main`: it can sit behind `origin/main` or hold this
  branch's commits, and then you review the wrong files.
- **If the user specifies files or "all tests"**: audit those test files instead.
  Coverage gap analysis still takes its changed files from the Default range
  above, because it asks whether what changed has tests. When that range is
  empty (on the default branch with every commit pushed), skip gap analysis and
  say so in the summary instead of asking for a base: the named test files still
  give the audit its work, so an empty range does not block it.
- **Production files are read-only for this phase.** A production bug discovered
  while auditing is reported as a finding — its file:line, the input or path that
  breaks it, and what the code does instead — and never fixed here. Write no test
  for it: a failing test committed now would turn CI red if the fix is deferred,
  so the regression test is written with the fix. This phase's edits are confined
  to test files.
  (Mutation testing's temporary break-and-restore is a diagnostic, not an edit —
  the restore is part of the procedure.)
- **Restructuring existing tests preserves each case's expected behavior.**
  Collapsing tests into `it.each` (or splitting them out) must keep what each
  case expects the production code to produce unchanged — cases with different
  expected outcomes are not "identical assertion shapes" and stay as separate
  `it()` blocks. Changing what a case expects during restructuring is a
  behavioral edit wearing a compression label: stop, leave those cases as they
  are, and report the restructuring as a `[spec]` finding flagged `needs design
  decision`, because changing what a case expects is the author's call.
  Boundary: this constrains the expected behavior, not the assertion's form —
  strengthening precision around the same behavior (`toContain` → `toBe` with the
  full exact value, property picks → one `toEqual` on the whole shape, per
  dimension 3) is this audit's job, not a violation.
- **Same-pattern sweep**: when a dimension 3 (Assertion quality) trigger fires on
  changed code, also scan the rest of the file for the same anti-pattern in
  unchanged tests. Pre-existing tests
  are often the source of the pattern (copy-paste inheritance) — fixing only the new
  instance leaves the original infection in place. This is a targeted expansion, not
  a full-file audit: only sweep for the specific anti-pattern that fired, not all
  dimensions. The triggers in dimensions 2 and 4 do not start a sweep.
- **Always run coverage gap analysis** on all changed files — production files need
  tests, and changed test files need review for coverage regressions (removed tests,
  weakened assertions, deleted branches). When no test files were changed, gap analysis
  on production files is the primary audit. Do NOT short-circuit with "0 findings."
- **Fast exit** (the one exception to the rule above): After identifying changed
  files, if there are 0 test files AND 0 testable files in scope, report "0 test
  files, 0 testable files changed — nothing to audit" and exit. Coverage gap
  analysis step 1 lists the files that are not testable in the unit-test sense; a
  PR that only changes those is a valid fast exit. Do not report "0 findings" —
  report that nothing was in scope.
  This keeps the ship-check pipeline summary accurate (the phase ran and assessed the
  diff, rather than being skipped by the orchestrator).

## Audit dimensions

For each test file, check these in order. A rule's `Boundary:` names the cases
where the rule does not apply.

### 1. Behavioral spec structure
- Each `it()` tests ONE focused behavior
- A failing test name should identify which behavior regressed without reading the body
- Test names match what they assert (a test asserting 1 result is not named
  "returns multiple results")
- **Parameterized titles name the case, not the values.** An `it.each` /
  `test.each` title built with printf placeholders (`%s`, `%j`, `%p`, `%#`) over
  positional case arrays prints raw value dumps — a failure reads as
  `rejects { outline: true, heading: 'Active' }` and the reader must map values
  back to the scenario. Restructure the cases as objects with a `label` field and
  interpolate it in the title:
  `it.each([{ label: "outline + heading", modes: {...} }, ...])("rejects $label", ...)`.
  Boundary: a placeholder is fine when the value IS the label — a primitive whose
  printed form names the case on its own (`it.each([400, 404, 500])("maps status %i", ...)`)

### 2. Two-bar rule
Every test must satisfy BOTH bars:

**Bar 1 — Fails when behavior breaks:**
- If removing the tested behavior, would this test fail?

**Bar 2 — Passes only for the intended reason:**
- **Silent no-op**: a test asserting "state is preserved" passes even if the operation
  never ran. Assert a side effect that proves the operation executed.
- **Wrong-error pass**: `rejects.toThrow()` with no argument matches ANY error. Assert
  the specific message, and set up fixtures so the intended rejection is the only one
  possible.
- **Early-return pass**: a returned `0`/empty/`false` can come from the guard you're
  testing OR from the function bailing out early. Assert a side effect unique to the
  intended path. Concrete example: `expect(listNotes(escapingDir)).toEqual([])` passes
  both when the containment guard (which rejects a directory outside the vault) fires
  AND when the directory is simply empty — add a sentinel (spy on the warn log, or
  call `listNotes(vaultRoot)` and assert `length > 0`) to prove the guard is the
  reason for the empty result. A sentinel only has to show that the function
  returns results when the guard does not fire, so a loose matcher is enough for it.
- **Wrong-item pass**: an assertion checks a property of the result (non-empty,
  defined, has length > 0, contains a substring) but doesn't verify the result is
  the EXPECTED item. Common in search/query tests where multiple seeded items could
  satisfy a loose assertion.
  The trigger: test seeds multiple items, queries for a specific one, but asserts only
  that "something was returned" — not "the right thing was returned." Trace the mock
  setup: if the mock returns controlled values that make the output deterministic,
  the test must assert the specific expected item (path, id, content), not just that
  a result exists.
  Wrong: `expect(results[0].snippet).toBeTruthy()` — passes even if the wrong
  note was ranked first.
  Right: `expect(results[0]).toMatchObject({ path: "expected.md", snippet: "exact text" })` — proves the intended item was returned.

### 3. Assertion quality
- Exact assertions (`toBe`, `toHaveLength(2)`) over loose matchers
  (`toBeGreaterThanOrEqual(1)`, `toBeDefined()`) when the expected value is known
- **No decomposed assertions — assert the whole object.** Multiple `expect()`
  calls picking off individual properties of the same result is weaker than one
  `toEqual` on the full shape. The decomposed form doesn't catch extra
  properties, structural drift, added fields, or formatting changes — each
  assertion passes in isolation while the overall object silently diverges from
  what the test intends.
  The trigger: two or more `expect()` calls in a test that reach into the same
  object (same root variable, same array element, or chained properties like
  `result.content[0]?.type` and `result.content[0]?.text`). When you see this,
  check whether the full object shape is deterministic — if it is, collapse
  into a single `toEqual` or `toMatchObject` (when only a subset of properties
  matters and the rest are tested elsewhere).
  Boundary: decomposition IS appropriate when (a) the properties come from
  different sources with different determinism (one controlled, one dynamic),
  (b) the assertion needs a different matcher per property (`toBeInstanceOf`
  on one, `toBe` on another) that `toEqual` can't express, or (c) the object
  is large and only a narrow slice is relevant to THIS test's concern — but
  even then, prefer `toMatchObject` with the relevant subset over individual
  property picks.
  Wrong:
  ```
  expect(result.isError).toBeUndefined()
  expect(result.content).toHaveLength(1)
  expect(result.content[0]?.type).toBe("text")
  expect(result.content[0]?.text).toBe("Hello PDF")
  ```
  — passes even if `result` gains an `error` field or `content[0]` gains extra
  properties.
  Right:
  ```
  expect(result).toEqual({
    content: [{ type: "text", text: "Hello PDF" }],
  })
  ```
  — fails when any property is added, removed, or changed. `toEqual` treats a key
  whose value is `undefined` as absent; use `toStrictEqual` when that difference
  matters.
- **No substring matching on deterministic output.** When the production code
  returns a fixed or fully-controlled string (hardcoded literal, template with
  all-controlled variables, mock/fixture-supplied text), assert the exact value
  — not a substring.
  The trigger: `toContain("...")`, `toMatch(...)`, `stringContaining("...")`, or
  any partial-match assertion on a string value. Trace the value to its source:
  if every variable in the string is controlled by the test (fixture data, mock
  return value, hardcoded constant), the output is deterministic and the
  assertion must be exact. This applies to ALL string outputs — content text,
  formatted messages, rendered output, file contents — not only error messages.
  Boundary: substring matching IS appropriate when (a) the output includes
  genuinely non-deterministic segments (timestamps, UUIDs, random IDs, system
  paths), (b) the test intentionally checks only a fragment because the rest is
  tested elsewhere, or (c) the format is explicitly unstable (e.g. a
  human-readable summary that may gain preamble text). When in doubt, check
  whether the test controls the full input — if it does, the output is
  deterministic and `toBe` is correct.
  Wrong: `expect(result.content[0]?.text).toContain("Hello PDF")` — passes if
  the text is `"Hello PDF world"`, `"Error: Hello PDF not found"`, or anything
  containing the substring.
  Right: `expect(result.content[0]?.text).toBe("Hello PDF content extracted successfully")` — proves the exact expected output.
- **No position-agnostic assertions on ordered collections.** When an API returns
  results in a deterministic order (`Promise.allSettled` preserves input order,
  `Array.map` preserves index, `Object.entries` preserves insertion order), assert
  the exact positional shape — not "some element matches."
  The trigger: `arrayContaining` or `.filter(r => r.status === ...)` on results
  from `Promise.allSettled`, `Promise.all`, or any ordered collection where the
  test description claims positional behavior ("the second call rejects", "first
  result succeeds"). When you see this pattern, check whether the test name claims
  a specific position — if it does, the assertion must verify that position.
  Wrong: `expect(results).toEqual(expect.arrayContaining([expect.objectContaining({status: "rejected"})]))` — proves *some* call rejected, not *which* call.
  Right: `expect(results).toEqual([expect.objectContaining({status: "fulfilled"}), expect.objectContaining({status: "rejected", reason: ...})])` — proves the first succeeded and the second rejected.
- **No assertions derived from the mock call log.** A test that reaches into
  `mock.calls` (positional access like `.at(-1)?.[1]` or `[0][1]`) to obtain the
  value it then asserts on rests on non-local reasoning about call ordering — and
  proves only that the code agrees with itself.
  The trigger: `mock.calls` access whose result feeds a later assertion. Derive the
  expected value test-side instead — compute it independently, the same way
  production is supposed to (resolve the same package path, build the same string)
  — and assert `toHaveBeenCalledWith(expectedValue)`.
  Boundary: reading the call log is correct when the log itself is the assertion
  subject — call counts, call ordering, or argument-shape tests.
- **No weak matchers where an exact value is derivable.** `expect.stringMatching`,
  `expect.any`, or `objectContaining` on a value the test could compute exactly
  under-asserts — the matcher passes for a whole family of wrong values.
  The trigger: a weak matcher on a value whose exact form the test can derive with
  the same mechanism production uses.
  Wrong: `standardFontDataUrl: expect.stringMatching(/standard_fonts\/$/)`
  Right: `standardFontDataUrl: join(expectedPdfjsRoot, "standard_fonts/")` — where
  `expectedPdfjsRoot` is resolved test-side from the package location.
  Boundary: keep the weak matcher when the value is genuinely nondeterministic or
  platform-dependent beyond the test's ability to derive.

### 4. Test hygiene
- `const` per test over `let` + `beforeEach` when possible
- `beforeEach` justified only for shared setup all tests in a `describe` need
- Explicit callback parameter names (`orphan` not `o`, `entry` not `e`)
- No `!` non-null assertions, in test code as in production code. Use a guard
  (`if (!x) throw`) or restructure the assertion (`toEqual([expect.objectContaining(...)])`)
  instead of `results[0]!.path`
- **`?.` is not `!` — don't conflate them.** The `!` ban targets non-null assertions
  (`results[0]!.path`) that lie to the compiler. Optional chaining (`results[0]?.path`)
  is the opposite — it safely handles undefined at array boundaries. Do not rewrite
  `?.` array access into extracted variables with throw guards; that's verbosity without
  improved test quality. Similarly, a `?? fallback` in a comparison
  (the `?? 0` in `toBeGreaterThan(x?.length ?? 0)`) is type narrowing and does not
  loosen the assertion, which still fails if the value doesn't meet the threshold.
  Whether `toBeGreaterThan` is the right matcher is dimension 3's question.
- **`continue` in a verification loop is not a silent no-op.** A `for` loop checking
  ordering (`each count >= next count`) with a guard
  `if (prev === undefined || curr === undefined) continue` is defending against array
  index bounds, not silently skipping the operation under test. The two-bar "silent
  no-op" rule targets tests where the *tested behavior* never executed — not TypeScript
  narrowing guards on loop indices. Don't convert these to `throw`.
- Use vitest helpers (`onTestFinished`, `vi.mocked`, `it.each`) before hand-rolling
- **No trailing cleanup that gets skipped on failure.** When a test creates
  resources (temp directories, files, servers, connections), cleanup code at the
  END of the test body is skipped if any assertion or `await` throws.
  The trigger: `rm(...)`, `cleanup()`, `close()`, or any teardown call that appears
  AFTER assertions in the same test body, without a corresponding `afterEach` or
  `onTestFinished` registration.
  Wrong: `await mkdir(dir); /* ...assertions... */ await rm(dir)` — `rm` never
  runs if an assertion fails, leaving artifacts behind.
  Right: `await mkdir(dir); onTestFinished(() => rm(dir, {recursive: true, force: true})); /* ...assertions... */` — cleanup runs regardless of test outcome.

### 5. Completeness
- Error paths tested, not just happy path
- Boundary conditions covered
- Tests of a filter include data BOTH inside and outside the filter to confirm
  exclusion works (for a folder filter: items inside the folder and items outside it)

## Coverage gap analysis

Always runs alongside the audit dimensions above. When no test files were changed, this
is the primary audit. It answers: "should there be tests for what changed?"

1. **List all changed files**: `git diff --name-only <range>`, where `<range>` is the
   range Scope's Default chose, also when the user named the test files to audit:
   `<REVIEW_BASE>...HEAD`, `<reviewed-sha>..<head-sha>`, or
   `origin/<base-branch>...HEAD`.
   Separate into two lists: test files (a `.test.` or `.spec.` file, or any file
   under a `__tests__/` folder, such as a helper or fixture) and non-test files.
   Leave out of the non-test list the files that are not testable in the
   unit-test sense: docs (`.md`), generated files, CI/CD workflows (such as
   `.github/workflows/*.yml`), IaC, Dockerfiles, and config files no test covers.
   Don't categorically exclude config files (`.config.ts`, `sst.config.ts`, etc.)
   — search the test files for the config file's name first (for `sst.config.ts`:
   `rg -l "sst\.config" -g "*.test.*" -g "*.spec.*" -g "**/__tests__/**"`). A
   config file that some test covers stays in the non-test list; one that no test
   covers is left out, so it is never reported as a gap.

2. **For each changed non-test file**, read the diff (`git diff <range> -- <file>`)
   and classify each change:
   - **New exported function/method** — needs tests unless trivially thin (a re-export,
     a one-line delegation to an already-tested function)
   - **New branch/condition** — an `if`, `switch` case, early return, or error path
     that didn't exist before — needs a test exercising that branch
   - **Changed behavior** — modified return value, different error message, reordered
     logic — existing tests should have been updated to reflect the new behavior
   - **Refactor-only** — renamed variable, extracted helper with identical behavior,
     moved code — no new tests needed IF existing tests still cover it (verify they do)
   - **Bug fix** — should have a regression test proving the fix works (and that
     reverting it would fail)

3. **Check for existing coverage**: for each gap candidate, search for existing tests
   that cover it, in every test file the step 1 definition covers
   (`rg -n "functionName|describe.*ModuleName" -g "*.test.*" -g "*.spec.*" -g "**/__tests__/**"`).
   A function may already be tested even if its test file wasn't changed.

4. **Report each gap as a one-liner, then write the test** (in a `Mode: report-only`
   dispatch, or when the model ID you resolve for attribution is not an Anthropic or
   OpenAI model, write no test: put its text in the report as a recommendation). A
   `hard gap` is code no
   test exercises at all; a `soft gap` is code whose function has tests that miss
   the changed branch or path:

   ```
   [hard gap] file.ts:42 newFunction — no coverage → wrote file.test.ts: "does X when Y"
   [soft gap] file.ts:88 errorBranch — happy path covered, new branch not → wrote: "rejects when Z"
   [production bug] file.ts:120 parseRange — empty range returns undefined, not [] → gap test deleted, reported (pre-existing gap)
   ```

   For each gap: add tests to the existing test file for that module (create one if
   none exists). Follow the audit dimensions above — don't write tests that would fail
   your own audit. For bug fixes, mutation-test the new test (verify it fails when the
   fix is reverted). Run the suite after all tests are written. A gap test that
   fails because the production code is wrong has found a production bug: delete
   the test and report the bug as the Scope section's read-only rule says. Never
   change its expected value to match the wrong output. The production code is
   wrong when it breaks its own contract: its doc comment, its name, the PR
   description, or what its callers rely on. When your test misread that
   contract, fix the test instead.

5. **Coverage regression check** (changed test files): For each changed test file, read
   the diff and look for:
   - **Removed `it()` blocks** — was the coverage they provided replaced or is it gone?
   - **Weakened assertions** — `toBe` → `toBeDefined`, exact match → `toContain`,
     specific error message → bare `toThrow()`
   - **Removed error/edge-case tests** — a refactor that keeps happy-path tests but
     drops boundary tests is a coverage regression
   - **Commented-out or `.skip`'d tests** — these are silent coverage holes

   Report as:
   ```
   [regression] file.test.ts:42 — removed "rejects when path escapes vault" → restored
   [weakened] file.test.ts:88 — toBe → toBeDefined, expected value is known → fixed
   ```

## Stand-in audit

Runs when the dispatch carries an `Audit paths:` line (the project's verification
profile supplies it) and the diff changes executable code under those paths. It answers
"do the tests exercise this against the real dependency, or against text the tests
wrote?" Report only: it writes no test, runs no suite and commits nothing. Add its table
to the normal Phase 4 report; a dispatch that says `Stand-in audit:` runs this section
alone, skips the Fast exit (Scope) and the audit dimensions, and returns only the table.

1. **List each changed behaviour** from the diff of the range the dispatch names (its
   `Base:` or `Range:` line), not from the PR description.
2. **For each one, name the layer that exercises it and what stands in for the real
   dependency there**: a stub whose return values the tests wrote, a fake script, a
   recorded fixture, or the real thing.
3. **Find each boundary where test-authored text meets real parsing.** A stub that
   returns the shape the code expects tests the code's assumption, not the dependency
   (a parser that has only ever read output the tests wrote).
4. **Say how each boundary can be checked**: `probe live` (through the deployed
   service), `probe locally` (a throwaway local resource, such as a container created
   and never started), or `read source` (the dependency is not installed; its source
   shows the format). Boundary: a stub around a dependency the repo's own tests already run for
   real elsewhere is not a finding; name that test.

Report as a table: behaviour | layer | stand-in | boundary | check. The verification step
runs the probes and rewrites each row's check as its outcome (`probed live`,
`probed locally`, `read from source` or `unverified: <why>`) in the session log, NEVER
the public PR body; this audit only names them.

## Mutation testing

For each finding where a test's reliability is in question, verify by mutation:

1. Temporarily break the specific behavior the test claims to verify
2. Run the test — it MUST fail, and fail for the right reason (not a compile error
   or unrelated assertion)
3. Restore the code

This proves the test is load-bearing, not decorative. In a `Mode: report-only`
dispatch, or when the model ID you resolve for attribution is not an Anthropic or
OpenAI model, run the mutation in a temporary copy of the checkout (`cp -R` it to a
temp directory and mutate there), never in the reviewed tree: a reviewer that may
not edit leaves the checkout untouched even for a diagnostic that it would restore.

## Prose findings

**Never add, reword or delete a comment on its own. Return the change in a
`Prose proposals` list**, and the session that dispatched you decides it, because it knows the user's earlier decisions
and why the text reads as it does, and you do not. This rule wins over every "fix it"
in this skill. It covers comments in test files, and any comment or document in a production
file you find wrong while auditing.

- **Comments inside a test you write, or on lines you rewrite for another finding,
  belong to that edit.** Write or update them with it, only as far as the edit
  requires, and list each updated one under `Text changed with a code fix`.
- **Test titles and assertions are code.** Fix them as this skill says.
- **Each proposal** quotes the current text, gives the exact replacement and says why:

  ```
  [hygiene] notes.test.ts:4 — prose proposal
    Now: "Two notes: a links to b."
    Proposed: "Three notes: a links to b, b links to a missing note, c links to itself."
    Why: a reader sizing a new case counts two notes; the fixture below has three.
  ```

  For a missing comment, write `Now: (nothing; insert after "<the quoted line before
  it>")`. For a removal, write `Proposed: (delete)`.
- **A `Declined prose:` line in the dispatch** lists proposals the session already
  declined. Do not propose one again without new evidence.

When you run this skill in the user's own session, with no dispatch prompt, you are the
deciding session: read the project's docs guide (the note that the `## Docs guide`
section of `CLAUDE.local.md` names), decide each proposal, then make the edits you
accept, an accepted comment or document edit in a production file included. COMMENT MODE
posts a prose finding like any other, with the proposed wording.

## How to report and fix

**One line per finding, then fix it** (a comment on its own is proposed, "Prose
findings" above):

```
[two-bar] file.test.ts:42 — silent no-op, no side-effect assert → fixed
[assertion] file.test.ts:88 — toBeDefined, expected value is known → fixed
[mutation] file.test.ts:42 — verified: broke behavior, test catches it
```

- **Tag each finding with its dimension**: `[spec]` (1), `[two-bar]` (2),
  `[assertion]` (3), `[hygiene]` (4), `[completeness]` (5). Coverage gap analysis
  adds its own tags: `[hard gap]` and `[soft gap]` (step 4), `[production bug]`
  (step 4, under Scope's read-only rule), and `[regression]` and `[weakened]`
  (step 5; both count as coverage regressions). A `[mutation]` line records a
  verification, not a finding.
- **Fix** directly — rewrite the test to meet conventions. In a `Mode: report-only`
  dispatch, or when the model ID you resolve for attribution is not an Anthropic or
  OpenAI model, put the rewrite in the report as a recommendation and edit nothing.
- **Run the test suite** after fixes to confirm all tests still pass.
- Coverage gap reporting uses the one-liner format in the gap analysis section above
  — don't repeat it here.
- **Summarize**: files audited, count by category, tests mutation-verified,
  coverage gaps found and tests written, production bugs reported and the
  `Prose proposals` list, followed
  by the two "Output honesty" lines below.

**Output honesty (both modes):**

- **State what you reviewed.** The summary names the HEAD SHA actually
  reviewed (`git rev-parse HEAD`) — a review that doesn't say what it checked
  is indistinguishable from one that checked nothing. In a ship-check run, it
  also lets the pipeline's orchestrator cross-check what this phase actually saw
  against the reviewed SHA it records when Phase 5 (bug-check) finishes.
- **Close with proof of dismissal.** One line per suspicion you seriously
  considered and dropped, with the reason it doesn't bite — or "none". The
  clean-bill claims are part of the review: without them, "no findings" could
  mean a clean diff or an unexamined one, and the reader can't tell which.

## Comment mode

When the dispatch prompt says **COMMENT MODE**, do not edit files, write tests, commit,
or push. Instead, collect all findings and post them as a single GitHub PR review with
inline comments.

### Behavior changes from default

- **Test quality findings**: posted as inline comments on the test file/line, with the
  suggested fix as a code snippet.
- **Coverage gaps**: posted as inline comments on the production file where the gap
  exists (the new function, branch, or error path that lacks tests). Describe what test
  is needed — don't write the test code.
- **Production bugs**: posted as `[production bug]` inline comments on the
  production file and line, with the input that breaks it, what the code does
  instead, and its flag category. Write no test for it, as in default mode.
- **Mutation testing**: still run to verify your findings, but only as a diagnostic step.
  The mutation result supports your comment's confidence level.

### Procedure

1. **Audit normally** — run all dimensions and coverage gap analysis. The only difference
   is the output path.
2. **Collect findings** as you go. Each finding needs: file path, line number, category
   tag, and description.
3. **Post a single PR review** with all findings as inline comments:

```bash
gh api "repos/OWNER_REPO/pulls/PR_NUMBER/reviews" \
  --method POST --input - <<'REVIEW'
{
  "event": "COMMENT",
  "body": "## Phase 4: Test Audit\n\nN test quality findings, K coverage gaps, P production bugs across M files. Reviewed at <HEAD_SHA>.\n\nDismissed: <proof-of-dismissal one-liners — or \"none\">\n\n---\n*🔍 ship-check · test-audit · MODEL_ID*",
  "comments": [
    {
      "path": "src/file.test.ts",
      "line": 42,
      "body": "**[two-bar]** Silent no-op — asserts state preserved but doesn't prove the operation ran\n\nAdd a side-effect assertion (spy on the log call, or assert a counter incremented).\n\n---\n*🔍 ship-check · test-audit · MODEL_ID*"
    },
    {
      "path": "src/module.ts",
      "line": 88,
      "body": "**[coverage gap]** New error branch has no test\n\nNeeds a test that triggers this rejection and asserts the specific error message.\n\n---\n*🔍 ship-check · test-audit · MODEL_ID*"
    }
  ]
}
REVIEW
```

   Replace `OWNER_REPO` with the dispatch prompt's `Repo:` value and `PR_NUMBER`
   with the number in its `PR #<number>`. With no dispatch prompt, take them from
   `gh repo view --json nameWithOwner -q .nameWithOwner` and
   `gh pr view --json number -q .number`. Replace `MODEL_ID` with the exact
   runtime model, from the first of these sources that applies:
   - `Attribution model ID: <exact-id>` from the dispatch prompt, verbatim.
     Placeholder text is not an ID; treat it as a missing line.
   - Without that line, a Claude agent may use the model ID from its system
     context without context-window or dated-build suffixes, and an OpenCode
     agent may use its runtime-exposed provider/model ID.
   - When the skill runs inline in the user's own session rather than as a
     dispatched agent, use that session's exact model, resolved the way
     ship-check's Attribution section describes for inline mode.

   A Codex child without the dispatch line stops before committing or posting and
   reports an attribution blocker. Never infer a model from memory, parent prose,
   whichever Codex session file (rollout) is newest, cwd, or display name.

4. **If 0 findings and no dismissals**, skip the API call — report "0 findings"
   to the orchestrator only. With 0 findings but cleared suspicions, post a
   body-only review carrying the dismissal list — that is the artifact that lets
   a PR reader tell a clean diff from an unexamined one.
5. **Footer on every comment.** Append `\n\n---\n*🔍 ship-check · test-audit · MODEL_ID*`
   to the review body AND each inline comment body.
6. **Format each inline comment body** as:
   - Bold category tag: `**[two-bar]**`, `**[assertion]**`, `**[coverage gap]**`, etc.
   - One-line description of the issue
   - What to fix (for test quality) or what test to write (for coverage gaps)
   - Footer (see above)
