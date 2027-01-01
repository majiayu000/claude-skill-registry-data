---
name: bug-hunt
description: Hunt one package for unknown bugs — a capped fleet reads every line twice, separate agents prove or reject each claim with a failing test, and the answer is a report of proven bugs plus the leads and files nobody checked. Arguments are a package, and optionally `--path` and `--agents`.
disable-model-invocation: true
---

# Bug hunt

A session that builds or fixes reads around its task. A hunt reads everything, with one question: which input makes this line wrong? **A bug is a test that fails on the unchanged source.** Anything short of that is a lead, and is reported as one.

**The agent cap is 20**, readers and provers together, and `--agents N` is how the owner changes it. This skill is the owner's request for that fleet: it overrides the usual limit of a few agents, and nothing else does. Every agent runs on Opus; the default subagent model is for mechanical work.

## 1. Plan the run

```sh
bun .claude/skills/bug-hunt/plan.mjs <package> [--path <dir|file|file:from-to>]... [--agents N]
```

It adds a worktree at HEAD, so the hunt reads one commit while other sessions edit this tree, installs it, splits the source and prints the workflow's `args`.

- **Over the cap**, it changes nothing and prints the package's sizes by path. Pick what takes caller input, decides access or holds state across calls, pass it as `--path`, and name what you left out in the report.
- **With no package named**, recommend one and stop: many dependents, many recent commits, no recent hunt under `.cache/bug-hunt/`.
- **Uncommitted changes in the package** are not hunted. The script says so; pass it on.

## 2. Run it

Call Workflow with `scriptPath` set to the absolute path of `.claude/skills/bug-hunt/hunt.workflow.js` and `args` set to the printed JSON object. It runs in the background. Leave the worktree alone until it returns. If it dies, resume it with `resumeFromRunId`, so agents that finished are not paid for twice.

It returns `confirmed`, `duplicates`, `rejected`, `leads` and `unread`. Save the result as `found.json` in the run directory first.

## 3. Check the provers

A prover can be wrong too, so none of its verdicts reaches the report unread:

1. **Run every confirmed test yourself**, in the worktree. It counts when it fails on the assertion the claim names, and its control passes. An import error or a timeout is a lead.
2. **Read each claim against `ISSUES.md`, `DECISIONS.md` and the realm's hazard skill** (`fli find '<identifier>'`). Behavior a ruling settled is not a bug.
3. **Merge claims with one cause.** Two tests one fix turns green are one bug.
4. **Grade severity.** High: ordinary input gives a wrong result silently, loses data, crosses an access boundary or never finishes. Medium: a crash on ordinary input, or a wrong result on unusual input. Low: the rest. Between two, take the lower.

## 4. Report

Copy the tests to `tests/` in the run directory, then write two files beside them:

- **`report.md`** — the commit, the counts, a table worst first, then per bug: where, input, expected, actual, its test, and the likely fix. A **Not covered** section lists every unread file, every reader that died and what `--path` left out.
- **`leads.md`** — the claims nobody proved, by file, most certain first.

In chat give the counts, each High bug in a plain sentence, what was not covered, and the report's path. Then ask whether to fix them. The hunt itself changes no source and files nothing.

## 5. Fix, once the owner says so

- **One implementer, in the hunt's worktree, on a branch**, working by cause rather than by row.
- **A suggested fix is a lead as well.** Look for the valid input it breaks, and for the sibling case it misses. In one Mesa hunt 3 of 49 supplied fixes caused a new fault.
- **Move each test into the package's own suite**, under a name that says the behavior. It is red without the fix and green with it.
- Then the package's `test` script, the suites of the packages that depend on it, and `fli done`.
- **File by cause** with `fli file`, and `fli close` what is fixed. A confirmed bug left unfixed gets its own open row; the leads get one row between them that names `leads.md`.
- Commit and merge when asked. Remove the worktree after the merge, or when the owner declines the fixes.
