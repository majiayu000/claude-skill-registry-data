---
name: test-audit
description: "Invoke whenever writing, changing, reviewing, or sweeping tests. Authoring gate for new tests plus audit workflow for low-value, implementation-coupled, or duplicative tests and the test-only production seams they demand."
---

# Test Audit

Three modes, one value bar. Authoring mode gates every new or changed test at
write time. Audit mode runs focused sweeps of tests that re-assert source,
duplicate stronger proof, couple behavior to implementation, or keep test-only
production seams alive. Continue broad audits as separate coherent follow-up
PRs; optimize for confidence, not deletion count. Campaign mode prunes one
whole subsystem's test surface (every test file a module, package, or service
owns); before starting one, read [CAMPAIGN.md](CAMPAIGN.md).

These rules are language- and framework-agnostic. Wherever this skill names a
command, substitute the repository's own test runner, formatter, linter, and
CI entry points; discover them from the build files (`Makefile`,
`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `pom.xml`,
`build.gradle`, etc.), contributor docs, and `.github/workflows/`.

## Authoring gate

Before adding any test, answer four questions; a missing answer means do not
add it yet:

1. What observable behavior, invariant, or independent contract does it protect?
2. What credible regression makes it fail?
3. Why does existing coverage not already catch that failure? Each contract has
   one primary test owner at the strongest boundary; another layer needs its
   own distinct risk, such as a transport or lifecycle failure the owner cannot
   reach. Prefer extending a table-driven case or shared fixture over a
   near-duplicate test; consolidate duplicated setup in the same change.
4. Does it need a production seam (export, flag, wrapper, injection hook) that no
   production caller needs? If yes, move the test to the real boundary instead.

Then check the test against every [junk pattern](#junk-patterns); a match fails
the gate unless the [retention bar](#retention-bar) names the contract it
independently guards. A test that would break under behavior-preserving
refactoring is asserting implementation, not behavior; rewrite it at the
owning boundary before landing it.

Bug regression tests must fail on the pre-fix code for the intended reason and
pass after the owner-boundary repair. A regression test that never demonstrably
failed proves the mock, not the fix. One regression at the owner boundary
covers the bug; do not replay the same scenario at every layer it crosses.

## Junk patterns

The shared checklist for both modes: the authoring gate rejects a new test that
matches one, and audits hunt for existing tests that do.

- assertion-free coverage probes;
- self-comparisons and identity copiers;
- copied fixtures, inventories, manifests, or export lists;
- exact source, import, or string greps;
- private predicate or call-shape tests duplicated at real boundaries;
- duplicate invocations of the same contract;
- provider-local replays of shared helpers;
- tests whose only purpose is preserving test-only exports, globals, or wrappers;
- dead production code whose only callers are tests;
- expected values produced by the helper or renderer under test;
- mocks that implement the asserted behavior, or one identical mock standing in
  for different APIs;
- fixtures that supply the receipt, admission, or callback ordering the owner
  should produce, or persistence asserted against a store the path never writes;
- capability tests that restate declared flags instead of exercising the
  delivery or acknowledgement the flag promises;
- negative controls that pass for an unrelated reason, such as a denial from a
  different guard or a rejection the production path never reaches;
- names or fixtures that promise more than the input exercises, such as a
  "retires the window" test asserting the window was not cleared.

## Value bar

Tests justify their maintenance cost by protecting behavior, a credible
regression, or an independently meaningful contract. In an audit, an existing
test that must change for behavior-preserving source reorganization is suspect,
not automatically deletable; the authoring gate still rejects new ones.

Before judging a candidate, read the complete test and production owner, its
entry point, callers, callees, sibling implementations, overlapping tests, CI
routing, and relevant history. Read root and scoped contributor guidance
first (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, or equivalents).
When the test claims dependency-backed behavior, inspect the dependency source
or types directly.

## Discovery

Keep discovery read-only and report evidence before editing. For broad scope,
run parallel discovery lanes when available:

- core libraries and packages;
- plugins, extensions, or independently owned modules;
- UI, apps, scripts, and tooling;
- a cross-cutting pattern sweep.

Derive the lanes from the repository's actual layout rather than assuming
directory names.

Outside campaign mode, prefer a few high-confidence candidates over a large
speculative inventory. Hunt for the [junk patterns](#junk-patterns).

## Retention bar

Keep a test when it independently enforces a public API, SDK or extension interface, protocol,
config, migration, storage, security, platform, default, wire-format or
serialized-byte, generated cross-language, package, release, or architecture
contract. Also keep:

- call ordering when order is observable behavior;
- regressions with a credible failure mode;
- source inspection when it is the cheapest independent guard: it fails when
  the contract changes (the user-facing key, byte, or path) and survives an
  identifier-only refactor;
- a retained test that fails on the baseline: treat it as a possible product
  bug, reproduce it, and repair the owner rather than deleting it.

Static or slow is not a deletion reason. A test that resembles implementation
may still be the independent contract; prove otherwise before removing it.

## Candidate evidence

Record every field below before editing. A missing field means the candidate is
not ready for deletion:

- exact test name and location;
- what failure it can actually detect;
- non-test callers of the covered production or support seam;
- stronger remaining owner-boundary proof, or why no proof is needed;
- relevant history and the reason the test or seam exists;
- production or test-support deletion unlocked;
- risk and the focused validation command.

## Candidates from CI

Run history (the `gha-optimize` skill's `test_signals.py`, for example) can say a test is slow,
runs in two lanes, or has not failed in months. That chooses what to read first and is never a
reason on its own: a guard fails only when someone breaks what it guards, and every field above is
still required.

- A test in two lanes: first ask whether the copies differ on purpose (race detector, a short-mode
  branch, build tags, a real dependency). If they do not, the fix is the lane's selection and the
  test stays.
- A redundancy claim is proved by breaking code, not by reading it. With the candidate removed,
  break the behavior it covers (mutation testing where the repository has it, otherwise by hand in a
  worktree) and watch a remaining test fail. If nothing fails, the candidate was the proof, so keep
  it or move it to the owner.
- Report slow tests that stay to `test-performance`. Report tests that read another package's files
  or run a built binary as hidden dependencies: they make test selection unsafe, so move the input
  under the test's own fixtures or declare the edge.

## Edit shape

Choose one coherent owner-boundary batch. Delete obsolete test-only exports,
globals, wrappers, and dead production paths instead of preserving aliases.
Move retained regressions to their canonical owners. Consolidate repeated
package or dependency assertions into one generic contract.

Prefer net-negative production LOC. Do not add replacement tests that restate
the same implementation, and do not convert uncertain candidates into cleanup
to increase deletion counts.

## Validation

Never edit source or tests while a test runner or watcher is running in the
checkout. Follow any repository-specific testing guidance, and route heavy or
slow suites through whatever remote or CI path the repository prescribes.

1. Run the smallest owner and sibling tests with the repository's test runner,
   filtered to the affected path, package, or test name (for example
   `go test ./pkg/foo -run TestBar`, `pytest path/to/test_foo.py -k bar`,
   `cargo test -p foo bar`, `npx vitest run path`).
2. For removed source greps or plan assertions, run the executable script or
   dry-run that owns the real contract.
3. Run targeted formatting and linting, then `git diff --check`.
4. Run the changed-files or affected-targets gate the repository uses (a
   build-system query, a CI path filter, or the full suite if none exists),
   matching what CI will require for this change.
5. Inspect `git diff --numstat`; report production/tooling separately from
   tests and test support.
6. After final audit edits, obtain an independent review of the diff using the
   host's available review workflow before handing off.

## Landing and continuation

Commit, push, open a PR, or land only when authorized. Follow the
repository's PR and merge conventions. Land one coherent PR at a time; after landing, refresh from current `main` and rerun
read-only discovery for the next high-confidence batch.

## Handoff

Report:

- root cause and removed low-value categories;
- production owner simplifications;
- retained false positives and why they remain valuable;
- focused and full proof actually run;
- production versus test LOC;
- PR and merge state;
- named follow-ups.
