---
name: sweep-bugs
description: >
  Run a general bug sweep across AFD. Rotate through risky source areas and file
  bugs with failing tests. Use for proactive bug hunts. Use review-code for a diff.
argument-hint: "[check | history] [budget:<n>]"
---

# Sweep bugs

Find and file reproducible correctness bugs on current `main`. Leave fixes to the
issues unless the user also asked for fixes. For refactoring use
[sweep-bloat](../sweep-bloat/SKILL.md).

## Pick the next areas

Use [start-session](../start-session/SKILL.md) and the repository's Node version.
Run from the AFD root. Choose **one** command per invocation. The default reserves
up to three distinct areas. Pass a positive `budget:<n>` as `--budget <n>`.

```bash
sweep=.claude/skills/sweep-bugs/scripts/sweep-bugs.mjs
node "$sweep" check --budget 3   # preview only, then stop
node "$sweep" history            # read the ledger only, then stop
node "$sweep" claim --budget 3   # default, continue below
```

The [helper](scripts/sweep-bugs.mjs) uses the [sweep settings](../../../botcore.toml)
and ranks tracked source by recent [fix history](https://researchportal.hkust.edu.hk/en/publications/predicting-faults-from-cached-history-2/),
commit count, [churn relative to size](https://www.microsoft.com/en-us/research/publication/use-of-relative-code-churn-measures-to-predict-system-defect-density/)
and paths suggesting higher impact, such as storage, recovery and dispatch.
Frequently edited budgets, help and fixtures get less weight. Scores guide inspection.
Even quiet areas enter the rotation. Include the maintained FAST Element runtime
despite its exemption from the size sweep.

- A cycle visits each package once, including `packages/cpp` and a catch-all
  `.` for root tooling. Each visit starts at one file. Later cycles prefer unseen
  files, then the least recently checked. A visit does **not** certify a package.
- The ledger lives in `sweep-bugs.sqlite` under `git rev-parse --git-common-dir`.
  Linked worktrees share it. Independent clones have separate rotations.
- Skip files touched by open PRs. If `pullRequestsKnown` is false, the preview is
  provisional and claiming stops. When only reserved or blocked areas remain, report
  them and stop. They still count toward this cycle. Reservations expire in two hours.

Record each area as you finish it. If a fetch advances `origin/main`, record
completed work before changing HEAD. Save your repro outside the tree, release
unfinished IDs, sync to main and claim only the remaining budget. Recheck the
new targets and restore the test only for a matching target.

## Inspect each target

1. Trace a supported input from a real caller through the target and its tests.
   Name the expected behavior and its source (spec, public contract, or caller).
   Look for a consequence a user can observe. A suspicious line alone earns no issue.
2. Probe the most consequential edge. For a stateful path try a short
   [sequence of operations](https://hypothesis.readthedocs.io/en/latest/stateful.html)
   against a simple model, such as retry after a partial write. For a shared
   contract compare the same vector across ports and use `spec/` to settle disagreements.
3. Search open **and closed** issues and open PRs by symbol, error and symptom.
   Reuse a matching issue. For a regression after a closed fix, reproduce on current
   main and link the earlier issue. Group symptoms with one root cause.
4. Follow [what to test](../../../CONTRIBUTING.md#what-to-test). Reduce the failure to
   one runnable regression at the lowest useful layer. Pin inputs, time and ordering
   so [reruns are independent](https://testing.googleblog.com/2021/03/test-flakiness-one-of-main-challenges.html).
   Run a nearby valid input as a passing control, then isolate the failing case so
   an unrelated failure cannot supply its diagnostic. A flaky
   result, broken harness, unsupported input or unclear expectation stays unconfirmed.

## File a proven bug

Use a focused test file inside the repository, small enough to attach in full.
Keep all new fixtures and helpers in that file. Leave the rest of the tree clean.
Run `file` first without `--submit`. It previews the exact issue, including the
regression, base, failure output and acceptance criteria, through AFD's
[existing verifier](../sweep-bloat/scripts/defect-sweep.mjs). Substitute the real
[triage labels](../triage-issues/SKILL.md), repository-relative path and test command.

```bash
node "$sweep" file --id "<reservation id>" \
  --title "<observable failure>" \
  --summary "<caller, minimal input, expected behavior and source, actual result, impact>" \
  --labels "status:planned,execution:bounded,type:bug,area:<area>" \
  --test-file "<path>" --test-name "<case>" --expect-output "<distinctive assertion>" \
  -- <test command including the file>
```

Inspect the preview for unrelated output, private paths and secrets. For sensitive
findings follow [SECURITY.md](../../../SECURITY.md) privately. Recheck duplicates
before submission and after an uncertain response. If the read fails, resolve it
before filing.

- In an interactive sweep repeat the command with `--submit` **before** `--`.
  The verifier requires two runs failing for the stated reason before filing.
  Confirm the returned issue URL. Factory agents use only the verified preview and
  rerun the preview independently before gateway `issue-create` with a stable
  `dedupe_key` on an authorized route.
- A fix must retain the regression, demonstrate the original failure and pass the
  same test with the same expectation plus the affected suite. Use
  [prepare-pr](../prepare-pr/SKILL.md) and `Found-by: sweep <class> #<issue>` for a fix.
- Once the issue contains the full repro, remove only temporary test edits you
  authored. Keep evidence for an interrupted filing. Never leave a red test on main.

## Record the inspection

For each ID, record what was checked and the observed result. Give comma-separated
issue numbers for `filed` or `duplicate`. Omit `--issues` for `clean` or
`unconfirmed`. A completed inspection with no proven bug counts. If setup,
interruption or a failed filing prevented completion, release the ID instead.

```bash
node "$sweep" record --id "<id>" --result filed --issues 123 --evidence "<path exercised and test>"
node "$sweep" release --id "<unfinished id>"
```

Report the cycle, checked areas out of total, paths inspected, linked issues,
unconfirmed findings and any blocked or released work. Stop at the budget.
