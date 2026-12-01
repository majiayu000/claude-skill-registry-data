---
name: spec-escapes
description: >
  Trace a bug that was fixed after shipping back to the commit and spec that introduced it, name
  the pipeline stage that missed it (spec, tests, verify, review, or outside the pipeline) from the
  spec's saved files, propose one rule to stop it happening again (saved only on a yes), and keep
  an index of escapes. Use when the user says "this bug got through", "why did we miss this",
  "trace this fix", "escaped bug", "/spec-escapes", or "spec-escapes report". Needs the bug's fix
  commit (or a PR or ticket that leads to it). Blameless: names commits and stages, never people.
  Does not fix bugs.
license: MIT
---

# Escapes

A bug got through the pipeline and was fixed later. This skill finds the commit and spec that
introduced it, says which stage missed it, and turns the miss into one rule the project keeps.

`investigate → create → approve → implement → verify → review → checkpoint → ship → (escapes, after a bug)`

**Blameless: never name or guess who wrote code. Don't run `git blame` yourself and don't look at
authors. Use the CLI, which leaves authors out. When you read commits yourself, use formats without
author fields: `git show --stat --format='%h %ad %s' --date=short <sha>` and
`git log --format='%h %ad %s' --date=short`. Never print `git show`'s default header.**

## Project config (read first)

Load `.spec-driven.yml`: walk up from the current directory to the home folder, and the first one
found wins (a `multi-repo` config only applies inside the repos it lists). If none is found, check
`~/.spec-driven/workspaces.json`, which maps each multi-repo config to its repo paths. Use the
config whose repos contain the current directory. Its values beat anything you would detect or
assume. If `{specs_dir}/team.yml` exists, it holds the team's shared rules: read it first, and let
`.spec-driven.yml` override it. This skill uses `specs_dir`, `layout`, `repos` and `tracker` (only
to read a ticket). For multi-repo projects, run the trace in each repo the fix touched, with
`--repo=<path>`.

No config? The CLI still works (repo is the git top of the current folder, specs folder is
`specs`). Say so, and suggest spec-setup.

The context rules are in references/context-template.md inside the installed `spec-setup` skill
folder. Read it before writing a rule.

## Step 1: Find the fix

| You are given | Do this |
|---|---|
| A commit sha | Use it. |
| A PR | `gh pr view <n> --json mergeCommit,commits --jq '{merge: .mergeCommit.oid, commits: [.commits[].oid]}'`. Use the squash or merge commit, else the PR's commits. |
| A ticket key | `git log --all --oneline --grep=<key>`. Use the tracker only to read the ticket. |
| A description | Ask for the fix commit, PR or ticket. |

Show the fix commit(s) you found and ask "Trace these?" before going on.

No fix yet? Say: "spec-escapes needs the commit that fixed it. Fix it first (spec-investigate can
help), then run this again." Stop.

## Step 2: Trace

Run `spec-driven-dev escapes <shas> --json` (or `npx -y @benjaminthomas/spec-driven-dev escapes
<shas> --json`). It blames the lines each fix changed and lists the commits that introduced them,
with the spec each one shipped in.

Show a short table: introducing commit, date, subject, lines (adjacent), spec (how matched).
`subject` and `reviewed-range` matches are weaker evidence than `named`, so confirm them.

- Ignore commits that only touched tests, docs or formatting, unless nothing else is left.
- `adjacent` lines come from pure insertions, so they are weaker evidence.
- Say that blame finds candidates, not proof. Moved or refactored code can point at the wrong
  commit.

Ask the user to confirm which commit(s) introduced the bug, or to say none of them did. Go on with
the confirmed ones.

## Step 3: Was it caught before it shipped?

For each confirmed commit that has a spec, check whether the fix belongs to that spec's own work.
It does if any of these holds:

- The fix's sha or subject is named as a fix in that spec's `review.md`, `verification-report.md` or `log.md`.
- The fix lies inside the spec's own reviewed or verified range.
- The spec's `log.md` or `README.md` shows the fix landed before the spec shipped (released, merged,
  or `Stage: shipped/released` set after the fix). Git can confirm it: `git merge-base --is-ancestor <fix> <release tag or merge commit>`
  succeeds when the fix is already in that release.

If so, say: "Caught by <stage> (<source>) before it shipped: not an escape." Record nothing and stop for
that commit. Unsure whether the fix came before or after the feature shipped? Ask the user.

## Step 4: Name the stage

**Quick-lane specs** (no `tasks/` folder): read `requirements.md`'s **Files** and **Test** lines instead of `tasks/*.md`; the `tests` stage then means the **Test** line did not cover the failing case.

For each confirmed commit that has a spec, read only that spec's `requirements.md`, the
`tasks/*.md` files whose **Files** list the changed files, `verification-report.md`, `review.md`,
and the last ~30 lines of `log.md`. Pick the first stage that fits, in this order:

| Stage | When |
|---|---|
| `spec` | No requirement or task asked for the behaviour that broke, or one asked for the wrong behaviour. |
| `tests` | A task asked for it, but its **Tests** didn't cover the failing case. |
| `verify` | A criterion covered it, but verify passed it without the failing input, or it was SKIPPED. |
| `review` | `review.md` covered the file and didn't flag the problem, or a finding about it was accepted, dismissed or left open. |
| `unknown` | The saved files can't tell (a report is missing, or the case is ambiguous). |
| `outside-pipeline` | The confirmed commit has no spec. |

Each verdict quotes its evidence: `path:line` in the spec, the criterion row, the finding number.

Never guess to fill a gap. A missing report means `unknown` for that stage, said plainly. Show the
verdict and let the user correct it.

## Step 5: Propose one rule

Write one concrete line that would have caught this kind of bug at that stage, phrased as a project
pitfall. For example: "Rounding money values: test x.xx5 boundaries (2026-11-30, escape abc1234)".

- **Where:** the `## Pitfalls` section of the matching `{specs_dir}/context/<area>.md`. The area is
  the one that holds the changed files, per the Areas table in `CONTEXT.md`.
- **How:** add it at the end of the section, dated, sourced exactly `(<YYYY-MM-DD>, escape <fix short sha>)`. Keep the
  context-template rules: size limits, no personal data, ask before writing sensitive business
  details.
- Show the exact line and the file. Write it only after a yes.
- No `CONTEXT.md`? Say the rule can't be saved yet: run spec-setup to create it. Don't ask to save
  it anyway. Record the rule field as `not saved: no CONTEXT.md`.
- `outside-pipeline`? The rule is about the gap itself (for example "changes in <area> go through a
  spec"). It targets the area of the fixed files, per the Areas table in `CONTEXT.md`. Still only on a yes.

## Step 6: Record

Always, once the verdicts are confirmed (the rule may be declined). Use
`references/escape-template.md`.

1. Append an entry to `{specs_dir}/{feature}/escapes.md`. Create it with the heading
   `# Escapes: {feature}` the first time.
2. Append one line to that spec's `log.md`:
   `- <YYYY-MM-DD> spec-escapes · Escape <fix short>: stage <stage>, introduced in <commit short>; rule <saved|declined|not saved: no CONTEXT.md>`
3. Append one row to `{specs_dir}/context/escapes.md`. Create it with the index header from the
   template the first time.

Outside the pipeline: write the index row only.

Never edit earlier entries, rows, or any other spec file. Don't commit (spec-checkpoint does).

## Report mode

When the user says "spec-escapes report", read `{specs_dir}/context/escapes.md`. Show counts per
stage, counts per spec, and the 5 most recent rows, one short table each, plus one line on which
stage misses most. No index? Say "No escapes recorded yet."

## Boundaries

- Writes only: `escapes.md` in the spec folder, one `log.md` line, one index row, and the rule line
  after a yes.
- Never edits code, reports, reviews or other spec files.
- Never commits, pushes, or posts to a PR, issue, chat or tracker.
- Never names people.
