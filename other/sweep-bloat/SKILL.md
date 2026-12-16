---
name: sweep-bloat
description: >
  Ranks oversized, copied or high-churn code to split bloat, sweep defects
  (filing only with a failing test), or rank test files (`tests`). Use for
  bloat, defect or test sweeps; `check` only reports.
argument-hint: "[check] [defects | tests] [area:<name>] [budget:<n>]"
metadata:
  source: botcore
  version: 1.4.2
  portable: true
---

<!-- Generated from skills/exports.json; edit the canonical bloat-sweeper skill. -->

# Bloat sweeper

A commit gate that blocks at the review threshold makes every feature stop and split
the file it is growing. This sweep takes that job instead: the commit only guards
runaway growth (`file_size_error`, 1,500 lines is a good value), and a periodic pass
finds what has grown, judges it, and fixes a few items with the time to do it well.
It only works if every pass ends with fixes on their way to the main branch and a
recorded measurement, so it fixes instead of filing.

| Argument | What runs |
|---|---|
| _(none)_ | Measure, record, fix the top items in one PR, report. |
| `check` | Measure and report candidates (works with `bloat` and `tests`). Records and changes nothing. |
| `defects` | Inspect ranked hotspots for defects; file only with a verified failing test. |
| `tests` | Rank test files by size, mock assertions, mock declarations, duplicated cases, and coverage-citing names/titles; fold candidates or propose removal for owner approval. |
| `area:<name>` | Work in that area instead of the one the report names. |
| `budget:<n>` | Act on at most `n` items (default 3). |

Act on at most the budget. Ranking forces the comparison that matters, which item is
worse; the next pass finds the rest again.

## 1. Measure and record

Start on a fresh branch off the main branch, then from the repository root:

```bash
node <this skill>/scripts/sweep.mjs trend             # earlier passes and the verdict
node <this skill>/scripts/sweep.mjs bloat --record    # this pass; --area <a> to choose
node <this skill>/scripts/sweep.mjs bloat --measures-out <file>  # Health 1.0 measures JSON
node <this skill>/scripts/cognitive-complexity.mjs --measures-out <file>  # trend-only complexity
```

`bloat --measures-out <file>` writes the sweep's counts (`files_over_warn`, `largest_source_lines`,
`duplicated_lines`, `clone_groups`, `spreading_clones`, `cohesive_exemptions` and any repository
`[sweep] measures` under the `sweep_custom.` prefix) as a Health `schema_version = "1.0"` measures
file (`--target <id>` is optional). `scripts/cognitive-complexity.mjs` measures Sonar-style
cognitive complexity per function across JS/TS, Python, Rust and C++ as an advisory trend only
(always exits 0; review one month after landing before deciding on any threshold).

`bloat` ranks files at or over `file_size_warn` by lines past it times (1 + commits
in `churn_days`), so the big file people keep editing comes first. It lists code
copied between files, widest spread first, marks anything an open pull request
touches, and names an area: the nearest package (a directory with `package.json`,
`pyproject.toml`, `Cargo.toml` or `go.mod`) holding the top free file. `--record`
comments the measurement on the trend issue before anything changes, so the log
shows the main branch as daily work left it. With no area given and none free, a
scheduled pass can take `sweep.mjs area`: its first line is this week's area in a
rotation through every area, and the rest lists the rotation. An `--area` that holds
no measured source is refused with the areas meant most likely.

It measures tracked source (TypeScript, JavaScript, Python and Rust by default) and
never tests, stories, declarations, or anything under a `test`, `tests`, `build`,
`dist`, `vendor`, `coverage` or `generated` directory, so a hand-written package with
one of those names is not measured. Nor does it measure the skills Botcore seeded
under `[skills] source_dir` (`metadata.source: botcore`): `skill-seed --update`
replaces them, so a cut there would not last. A copy you keep and edit yourself (one
named in `[skills] skip`) should drop `source: botcore` from its metadata, or the
sweep will not measure it.

Settings are under `[sweep]` in `botcore.toml` (`[tool.botcore.sweep]` in
`pyproject.toml`): `trend_issue` (an open issue, needed for `--record` and `trend`),
`cohesive` (default `sweep-cohesive.json`), `exclude` (path prefixes),
`include_names` (file-name patterns measured although skipped by default, such as
`"*.stories.*"` where a size limit counts stories; `*` and `?` stay within a name,
`**/` spans directories), `churn_days` (90), `extensions`,
and `measures`: a command printing the repository's own measures, such as bundle
chunk sizes, as `{"measures": [{"key", "label", "value"}], "lines": [...]}`, with
only JSON on stdout. Those join the report's header and the trend, which reads a
rise as worse, so report measures where bigger is worse.

`trend` reads only the comments the authenticated `gh` account wrote, keeps only
records whose values are all numbers, and names measures by the labels `measures`
prints now, so run `trend` as the account that records. A comment anyone else
writes on the trend issue cannot change the verdict.

If `trend` says **NOT KEEPING UP**, a measure has risen three passes running and
deferral is losing. Still do the pass, then put the decision to the owner with a
recommendation: a larger budget, a second pass each week, or a per-commit check for
that one measure.

## 2. Choose

Take the top `budget` items in the named area, in this order:

1. **Copies in three or more files.** Agents copy what they find, so a spreading
   pattern is the one kind of bloat that gets more expensive each week.
2. **Oversized files**, top of the ranking first.
3. **The repository's own measures**, when `measures` reports them: a chunk every
   visit downloads that the first screen does not need, or a chunk far larger than
   its feature warrants. Growth from new features is expected and is not a finding.

Skip anything the report marks with an open pull request: a refactor under
someone's open diff costs them a conflict.

## 3. Judge before cutting

Size flags a file; it does not convict it. For each oversized candidate, name the
seam: which responsibility moves, and what stays. A file with one job that takes many
lines (a barrel, a table of definitions, one state machine) has no seam. Record it in
the cohesive file as `"<path>": { "lines": <now>, "reason": "<the one job>" }` and
take the next candidate; the report stops ranking it until it grows by a fifth.
Moving a template or a style block to a sibling file to shrink a number is not a fix;
it leaves the same component in two places.

For a copy, the fix is one shared helper and every copy in the area replaced. If the
copies differ in ways that matter, they are not one thing: leave them.

## 4. Fix with behavior unchanged

- Existing tests pass without edits. Where the code that moves has no test, commit a
  test of its current behavior first, then move it.
- Leave command schemas, a package's public exports, stored data and component APIs
  as they are. A change to any of them is a feature, not a cleanup.
- One commit per item, one PR for the pass, through the repository's usual PR flow.
- A file under a provenance record (imported source the repository tracks by hash)
  needs that record updated when it is split; the repository's AGENTS.md names the
  script.

A seam you named but did not cut goes on the trend issue as one checklist line.
File nothing else: the next measurement finds the rest again.

## Report

Also posted as a comment on the trend issue once the PR is open:

```markdown
## Bloat sweep: <area> (<date>)

- Fixed: <item, what moved where> (PR #n) | none
- Judged cohesive: <file, its one job> | none
- Left for a later pass: <seam> | none
- Trend: holding | NOT KEEPING UP (<measure>, decision put to the owner)
```

## Defect mode (`defects`)

Re-derived under MIT from Lushly's `do-sweep` defect mode (`lushly-dev/afd#1387`, `#2832`).
This is a sweep mode, not a commit gate requiring a failing test before every fix.

1. **Rank hotspots** in the chosen area (size weighted by recent churn, skipping files in open PRs):

   ```bash
   node <this skill>/scripts/defect-sweep.mjs targets [--area <name>] [--top <n>]
   ```

2. **Inspect up to `budget` hotspots** for real defects: logic errors, boundary failures,
   dropped errors, race conditions, or contract violations.
3. **Prove each defect with a failing test on current `main`.** Write a focused test that fails
   for the exact reason you would file (either as a standalone test file to paste in the issue,
   or committed on a branch). A suspicion without a failing test is reported in the sweep output
   and filed nowhere.
4. **File only through `defect-sweep.mjs file`:**

   ```bash
   node <this skill>/scripts/defect-sweep.mjs file \
     --title "<defect title>" \
     --summary "<what fails and why>" \
     --test-name "<failing test name>" \
     --test-file <path/to/repro.test.mjs> \
     --expect-output "<key failure line>" \
     --labels "status:planned,execution:bounded,type:bug,area:<area>" \
     -- <test command...>
   ```

   `--test-file` must point to a regular file inside the repository (paths or symlinks outside
   the repository are refused in both pasted and `--test-branch` modes). The test command after
   `--` must bind to `--test-file` (by its repo-relative path, absolute path, `--dir`/`--directory`/`-C`
   relative path such as `pnpm -C <pkg>` or `uv --directory <pkg>`, pytest `path::test`, `:line`,
   or `cargo test --test <stem>` matching `tests/<stem>.rs`; inline-eval invocations like
   `node -e`, `sh -c`, and `python -c` are refused; this is a binding guardrail rather than a
   sandbox proof). A shell's or interpreter's script argument (node, python, perl, ruby, `pwsh -File`;
   `powershell -File`, versioned names such as `python3.12`; every file under `node --test`, and
   `bun test` takes only `./` paths) must be the test file itself, also behind `stdbuf`, `setsid`,
   `busybox` and package runners (`uv run`, `pnpm exec`, `npx`, read option by option, so a script
   the runner runs itself must be the test file too); `sudo`, `doas` and `xargs` are refused, as are
   a runner's shell-code or shell-setting option (`npx -c`, `--script-shell`, `--node-options`), a
   local package (`npx -p ./x`, `uv run --with ./x`), a preload of a file or URL (`node --import ./x`,
   `--test-global-setup`, `bun --preload`, `ruby -r` with `-I`, `perl -M`, `perl -d`), an unknown
   node option written without `=` right before the script, and a `python -m` module (or parent
   package) that is another file in the repository. Also refused: a `..`
   segment in any argument, an assignment that can run other code (`BASH_ENV=`, `PATH=`,
   `NODE_OPTIONS=`, `npm_config_*=`, `UV_*=`, `LD_*=` and the like), `env -S` or a wrapper's change of directory, a
   shell's stdin or startup-file options (`-s`, `-i`, `-l`, `--rcfile`), and on Windows a
   root-relative path such as `/Users/...`. Pass `--test-branch <branch>` alongside `--test-file <path>` when the failing
   test is committed on a branch (the script verifies the file on disk matches the committed blob
   byte-for-byte and records the commit SHA). The script runs the test command and refuses to
   file if the test passes (exit 0), fails to start, prints a runner-level missing-file/zero-test
   or collection error, does not identify `--test-name`, or misses `--expect-output`. It requires
   `type:bug` and validates labels with `scripts/issue-labels.mjs check --labels` when present
   (`triage-issues` rules). Pass `--dry-run` to check the payload before filing.

```markdown
## Defect sweep: <area> (<date>)

- Hotspots inspected: <files>
- Filed (verified failing test): <#n — title (test name)> | none
- Unproven suspicions (not filed): <note> | none
```

## Test mode (`tests`)

`bloat` skips test files so source measurements stay separate; `tests` measures the
tracked test files it skips.

1. **Rank test files:**

   ```bash
   node <this skill>/scripts/sweep.mjs tests [--area <a>] [--top <n>]
   node <this skill>/scripts/sweep.mjs tests --json
   node <this skill>/scripts/sweep.mjs tests --measures-out <file>
   ```

   `tests` ranks test files by five signals that need no judgment: line count, share of
   assertions on mock calls, mock declarations per file, test cases duplicated across
   files, and file names or test titles that cite coverage (leaving out tests of a
   source module whose own name contains `coverage`). Open pull requests are marked so
   candidates under active review are skipped.

2. **`check` only reports:** when run with `check` (`tests check`), print the ranked
   candidates and duplicated-case groups and stop. Edit, fold, delete, and record
   nothing.

3. **Judge before acting:** signals flag a test file; they do not convict it. A large
   conformance suite, a file mapping every store method, or an integration suite with
   distinct behavioral assertions earns its place. Skip files touched by an open pull
   request.

4. **Act by folding (up to `budget`):** acting on a candidate means folding its
   worthwhile cases into an existing test file or parameterized table (such as
   `it.each` or `@pytest.mark.parametrize`), keeping every distinct behavioral assertion
   intact and passing the repository's test-change report.

5. **Retiring a test requires owner approval:** the sweep proposes removal; it never
   deletes a test on its own. Removing a test follows the owner's decision on retiring
   a test: get the owner's approval each time, backed by proof that another check also
   failed every recorded catch of the test or that the test cannot fail.

```markdown
## Test sweep: <area> (<date>)

- Folded: <candidate -> target file or table> (PR #n) | none
- Kept after reading: <file, why it earns its place> | none
- Proposed for removal (awaiting owner approval): <file or case, proof> | none
```
