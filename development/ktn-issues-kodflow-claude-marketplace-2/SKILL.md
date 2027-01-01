---
name: ktn-issues
description: 'Clear the reports about a linter''s behaviour from its open issues (default
  kodflow/ktn-linter): judge each one against earlier lazy verdicts, close the lazy ones with
  a rewrite that lints clean, fix the rest red-test-first and narrow, one commit per issue,
  one pull request per train, then a review round that tries to break every new exemption.
  Use when the false positives and defects reported to ktn-linter, or to another linter run
  the same way, must be cleared as a batch — "triage and fix all open issues", "go through
  the false positives". Not for one known defect (`kodflow-workflow:fix`, then `kodflow-review:debug`),
  nor for running the linter on a project (`kodflow-review:lint`).'
metadata:
  short-description: Clear the reports about a linter's behaviour from its open issues (default
  generated-from: plugins/*/skills/ktn-issues
  argument-hint: '[<owner>/<repo>] [--triage-only] [--issue <N>[,<N>...]] [--all-kinds] [--resume]'
---
> Paths below are rooted at `${CODEX_HOME:-$HOME/.codex}/plugins/cache/kodflow/kodflow-review/0.0.0-red2d1503edb9`, where Codex installs this plugin. If that directory is missing, the plugin root is the directory two levels above this SKILL.md.


# /ktn-issues — every report judged, the lazy ones closed, the rest fixed

the arguments

A linter's issue queue holds two kinds of report that look alike. A
**legitimate** one says the rule is wrong: the code it flags is fine, or the
rewrite it asks for is worse or impossible. A **lazy** one says the rule is
inconvenient: the reporting project would rather be exempted than change code
the rule is right about. Exempting a lazy report is not kindness — it silences
every real finding of the same shape, in every project, from then on.

So the order is fixed: precedent first, verdict second, code last. And the code
that does get written is held to one rule above all others:

> **Narrow, never widen.** An exemption that silences genuinely wrong code is
> as serious as the false positive it fixed. Measured on a real run: two
> independent reviews found **23 too-wide exemptions in 46 fixes**. Budget that
> review round from the start; it is not optional polish.

---

## Arguments

| Pattern | Action |
|---------|--------|
| *(none)* | Target `kodflow/ktn-linter`, full run: phases 0 → 8 |
| `<owner>/<repo>` | Same run on another linter repository |
| `--triage-only` | Phases 0 → 4: verdicts and lazy closures, no fix |
| `--issue <N>[,<N>...]` | Only these issues, whatever their kind — still checked against **all** precedents |
| `--all-kinds` | Also fix features, performance, refactors, docs and CI, which are only listed by default |
| `--resume` | Reload the ledger (below) and continue at the first issue without a final state |
| `--help` | Print the help block and stop |

## --help

```
════════════════════════════════════════════════════════════════
  /ktn-issues — judge every report, close the lazy, fix the rest
════════════════════════════════════════════════════════════════

Usage: /ktn-issues [<owner>/<repo>] [--triage-only] [--issue N,...]
                   [--all-kinds] [--resume]

  Read     ALL open issues, no sampling · every closed `lazy` verdict
  Select   reports about the linter's behaviour; the rest is listed, not
           fixed (--all-kinds) · blocked, epic, human-only always wait
  Lazy     close not_planned + label `lazy` + a rewrite that lints clean
  Fix      red test first · narrow · negative control both directions
  Ship     one commit per issue (Fixes #N) · a PR per train · never merges
  Review   /code-review max · /review · exemption breaker · corpus diff

  Ledger   ${XDG_STATE_HOME:-~/.local/state}/ktn-issues/<owner>-<repo>/
════════════════════════════════════════════════════════════════
```

**If `the arguments` contains `--help`:** print it and STOP.

---

## Phase map

| Phase | What | Module |
|-------|------|--------|
| 0 | Preflight: target, base branch, commands, heavy-work wrapper, agent cap, baseline, trains | this file |
| 1 | Inventory: every open issue, counted against the forge's own total | this file |
| 2 | Precedents: every closed `lazy` verdict and its closing comment | `triage.md` |
| 3 | Selection, then a verdict per issue, with an independent challenge of each lazy one | `triage.md` |
| 4 | Close the lazy ones | `lazy.md` |
| 5 | Fix the legitimate ones and the selected non-rule issues, heavy ones in full | `fix.md` |
| 6 | One commit per issue, one branch per train | `commits.md` |
| 7 | Strict review round, fixups folded into each issue's own commit | `gate.md` |
| 8 | Push each train, open its PR, report | this file |

Phases run in order. A phase does not start while the previous one has an
issue without a recorded outcome.

---

## The ledger

One line per issue in `$STATE/ledger.tsv`, where
`STATE=${XDG_STATE_HOME:-$HOME/.local/state}/ktn-issues/<owner>-<repo>` — never
under a temporary directory a session may wipe, never in the repository.

```
number  kind  verdict  precedent  state  commit  train  note
```

- `kind`: `rule` (a report against a rule's verdict) or `other` (bug, feature,
  refactor, performance, docs).
- `verdict`: `lazy` | `legitimate` | `n/a` (for `other`, or a `rule` report that is a feature request) | `obsolete` (already
  fixed on the base branch — proved by re-running the reproduction).
- `train`: the train the issue ships in (phase 0, row 9); empty when nothing ships.
- `state`: `open` → `judged` → `red` → `fixed` → `reviewed` → `shipped`, or one of
  the other final states.

Final states: `closed-lazy`, `closed-obsolete`, `needs-info` (`note` holds the link
of the comment that asks for the reproduction), `deferred` (`note` holds the
reason, mandatory) and `shipped`. With `--triage-only`, `judged` is final for a
legitimate issue and for a selected `other` one.

The run is finished only when **every issue number from phase 1 has a final
state**; with `--issue`, every number it lists. A number with no line is a skipped issue, and skipping is the one thing
this skill exists to prevent.

Phase 0 writes its results to `$STATE/run.env`, one `KEY=value` per line, the value
as it is, read and never sourced: `SESSION` (`${CLAUDE_SESSION_ID}`), `ARGS`,
`BASE`, `CHECK`, `WRAPPER`, `CAP_ALIVE`, `CAP_COMPILE`, `LINTER_BIN`. After a
compaction or on `--resume`, read `run.env` and the ledger, then read again the
module of the current phase before acting. `--resume` writes the new `SESSION`,
keeps the other values and starts at the first non-final line. `--triage-only` stays in
`ARGS` only when typed again: without it, the `judged` issues go on to phase 5. The
plugin's hook finds the run by that id and shows its progress after a compaction.

Before writing `run.env` for a new run, look at the ledger already in `$STATE`. When a
line has no final state, ask whether to resume that run (as `--resume`) or to put it
aside: move `$STATE` to `${STATE%/*}/aside/<owner>-<repo>-<date>-<time>`. A finished run
is put aside without asking. Never write over a ledger.

---

## Phase 0 — Preflight

| # | Check | Refuse when |
|---|-------|-------------|
| 1 | `gh auth status` and read access to the target | not authenticated |
| 2 | **Base branch.** `git ls-remote --exit-code --heads origin develop`: when the target has a `develop` branch, that is the base and every branch starts from a fetched `origin/develop` (such a repository takes its pull requests on `develop` and receives only promotions on the default branch); otherwise the base is the default branch. Work happens in a **worktree** of its own (`<repo parent>/.worktrees/<repo>-issues-<date>`), never on the base or the default branch | the main checkout is dirty and no worktree can be made |
| 3 | **Local check command.** Read the target's `CLAUDE.md` (and its `Makefile`, `CONTRIBUTING`) for the narrow command a contributor runs before a commit, and run that and nothing wider: the whole build, the whole test tree, the self-lint and the corpus are the CI's work, not a laptop's. Where the file names none, the narrowest build and test of the packages the diff touches. The ktn-linter case is spelled out below | the target names no way to check a change locally |
| 4 | **Heavy-work wrapper.** On a shared, memory-capped host every build, test, lint and corpus run goes through the host's wrapper. Never hard-code one: take it from the user's or the project's `CLAUDE.md` (a section on heavy work or memory caps naming a command), confirm it with `command -v`, and prefix every heavy command with it — in your own calls and in every agent brief. None named: run heavy jobs one at a time when `MemAvailable` is under 16 GiB | — |
| 5 | **Agent cap.** The host's limit on live and compiling agents, from `CLAUDE.md`; none stated: 3 alive, 2 compiling | — |
| 6 | **Baseline red, read from CI.** Do not run the suite to find out what is already red: read the latest completed run of the base branch (`gh run list -R <owner>/<repo> --branch <base> --status completed --limit 5`, then `gh run view <id> --log-failed`) and write the names of the failing tests to `$STATE/baseline-red.txt`, with the run id. Every agent brief quotes that list **by test name**; any other red test is that agent's to explain | the latest run of the base fails to build, or no run exists |
| 7 | **Scratch.** `$STATE/scratch/` with one subdirectory per issue (`$STATE/scratch/<N>/`). Each agent writes only in its own; two agents sharing a scratch file overwrite each other's reproductions silently | — |
| 8 | The `lazy` label exists on the target (`gh label list -R <owner>/<repo> --limit 1000`); create it if missing | no right to create labels |
| 9 | **Trains and review budget.** A train is the set of tickets that ship together: those sharing one train tag in the issue body or labels (a letter after the batch, such as `L2-A`); where the target has no such tag, tickets grouped by area. Read the review budget from the target's own `.github/flow-policy.json` **on the base branch**, never from a number remembered here: each reviewer under `reviewers` carries `soft` and `hard` ceilings (files, lines, patch bytes, largest patch) and an `exclude` list of paths that do not count. Take the lowest `soft` of each measure; a train stays under all of them, and `hard` is a limit the PR never approaches. Estimate each train from the issues' scope before fixing, measure it before pushing. When the target documents a command that measures a branch against its review budget, run it; exit 1 means split at an issue boundary. Otherwise measure files, lines, patch bytes and the largest patch of `origin/<base>...HEAD`, each against its own ceiling, with the reviewer's `exclude` globs applied. Split a train that is over on any one, at an issue boundary. No policy file: split so that one commit-by-commit reading is still possible, and say so in the PR | a single issue alone exceeds the soft ceiling: stop and report it |
| 10 | **Linter under test.** Build one binary of the base commit, once, through the wrapper, from a worktree of the base, for triage and lazy closures (`LINTER_BIN`); and one of each train's tip before `gate.md`, built again after the last fixup of rule code, for the corpus comparison. These are the only program builds of the run. Fixers build none: their proof is the rule's fixture test (`fix.md` sections 2 and 4). Every pasted result names the commit of its binary. The linter on PATH is a release, never a proof. The build command is the one the target's `CLAUDE.md` names for one binary | the binary does not build |

### Target-specific: kodflow/ktn-linter

The rules above are the general case; this repository adds its own, read from
its `CLAUDE.md` and its `.github/flow-policy.json`:

- Base: `origin/develop`. Pull requests target `develop`; `main` takes only
  promotions of it.
- Local check, on the packages the diff touches and nowhere else: `gofmt`,
  `go vet`, then `GOMAXPROCS=2 go test -p 1 -count=1` with those package paths.
  Never Bazel, never the Makefile's build, test, validate or lint targets, never
  the `./...` pattern: the full suite and the self-lint run in CI.
- Linter under test: `go build -o $STATE/bin/base-<sha7> ./cmd/ktn-linter`.
- Already-red tests: the latest completed CI run on `develop`
  (`gh run list -R kodflow/ktn-linter --branch develop`).
- Trains: the `Train` field of the issue body (`L2-A`, `L2-B`, …), each with its own PR,
  under the soft ceilings of that file's `reviewers` block.
- Heavy work (the builds of row 10, the corpus comparison of `gate.md`) goes
  through the host's wrapper (row 4), one at a time.

## Phase 1 — Inventory

```bash
gh issue list -R <owner>/<repo> --state open --limit 1000000 \
  --json number,title,body,labels,author,createdAt,url > "$STATE/open.json"
```

Then **prove the inventory is complete**: `jq length` equals the forge's own total,

```bash
gh api graphql -f query='query($o:String!,$r:String!){repository(owner:$o,name:$r){issues(states:OPEN){totalCount}}}' \
  -f o=<owner> -f r=<repo> --jq .data.repository.issues.totalCount
```

A mismatch is a stop, not a rounding error. Write one ledger line per number,
state `open`. Read **every body in full**: phase 3 selects from it. Of each selected
issue, read the comments too; the reproduction is often there.

`--issue` writes lines for the listed numbers only; phase 2 still reads every
precedent.

## Phases 2 to 7

Follow the modules in order: `triage.md` (precedents, selection, verdicts), `lazy.md`
(closing the lazy), `fix.md` (red test, narrow fix, controls, heavy issues),
`commits.md` (one commit per issue, fixup and autosquash, per-commit build),
`gate.md` (the review round). `--triage-only` stops after `lazy.md` and prints
the ledger and `$STATE/other-defects.md`.

## Phase 8 — Push, PR, report

1. The train branch passed `gate.md` (every check green, autosquash done, the
   per-commit check green). The review round runs on the **local** branch,
   before its first push, so history is rewritten only where nobody else has it.
2. The train's keeper pushes its branch and opens **its own** PR, based on the run's
   base branch (through the forge MCP, else `gh pr create`). A run with several
   trains opens several PRs, one after the other, each rebased on the base as
   it stands. **A rebase invalidates the gate**: after it, and after any
   conflict resolution, rerun the local check (phase 0, row 3) and the size
   measurement of row 9 on the rebased branch, and push only when both pass.
   Body: a table of the issues of **that train** — number, verdict,
   commit or closure link — plus every `Fixes #N`, the review round's counts
   (exemptions challenged, too wide, narrowed), the corpus comparison per rule or
   "corpus not compared", and the measured size against the soft ceiling (row 9).
   Lazy closures belong to no train; list them in the first PR.
3. **Never merge.** Watch CI and comments as section 4 of `../review/full.md`
   describes. Its CodeRabbit call needs `PROBE`, set first in the same command
   (without kodflow-hooks, CodeRabbit is not tracked):
   `PROBE=$(ls -d ~/.claude/plugins/cache/*/kodflow-hooks/*/hooks/coderabbit/probe.py 2>/dev/null | tail -1)`.
   Two differences:
   - The watch ends when its "Ready to merge" conditions all hold, or when
     somebody merged or closed the PR. Then go to the next train, and to the
     report after the last one. Leave an open PR open; never open its section 5.
   - On a conflict, take the base of that PR, not the default branch: rebase and
     `git push --force-with-lease` only when the project allows it (contributing
     guide, branch protection); otherwise merge that base into the PR branch and
     push normally. Either way, rerun the local check and the size measurement of
     step 2 first, and push only when both pass.

   A red check is fixed by a new commit on the branch, never by a force-push
   over a reviewed history unless the project allows it.

   Ledger: the issues of a train go to `shipped`, with the PR link in `note`, once its
   checks are green and its comments answered, or once it is merged; until then they
   stay `reviewed`, with that link in `note`. Of a PR closed without a merge, they go
   to `deferred`, with that link and the reason given there.
4. Report: issues read, lazy closed (with precedent), fixed, obsolete, waiting for
   the reporter, the PR number and CI state of each train, **every** `deferred`
   issue with its reason, the defects of other rules (`$STATE/other-defects.md`) as
   issues to open, and every issue without a final state — which should be
   none.

---

## Agents

Parallel work is welcome, within the agent cap.

### Roles

| Role | Agent | Model, effort | Does |
|------|-------|---------------|------|
| Fixer | `general-purpose`, `[general-purpose-ok]` in the prompt | `sonnet`, `medium` | One issue, in its own worktree: one commit |
| Train keeper | same agent and marker | `sonnet`, `medium` | One per train, alone on its branch: cherry-pick in issue order, tip binary, fixups, trial then real autosquash, per-commit check, rebase, size, push, PR. At preflight, one keeper makes the base worktree and the base binary |
| Judge, challenger, breaker | same agent and marker | `opus`, `high` | Its scratch directory only; the last two are never given the verdict or the reasoning |
| Main thread | — | — | Precedents, verdicts, closures, ledger, reading each proof, report |

The main thread writes under `$STATE` and nowhere else. When kodflow-hooks refuses
one of its commands with `[motif:root]`, or the session context says that code in a
repository goes to a subagent, do not retry: hand the exact text, the file names and
the commands to the fixer of the issue or the keeper of the train.

- **Route by capability, not by title.** A specialist agent with a narrow
  command scope (the developer specialists are read-only) cannot create a
  worktree, commit or call `gh`. Use specialists to judge or review.
- Each brief carries: the issue number and full text, its scratch directory
  `$STATE/scratch/<N>/`, its own worktree and branch, the heavy-work wrapper,
  the baseline-red test names, and `fix.md`'s contract (red first, narrow,
  both control directions). Not your verdict when you want a challenge — an
  agent handed a hypothesis tends to return it confirmed.
- An agent returns: its commit sha, the red output it saw, both control
  directions, and the rule's fixture test green. A claim without that
  evidence is re-run, not accepted.

---

## Guardrails

| Action | Status |
|--------|--------|
| Sampling issues, or leaving a listed issue without a final state | FORBIDDEN |
| `deferred` without its reason, or for an issue that is only hard | FORBIDDEN |
| Closing as lazy without searching the precedents first | FORBIDDEN |
| A lazy closure whose rewrite was not linted with **all** rules | FORBIDDEN |
| A fix written before its failing test was seen red | FORBIDDEN |
| An exemption without a negative control checked in both directions | FORBIDDEN |
| Copying the issue's proposed fix without judging its width | FORBIDDEN |
| A minimal patch where the issue asks for a move, split, dedup or optimisation | FORBIDDEN |
| Several issues in one commit, or one issue across several | FORBIDDEN |
| Skipping the review round, or reviewing only after the push | FORBIDDEN |
| Path-based exclusions (`testdata`, file names) to make a finding disappear | FORBIDDEN |
| A heavy command outside the host's wrapper when one is named | FORBIDDEN |
| A local command wider than the one the target's `CLAUDE.md` names (whole build, whole test tree, self-lint, corpus), except the builds of row 10 and the corpus comparison of `gate.md` section 4 | FORBIDDEN |
| Putting several trains in a single PR, or a train over the soft review ceiling | FORBIDDEN |
| Merging the PR, pushing to the default branch, `--no-verify` | FORBIDDEN |
