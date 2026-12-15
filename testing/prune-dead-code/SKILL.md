---
name: prune-dead-code
description: Deterministic dead-code and reachable-bloat pruning - gather candidates from the repo's dead-code gates, coverage, and search tools; prove non-reachability before deleting; land deletions in small verified commits. Use for dedicated cleanup passes, never mixed with feature work.
---

# Prune Dead Code

Deletion is a first-class change type with its own verification contract.
Never guess that code is dead - prove it with the repo's deterministic
tools, then delete in batches small enough to review and revert.

## Step 1 - Gather candidates deterministically

Run every signal the repo offers (names vary per repo - check `package.json`
scripts / gate config first):

- Dead-code gate: `knip` (and `knip --production` when configured - it
  severs test-only reachability and exposes exports kept alive solely by
  specs). Equivalent tools per stack: `ts-prune`, `unimported`, `vulture`
  (Python), `depcheck` for unused dependencies.
- Duplicate/clone gate (e.g. `jscpd`-backed `check-duplicate-code`) -
  near-duplicates under the threshold are reachable bloat.
- Dead dictionary/key gate (e.g. `check-translation-usage`) when removing
  UI copy.
- Coverage reports (`jest --coverage` / `vitest --coverage` /
  `coverage-final.json`) - files and branches at 0% are candidates, NOT
  proof: error paths are legitimately uncovered.
- `git log -S <symbol>` / `git log -G <pattern>` - was the feature
  abandoned or superseded?
- `rg` for the symbol name, string literals, event names, route paths,
  storage keys, and dynamic/computed access - static analysis misses
  string-based dispatch.

## Step 2 - Prove non-reachability before deleting

For EVERY candidate, verify all of these before touching it:

- Static imports AND re-exports across the whole repo (including barrels).
- Dynamic reachability: string-keyed lookups, `Record`/map dispatch,
  computed imports, reflection-style access.
- Entry points the dead-code tool cannot see: framework manifests
  (WXT `entrypoints/`, Next.js routes), generated clients, plugin
  registries, CLI/script invocations via orchestrators or npm scripts.
- Test/e2e consumers: spec files, fixtures, MSW/mock handlers, snapshot
  data, Playwright specs. An export used ONLY by tests is a judgment
  call - delete it together with the spec coverage that exists solely
  for it, or keep it and declare the consumer in the tool's config.
  Never delete something e2e tests exercise.
- Contract surfaces: generated API clients, public package `exports`,
  i18n keys consumed across locales.

Write the proof down (one line per item: symbol/file + why unreachable).
If any path is uncertain, KEEP the code and move on - a false deletion
costs more than a missed one.

## Step 3 - Delete in scoped passes

- Deletion-only commits: never mix pruning with feature work or refactors
  in the same commit.
- Batch by workspace/module so each commit stays under the repo's diff-size
  gate; prefer several small commits over one mega-deletion.
- When deleting a branch, flag, or option, cascade: remove the code AND
  the tests that exist solely to cover it, plus any now-orphaned mocks,
  handlers, fixtures, and i18n keys.
- Collapse reachable-but-redundant code while there: single-caller
  wrappers, always-true/false branches, duplicated logic that can merge
  into one shared helper. Keep net lines flat or negative.

## Step 4 - Verify per batch

After each batch run the narrowest real checks:

- Typecheck (`tsc -b` / repo equivalent).
- The touched workspace's test suite.
- Lint (unused-import autofix may cascade further deletions - rerun it).
- Repo-specific gates the deletion could affect: translation usage,
  duplicate-code, API-mock coverage, bundle budgets, coverage floors.

Never add suppression comments, lint disables, or gate exemptions to make
a deletion pass. If a tool reports a false positive, fix the tool's
config (entry points, ignore patterns) - not the code.

## Anti-patterns (instant rejection)

- Deleting on tool output alone without the Step 2 proof.
- "Cleaning up" inside a feature commit.
- Deleting test-only infrastructure (fixtures, testkit, mocks) instead of
  configuring the dead-code tool to understand it.
- Keeping dead code "just in case" - version control is the archive.
- Weakening a gate, raising a threshold, or adding an allowlist entry to
  make findings disappear.
