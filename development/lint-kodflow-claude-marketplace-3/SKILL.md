---
name: lint
description: 'Multi-language linting. Auto-detects project language(s) and dispatches to the
  appropriate workflow. Go projects with ktn-linter: drives ktn-linter''s own ordered fix
  plan. Other languages: lint-fix-iterate loop with language-specific tools. Makefile-first:
  uses `make lint` when available. Use when to run the project''s linters and fix what they
  find. Prefers `make lint` when a Makefile defines it; otherwise detects the language and
  picks the right toolchain.'
metadata:
  short-description: Multi-language linting
  generated-from: plugins/*/skills/lint
  argument-hint: '[path] [--check] [--changed]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-review/0.0.0-red2d1503edb9`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /lint - Multi-Language Linting

the arguments

Detection result of this repository (JSON from `detect-project.sh`):

!`bash "${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-review/0.0.0-red2d1503edb9"/skills/_shared/scripts/detect-project.sh || true`

Use the library-documentation tool and `query-docs` to check a linter rule or a framework's lint configuration.

## Arguments

| Typed | Run |
|-------|-----|
| nothing | the whole project, findings fixed |
| `<path>` | lint and fix that path only; the final check covers that path only; nothing outside it changes |
| `--changed` | the files changed against the default branch plus the working tree |
| `--check` | report only, and nothing is written in the project: no formatter, no autofix, no edit, no worktree, no `ktn-linter prompt` (it writes files); build and tests are skipped |

The options combine. For Go, a path or `--changed` becomes the packages that hold those files: only the findings of the files asked for are fixed, those of the other files are reported, never edited.

## Contract

1. Build and run the tests with the project's own command, once before the first change (formatting included) for all the languages together, on the touched packages after each fix round, and in full before the last lint. Build fails before any change: stop, no linter result can be trusted. Tests fail before any change: list them as already failing and go on; a fix is judged only by the checks that passed before it. A check that passed before a fix round and fails after it is a new failure, whatever it did at the start: revert that fix, report its finding under "Contested", lint that language again; if it still fails, stop and say which. Revert a lint fix that changes behaviour. Before deleting a function reported as unused, search for its name across the repository, build tags and generated code included.
2. Never reach zero by suppression: no `//nolint`, `# noqa`, `eslint-disable`, `#[allow]`, rule disabled in config or excluded path, unless the user asks for that one.
3. Safe autofixes only: `rubocop -a`, `ruff check --fix` without `--unsafe-fixes`. Review the diff after any autofix.
4. Fix every other finding. One you can show to be wrong is not "fixed": see False positives.
5. At most 5 fix rounds per language (for ktn-linter, per phase). When the limit is reached, run all the tests, lint a last time and report what is left.

## Who fixes

The main thread detects, runs the linter, dispatches the fixes and verifies. When it may not edit in the repository (kodflow-hooks refuses with `[motif:root]`), one general-purpose worker makes the changes: `[general-purpose-ok]`, `model: "sonnet"`, `effort: "medium"`. Its brief holds the Contract, False positives, the resolved linter command and the list of checks that already failed. Decide from `git status --porcelain` before the first change, formatting included:

- Uncommitted changes in the tree: the worker edits in place in the user's checkout, commits nothing, and its brief says this is the lint of work in progress. Before a fix round, copy to the scratch folder each file the round may change (every file in scope for a formatter or an autofix) and revert from that copy. Never `git checkout`, `git restore`, `git reset` or `git stash` in this tree: they would take the user's lines too. The brief says so.
- Clean tree: nothing changes in the user's checkout. The worker installs the dependencies in its own worktree from the lock file (`npm ci`, `uv sync --frozen`, ...), runs the formatter, the autofix, the manual fixes and `ktn-linter prompt` there, and opens one PR `chore(lint): ...`. The final check runs in that worktree.
- Two workers in parallel only on disjoint packages.
- Without the hooks, the main thread fixes in place, with the same copies and the same forbidden commands.

## False positives

- **ktn-linter** (the executable resolved by `go.md`): look for an open issue on `kodflow/ktn-linter` for the same rule and case. Only when there is none, open a complete one (rule ID, minimal reproduction without private code, file:line, expected and actual result, version). Then report the finding under "Contested", with the link to the issue, and continue. For an assisted finding, `ktn-linter verdict <file>.go:<decl>` prints an ADR skeleton that a human must sign: propose it, never sign it. A queue of such issues is cleared with `kodflow-review:ktn-issues`.
- **Other linters:** report the finding under "Contested", with the reason.

## Routing

The JSON above holds `languages[]` (each with its `marker` path and all its `markers[]`), `build_system.targets[]`, `tools{}` and `project_type`. Use it for every routing decision; do not check the markers again. It covers the whole project: when `/lint` got a path, run the script again with that path (the folder, for a file) as its argument and use that result, whose markers are relative to its `project_root`. When it is empty or holds an error, run the script again by hand; if it still fails, read "Detection without the script" in `generic.md`.

When the markers are nested (`services/api/go.mod`), run the linter in the folder of each one, and name in the report any folder left out: at the root of such a repository golangci-lint has no module. A marker at the root covers the ones below only when it declares them (npm or Cargo workspace) or when its tool walks the subfolders.

First match wins:

| Situation | Do |
|-----------|----|
| Makefile with a `lint` target | Read the target first, then see "The `lint` target" below. No language dispatch, except where that paragraph says so. |
| Go and (`tools.ktn_linter`, or `./builds/ktn-linter`, or a `cmd/ktn-linter/` folder, or, only when none of those, `tools.project_linter`) | Read `go.md` |
| Go without ktn-linter | Read `generic.md`, with golangci-lint |
| Any other language | Read `generic.md`, with the language's tools |

**The `lint` target.** When CI lints with another command, use that command in its place, with the same steps. Build and test once, run it, fix under the Contract until only contested findings are left, run all the tests, run it a last time. It takes no path: with a path or `--changed`, fix only the findings inside the scope, report the others, and the final check is "no finding left inside the scope". With `--check`, run it alone, without build, tests or fixes. When it fixes or formats, never run it with `--check`, a path or `--changed`, nor with `--check` when it writes anything else in the project: take the language's own route below.

Several languages: build and test once for all, then one language after the other (primary first), each under its own file. After the last one, run all the tests again (a new failure: Contract, item 1, then lint again the languages where a fix was reverted) and write one report.

A tool that is missing is skipped with a message and listed under "Not run"; it never fails the run.

## Final Report

One report, whatever the route:

```text
/lint - COMPLETE
  Languages        : <each, with the command run>
  Scope            : whole project | <path> | changed files | check only
  Findings         : <before> -> <after>, per language
  Build and tests  : pass | FAIL (<which>) | already failing before: <which>
  Contested        : <finding, reason, issue link>
  Outside the scope: <findings of other files, left as they are>
  Not enabled      : <e.g. ktn-linter phase 8 (tests)>
  Not run          : <tool missing, or one that --check leaves out because it writes in the project>
```

## Links

| Need | File |
|------|------|
| Go with ktn-linter | `go.md` |
| Any other language, golangci-lint, detection without the script | `generic.md` |

Go edits are already linted after each write (ktn-hook, or kodflow-hooks `lib/lint.sh`). For another language on a loop, the user types `/loop 10m /lint --check --changed`.
