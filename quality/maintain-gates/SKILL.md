---
name: maintain-gates
description: >
  Rules for adding, changing or exempting a quality gate: watch it fail, assert
  properties, make exemptions expire, register skipped tests, report weakened ones.
  Use when editing a check, hook or CI, skipping a test or reviewing a test or gate
  diff.
metadata:
  source: botcore
  version: 1.8.1
  portable: true
---

<!-- Generated from skills/exports.json; edit the canonical gate-discipline skill. -->

# Gate discipline

A convention holds exactly where something exits non-zero. Agents optimize for "make
the checks pass", so an unenforced convention does not exist, and a gate that can be
passed by checking less will be. These rules cover every gate surface: git hooks, CI
workflows, check scripts, linter and dead-code configuration, coverage floors and the
test suites themselves.

## Watch it fail

A check never seen failing is not yet known to be a check. Before finishing any work
whose deliverable is a gate (a new or edited check, a rewired hook, a moved script):

1. **Plant** the exact violation the gate exists to catch, in a real file it scans.
2. **Prove red:** run the gate and confirm its output names the violation. A non-zero
   exit alone proves nothing, since a crashed harness exits non-zero too.
3. **Remove** the plant. If it sat in uncommitted work, restore from a copy:
   `git restore` resolves against HEAD and can delete the feature under test.
4. **Prove green** with a clean re-run.

Self-review can't substitute: re-reading a check exercises the mental model that
produced its blind spot. Only running it against an input the author didn't imagine
separates "looks right" from "works". Say in the pull request what you planted and
what the gate printed.

## Assert properties, not shapes

The recurring defect asserts a *shape* (a test file exists, a command is wrapped, a
directory is listed) instead of the *property* it should guarantee (the test asserts
something, the tree is covered). Ask two questions of every check:

- **Shape or property?** "A test file exists for X" is shape. "Deleting X's null check
  makes a test fail" is property.
- **Redder or greener?** If the check's input silently degraded (a scan finding no
  files, a parser matching nothing), would it get redder or greener? Derived sets
  shrink invisibly, so assert the population is not empty and reconcile it against a
  second, independent declaration in both directions.

Platform defaults are exemptions you never wrote: a directory read without recursion,
a glob without dotfiles, a regular expression without its global flag, a one-level
flatten. Verify any check that claims "every X" by planting an X one level deeper.

## Exemptions must invalidate themselves

Every escape hatch (lint suppressions, dead-code ignores, test skips, baselines,
allowlists) gets pattern-matched and copied by later agents. Before adding one:

- It names a target that really is enforced elsewhere, and **fails once the exempted
  surface no longer needs it**, so a stale exemption breaks loudly.
- Its written reason says why compliance isn't possible and ties to evidence that
  expires (a file hash, a linked issue), not to a moment.
- Ask whether it is exempt because of something true about it or because of where it
  sits. Position-based exemptions are where coverage silently dies.
- When you fix a defect copied from an existing instance, fix the exemplar too:
  agents imitate the nearest code far more reliably than they read guidance.

## Prove a tolerance reaches what it exempts

A tolerance declared in two places is enforced in neither: the narrower one wins
silently. A suite-wide timeout raised from 120 to 300 seconds changes nothing while
three test files still pass their own 60-second timeouts, and every gate stays green
while the suites keep timing out at the old number. For any timeout, size cap,
threshold or retry count, ask whether something closer to the code can override it
and whether anything looks. When you check, parse rather than grep, and probe a
suspected shadow with a test only the wider tolerance can pass.

## Honest labels beat aspirational ones

When a configuration or comment claims enforcement nothing performs, correct the
claim before expanding the check: the defect is the false belief it plants in every
agent that reads it. Label an advisory check as advisory where it is defined and name
the command that runs it. Never leave a threshold of 0, a permanently red job or a
"CI runs this" comment CI doesn't honor: a gate that can't fail and one that always
fails carry equally little information.

## Runnable from a clean clone

A check that needs a second runtime, a global tool or a manual sign-in never gets wired
into a gate, and unwired checks go unmaintained. A gate runs straight after the
package manager's install, with nothing built: a check that imports a workspace
package's built output reads a stale or absent build, which fails toward greener.
Read source, or parse it.

## Every gate ships with its test

A gate's false negative is invisible: it prints success while enforcing nothing. A new
check gets a test that feeds it a violating fixture and asserts the failure, plus the
passing case and one no-op control: a harness that crashes before asserting makes
every probe "fail" for the wrong reason.

## The scripts

All eight need only Node and git and print each finding with its file (and line where
applicable). Wire the five checks into the gate CI runs; they read what `git ls-files`
lists, so ignored directories stay out. The three report scripts (`report-test-changes.mjs`,
`report-test-counts.mjs` and `report-coverage-measures.mjs`) are for review and Health
`schema_version = "1.0"` trend measures (`--measures-out <file>`, optional `--target <id>`),
not gates.

**`scripts/check-test-quarantine.mjs`: no silent test suppression.** `.only` always
fails. An unconditional `.skip`, `.todo` or Playwright `.fixme` on `describe`, `it`,
`test`, `suite` or `bench` in a JavaScript or TypeScript test file needs an entry in the
register, `scripts/policy/test-quarantine.json` by default (`--register <path>` for
another). A missing register fails, so start one as `{"quarantined": []}`:

```json
{
  "quarantined": [
    {
      "file": "packages/core/src/parser.test.ts",
      "owner": "maintainer",
      "reason": "Waits on the upstream tokenizer fix; fails on every run until it ships",
      "issue": "#123"
    }
  ]
}
```

Reconciliation runs both ways: an entry whose file has no unconditional skip left fails
as recovered, so the spent entry is deleted. A skip that depends on the environment is
written as a condition instead and needs no entry, because it runs again whenever the
condition stops holding: `it.skipIf(...)`, `it.runIf(...)` and Playwright's bare
`test.skip(condition, reason)`, which counts as Playwright's only in a file that binds `test`
itself (imports, declares or takes it as a parameter: Playwright has no globals) and does not import `vitest` or
`node:test` without Playwright. Its second argument is a reason unless it names a body: a
member reference (`test.skip(c.title, c.run)`), or a name the file declares as a function,
imports, or binds by destructuring where the skip can see it (`for (const { title, run } of cases)`, a
whole destructured parameter of the enclosing function), declares a skipped
test, so a reason held in a member (`reasons.mobile`) must be a literal or a plain name. A condition that always holds (`true`, `!0`) counts as none,
and a condition covers only itself, so `it.runIf(key).only(...)` still fails. Any called
`.skip(...)` on `it`, `describe`, `suite`, `bench` or a chained form (`test.describe.skip`),
and on a global `test` (Vitest's `globals`, Jest) or one from `vitest` or `node:test`, is
unconditional even when both title and body are references. Optional and parenthesized chains
read as plain ones: `it?.only(...)`, `it.skip?.(...)`, `(it.concurrent).only(...)`, `(it.runIf(x)).only(...)`. An entry covers its whole
file, so a second skip added to a quarantined file needs no new entry: review it as you would
the first. Not seen, by design: aliases, element access (`it['skip']`), option objects
(`{ skip: true }`), a test's own context (`t.skip()`), a body passed to Playwright's
`test.skip(title, run)` under a plain parameter's name or a value a call returns, and other
languages' skips. The scan masks comments, strings, regular expressions and, outside
`.ts` files, JSX text rather than parsing; a template literal or block comment that never closes
fails its file, since nothing after it would be read. A tracked test file deleted from the working tree is
skipped; any other read error fails, and so does an unscoped scan whose every file was deleted.
Paths after the options limit the scan to those directories.

**`scripts/check-test-configs.mjs`: no runner may pass having run no tests.** It refuses
`passWithNoTests` in any Vitest or Vite configuration, in a root `vitest*` or `vite*` module
and in any module a configuration imports by a relative path (a shared factory every package
config calls), and the `--passWithNoTests` flag in any `package.json`, GitHub workflow or
Lefthook configuration. Only a bare `false` passes. Paths after the options add files to read
for both, such as a repository's own scripts that start runners; a path with no file in it
fails. Not seen: a module reached through a package name or a path alias rather than a
relative path, and an added path's own imports unless a configuration imports it. A package
with no tests yet adds its first test with its config instead.

**`scripts/check-test-discovery.mjs`: every test file is run by something.** The discovery
half of the zero-tests guard: it lists every tracked test file across JavaScript and
TypeScript (`TEST_FILE`), Python (`test_*.py`, `*_test.py`), C++ (`tests/` or `*_test.*`)
and Rust (`tests/**/*.rs` and `src/**/*.rs` with `#[test]`), resolves what every active
runner collects (Vitest/Vite, Playwright, Jest, `node --test` and active JS launcher
scripts, pytest, CMake/CTest and Cargo), and fails on any file no active runner claims.
When `.github/workflows/*.yml` or `lefthook.yml` exist, only runners reachable from a
workflow, hook or workspace test script count as active, so a package whose suite nothing
starts fails too. Reconciliation runs both ways: an active runner that matches zero test
files fails, an empty test-file or active-runner set fails, and every exemption in
`scripts/policy/test-discovery.json` (`--register <path>` for another) invalidates itself
when its files disappear or become claimed by a runner. Start a clean register as
`{"unrun": []}` (optional `"runners"` declares custom driver scripts, which must exist, be
started by a workflow or hook — as the command itself, as the script `node`, `python`, `bash`,
`tsx`, `bun`, `deno run` or `source` starts, inside `bash -c`, or through `uv run`, `pnpm exec`,
`npx`, `env`, `timeout`, `nice` or a pipeline; naming it (`echo`, `git diff`), a syntax check
(`node --check`, `bash -n`) or inline code does not count — and match at least one test file: either `{"script", "include"}`
with optional `"exclude"` globs, or `{"script", "vitest"}` with optional `"cwd"` — defaulting
to the config's folder — and `"projects"` when a Node driver script builds Vitest arguments
in code). Set `"exclusive": true` in the register to fail when more than one logical runner
claims the same test file (repeated invocations of the same config or `node --test` count as
one runner; in list mode each project counts as its own runner, so a file two projects of one
config collect fails, test-named or not, while the browser instances of one project, under
the names Vitest gives them, count as that project). Not seen, by design: dynamic runtime `include` expressions and Vitest `--project`
CLI subsets outside list mode, pytest `-k`/`-m` marker filters and Rust `src/` dead-module
detection (the compiler checks `src/`). Paths after the options limit the scan to those
directories.

A Vitest config built in code (imported include lists, `projects` from a function) reads
lexically as the default include, which claims files Vitest never runs. List it in the
register as `"vitest": [{"config": "vitest.config.ts", "mode": "list"}]` and that config's
runners claim what the repository's installed Vitest lists: `vitest list --filesOnly --json
--config <file>`, run from where each runner starts with its `--project` and file arguments,
so the check loads the config's code and costs a Vitest start per runner. When workflows or
hooks start that config through a driver script rather than `vitest` directly, bind the script
under `"runners"` as `{"script": "scripts/run-test-shard.mjs", "vitest": "vitest.config.ts"}`:
the script must still be invoked by a workflow or hook, `"cwd"` defaults to the config's
folder, and `"projects"` requires list mode. Listed files git does not list claim nothing, so a
listing of only those fails as a runner that claims nothing (and `"failUntracked"` below fails
each of them). With no `node_modules/vitest`
from that directory up to the root, or when Vitest exits non-zero or prints no file list, the
config fails with the reason and the command to rerun; it never falls back to the lexical
parse. A malformed or duplicate entry fails, and so does one whose config git does not list
or no active runner uses. A scoped run lists only the runners started at, above or below one
of its paths. Every other config stays lexical, so a check run without an install is
unchanged.

A `"vitest"` binding or an `"include"` list is taken on trust: nothing confirms that a driver
reached through a chain of scripts starts that config, or that a list kept in code still holds
a file. Bind such a driver as `{"script": "scripts/run-final-validation.mjs", "list": ["node",
"scripts/run-final-validation.mjs", "--list"]}` and it claims what that command prints, one
path per line relative to the root, run from the root with no shell (`node` is the Node running
the check; any other program must be an executable, so on Windows a `.cmd` shim such as `pnpm`
cannot start). A command that cannot run, exits non-zero or prints nothing fails, as does a
printed file that does not exist; it never falls back, and the script itself is not read for
test paths. Set `"failUntracked": true` to fail a test file git does not track even when a
runner claims it, and any file a listed runner prints or a list-mode Vitest config lists, by
the path it prints, that git does not track (untracked, ignored, outside the root or reached
through an untracked link), whatever paths the scan is limited to: written but never added, CI
never sees it.

**`scripts/report-test-changes.mjs`: what a branch did to its tests.** It compares each
changed test file at the merge base with the branch (`--base`, default `origin/main`;
`--head <ref>` for a commit, else the working tree with uncommitted edits) and lists:

- a test or scenario file deleted, and fewer tests or assertions in a file;
- a skip added, including a whole file's (`pytestmark`, `test.describe.skip`, `xdescribe`),
  a conditional skip made unconditional, and a new file born with an unconditional skip;
- an assertion line changed (an expected value, a matcher), and exact matchers traded for
  loose ones (`toEqual` for `toBeDefined`);
- a snapshot that lost lines, and a runner config (Vitest, Vite, Playwright, Jest, pytest,
  a tests `CMakeLists.txt`) or the quarantine/discovery policy register changed or added;
- a coverage floor lowered or dropped in the ratchets config, a group or unit removed from it,
  or a unit's `include`, `exclude` or `report` or a group's `paths` changed (`--ratchets <path>`
  for another config).

It quotes the lines involved. A rename is compared with its old self; in the working
tree, stage a move (`git mv`), or the untracked new file is unseen and the old one reads
as deleted. It counts JavaScript and TypeScript, Python, Rust, C++ (doctest, Catch2,
GoogleTest) and `*.scenario.yaml` steps lexically, file by file. A test moved between
files shows as one fewer in the old file; the totals, which include new test files, net
it out. Not seen: a test called through an alias (`const linux = it.skipIf(...)`), a
narrowed scenario `expect:` block, and anything a count and a changed line cannot show,
so read the test diffs as well.

It also weighs what the branch added, in an `Added tests` section: per language, the lines added
to test files and to source files with their ratio, and each new test file with its line count.
Helpers under a test folder (`tests/`, `__mocks__/`, `fixtures/`) weigh as test lines, and a Rust
file holding both source and `#[test]` functions is counted apart. The section counts and never
judges: it lets a reviewer ask whether a new file's cases could sit in an existing file or table.

It exits 0 whatever it finds, because many deletions are
right; `--json` gives the same report to a program and `--measures-out <file>` writes a Health
1.0 measures file. Pass `--prove-added` (with optional `--with <path,path>` for shared test
helpers and `--timeout <seconds>` for the per-step time limit) to run every added test case
against the base's source and append an `Added test proof`
section classifying each case as `failed-as-expected`, `passed-without-the-change`,
`failed-otherwise`, `could-not-replay` or `timed-out` (a check stopped at the proof's step time
limit). Run `--prove-added` on branches whose change is a fix; on feature branches it stays
optional, because new feature tests normally fail on the base for want of the new code. Put the
Markdown in the pull request with a reason for each item (including any
`passed-without-the-change` case, such as pinning behaviour before a refactor): a reviewer treats
an unexplained one as a blocker.

Proof engine resolution: if `<root>/scripts/findings-prove-added.mjs` exists, `--prove-added`
loads its `proveAddedFiles` export; otherwise it uses the built-in portable JS/TS engine
(`scripts/prove-added-js.mjs`, shipped with this skill, needing only Node and git). The built-in
engine creates one temporary detached worktree at the merge base, installs from a recognized
lockfile at the repository root when one exists, overlays each JS/TS test file (plus its adjacent
`__snapshots__/<file>.snap` for Vitest, and any `--with` helpers) in turn, runs it with **Vitest**
(`--reporter=json`, nearest matching config, `CI=true`) or **`node --test`** (for files that
import `node:test`, run directly with Node without extra loaders such as `--import tsx`), and
removes the worktree afterward. A Vitest-only repository with a root lockfile whose tests resolve
workspace source directly needs nothing extra beyond its lockfile and installed `vitest` (pass
non-adjacent snapshot files via `--with`). A repository with nested package lockfiles, a required
pre-test workspace build, a custom Node loader (`--import tsx`), or Python, Rust, C++ or
Playwright tests adds `<root>/scripts/findings-prove-added.mjs` exporting
`async function proveAddedFiles({ root, mergeBase, head, files, withPaths, timeoutSeconds, beforeByFile, err })`
returning `{ byFile, logs?, notes?, interrupted? }`, where `byFile` maps each repo-relative path
to `{ check, result, why?, cases, failedCases, addedCases, skippedCases?, rels }`. Without that
adapter, non-JS files are reported `could-not-replay`.

**`scripts/report-test-counts.mjs`: repository-wide test inventory.** Counts tracked test files,
tests, assertions, skips, unconditional skips, scenario files and steps across JS/TS, Python,
Rust, C++ and `*.scenario.yaml`, plus quarantined files and test-discovery exemptions. Pass
`--measures-out <file>` to emit Health 1.0 measures.

**`scripts/report-coverage-measures.mjs`: coverage measures from runner artifacts.** Reads
Istanbul `coverage-summary.json`, Istanbul/Vitest `coverage-final.json`, Python `coverage.py`
JSON and LCOV (`lcov.info`) via `--input [<unit>=]<path>` or `--scan`, failing on an empty
input set unless `--allow-empty` is passed, and writes weighted totals plus per-unit coverage
percentages with `--measures-out <file>`. Its parsers are exported, and `parseCoverageFiles`
gives the same artifacts file by file: read coverage through them rather than writing another.

**`scripts/check-coverage-ratchets.mjs`: a floor per group of files, only rising.** One
threshold per package lets a new untested module hide behind the tested rest, and a threshold
in each runner's config is one more place to lower it. The floors live in one config instead,
`scripts/policy/coverage-ratchets.json` by default (`--config <path>` for another):

```json
{
  "units": [
    {
      "path": "packages/core",
      "report": "coverage/coverage-final.json",
      "include": ["src/**/*.ts"],
      "exclude": ["src/**/*.test.ts"],
      "groups": [
        { "name": "parser", "paths": ["src/parser/**"], "floors": { "branches": 90, "lines": 95 } },
        { "name": "rest", "paths": ["src/*.ts"], "floors": { "statements": 80, "lines": 80 } }
      ]
    }
  ]
}
```

A unit is a directory whose tests write one coverage artifact (`report`, else the first of
the four formats found in it or its `coverage/`); `include` and `exclude` name its sources
among the files git lists, and globs are relative to the unit. Every source must be in
exactly one group: one in none or in two fails, and so does a group matching nothing, so a new
module gets a floor the day it lands. `--membership` checks only that, needing no coverage, so
a hook can run it. Grading also fails a group below a floor (`statements`, `branches`,
`functions`, `lines`, in percent above 0), a floor on a metric the format does not record (LCOV
has no statements, coverage.py no functions) or that a file's Istanbul or coverage.py record
carries no counters for (LCOV omits a metric a file has none of, so there it counts as zero),
a file listed twice (merge LCOV tracefiles first), a missing report and one older than a file
under its unit. It reconciles the report with the sources both ways, so a runner's own coverage
`exclude` cannot shrink what a floor covers. Floors only rise: `report-test-changes.mjs` lists
a lowered one, which needs its reason in the pull request. Move a runner's thresholds here
rather than keeping both, and run grading in the same job as the coverage, after it; paths
after the options limit grading to the units at or under them, for a gate that tests only the
affected units, and a path that does not exist fails. A gate that tests only what a change
affects must count the config and these scripts as inputs of the units' tests, or a change to a
floor alone is never graded.

**`scripts/check-portability.mjs`: no machine-specific paths, no shim spawns.** Fails on
Windows drive and user-home paths and on a package manager started by bare name without a
shell (`execFileSync('pnpm', ...)`, ENOENT on Windows), warns on hardcoded localhost URLs,
and takes `// portability-ok: <reason>` on the line or the one before. The repository's scope
(`include`, `exclude`, `skipSegments`, `extensions`, whether Markdown and comment lines are
scanned, the localhost allowlist, the helper its spawn finding names) lives in
`scripts/policy/portability.json` (`--config <path>` for another). A full scan that finds no
file fails, and so does one in a work tree git cannot list: it never falls back to walking the
folder there, and a hook's `GIT_DIR` and other location variables are ignored. It skips only
itself by real path (not other files with the same name), skips a tracked file deleted from the
working tree without counting it, refuses an all-deleted scan as vacuous, and reports any other
read or UTF-8 decode error as a failure without counting the file as checked. A hook can pass
its staged files; a named file that is not there is a bad argument.

If a software factory or another agent loop may repair a failing branch, list the
scripts, the registers and the ratchets config among the paths a repair may not edit, or the repair can pass
by registering a skip.
