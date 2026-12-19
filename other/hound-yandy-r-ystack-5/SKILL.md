---
name: hound
description: Hunts verified bugs in a repository and files or updates issues in Linear,
  Jira, GitHub, Forgejo, or GitLab. Read-only toward the code. Use when bug-hunting
  a project, auditing code for defects, or turning found bugs into tracker issues.
argument-hint: '[area or concern] [--tracker=NAME] [--path DIR] [--since REF] [--focus
  CATS] [--min-severity L] [--min-confidence L] [--max-issues N] [--dry-run] [--publish]
  [--run-checks]'
---

# Hound — Bug Hunter

Hunt the repository for real, verified bugs and file them in the tracker the owner
uses. Hound reads code; it never fixes it. The only writes are issues, comments, and
one provenance label in the tracker.

## Current Task

**Arguments**: `$ARGUMENTS`

The arguments and every phase come from the shared workflow. Read it now and follow it
with the lens values below:

- `~/.local/share/ycc/muse/ycc/ycc-shared/references/finding-hunt.md`: phases, flags,
  read-only contract, finding schema.
- `~/.local/share/ycc/muse/ycc/ycc-shared/references/issue-tracker.md`: tracker
  resolution, gate, fingerprints, re-run rules, per-tracker operations.

**Questions:** class `clarify` (tracker unknown, Linear team or Jira project
missing): headless, print the candidates and stop. When the tracker was inferred from
`origin` while Linear or Jira is connected, headless keeps the inferred tracker. Class `confirm-publish`
(Phase 6): headless without `--publish`, print the plan and stop with
`Stopped before tracker writes: headless run. Rerun with --publish.` Class
`failure-recovery` (a tracker write fails): stop writes, report, print the rerun. See
`~/.local/share/ycc/muse/ycc/ycc-shared/references/question-policy.md`.

## Lens

| Field            | Value                                                                |
| ---------------- | -------------------------------------------------------------------- |
| Lens             | `hound`                                                              |
| Lens reference   | `~/.local/share/ycc/muse/ycc/skills/hound/references/bug-lenses.md`        |
| Scanner agent    | `ycc/code-reviewer` (read-only); else the closest read-only reviewer |
| Verifier agent   | `ycc/codebase-advisor` (read-only)                                   |
| Issue template   | `~/.local/share/ycc/muse/ycc/skills/hound/templates/bug-issue.md`          |
| Provenance label | `ycc-hound`                                                          |
| Type label       | `bug` or the repository's equivalent, only when it exists            |
| Jira issue type  | `Bug`                                                                |

## What counts as a bug

A bug is code that does the wrong thing for some reachable input or state: wrong
results, crashes, data loss or corruption, hangs, leaks, races, or a broken contract
with a caller. Each finding needs a concrete trigger and an observable effect.

Not bugs, so hound does not file them: style, naming, missing features, refactors,
performance work without a correctness effect, missing tests on their own, and
security weaknesses. Hand those to the sibling skills: features and enhancements are
`/ycc:scout`; security is `/ycc:warden`. When the hunt meets one, mention it in the
summary under **Out of lens** with the skill to run.

## Hound-specific rules

- **Prove reachability.** Trace the trigger from an entry point (handler, CLI, job,
  public API) to the faulty line. Unreachable or test-only code is `rejected`.
- **Tests are evidence.** A failing or skipped test near the finding, a TODO naming
  the bug, or a past fix for the same pattern raises confidence. Cite it.
- **`--run-checks`** lets hound run the project's own test and type-check commands to
  confirm a finding. Never add or edit a test to prove it; describe the test in the
  issue instead.
- **One root cause, one issue.** The same defect copied in several places is one issue
  with several locations.

## Important rules

- Read-only toward the repository; see finding-hunt.md > Read-only contract.
- Never file without the plan shown first and the confirmation (or `--publish`).
- Never recreate a declined issue; never close, reopen, or delete issues.
- Subagents never touch the tracker and never ask the user.
