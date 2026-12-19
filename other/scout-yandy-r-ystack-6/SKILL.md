---
name: scout
description: Scouts a repository for missing features, enhancements, and needed updates
  (outdated dependencies, deprecations, gaps), then files or updates tracker issues
  in Linear, Jira, GitHub, Forgejo, or GitLab. Read-only toward the code. Use when
  finding improvement opportunities for a project.
argument-hint: '[area or goal] [--tracker=NAME] [--path DIR] [--since REF] [--focus
  CATS] [--min-severity L] [--min-confidence L] [--max-issues N] [--dry-run] [--publish]
  [--run-checks]'
---

# Scout — Feature and Enhancement Finder

Survey the repository for work worth doing next: features the project promises but
lacks, enhancements that would clearly pay off, and updates it needs (dependencies,
deprecated APIs, runtimes). File them in the tracker the owner uses. Scout reads code;
it never changes it. The only writes are issues, comments, and one provenance label.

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

| Field            | Value                                                                                     |
| ---------------- | ----------------------------------------------------------------------------------------- |
| Lens             | `scout`                                                                                   |
| Lens reference   | `~/.local/share/ycc/muse/ycc/skills/scout/references/opportunity-lenses.md`                     |
| Scanner agent    | `ycc/codebase-advisor` (read-only, has web search); else the closest read-only researcher |
| Verifier agent   | `ycc/code-reviewer` (read-only)                                                           |
| Issue template   | `~/.local/share/ycc/muse/ycc/skills/scout/templates/enhancement-issue.md`                       |
| Provenance label | `ycc-scout`                                                                               |
| Type label       | `enhancement` (or `type:feature`, `dependencies`), only when it exists                    |
| Jira issue type  | `Story`, else `Task`                                                                      |

## Scout-specific rules

- **Severity means value.** Map the finding's value and urgency onto `severity`:
  `critical` for a blocking update (end-of-life runtime, a dependency that no longer
  installs), `high` for clear user value or a promised but missing feature, `medium`
  for solid improvements, `low` for nice-to-haves. Record `extra.kind`
  (`feature`, `enhancement`, `update`, `deprecation`, `docs`, `dx`), `extra.effort`
  (`S`, `M`, `L`), and `extra.value` (one sentence).
- **Grounded, not invented.** Every finding cites evidence in the repository: a README
  or docs promise, a TODO or FIXME, an issue-shaped comment, a half-built code path, an
  inconsistency with sibling features, or a manifest version. Ideas with no anchor in
  the repository are not filed.
- **Check the tracker for intent.** Before verification, search the tracker's open and
  closed issues for each candidate's topic. An existing issue, plan, or roadmap item
  for it means `unchanged` or `declined`, never a new issue.
- **Dependency pre-pass.** The parent (not a scanner) runs the read-only dependency
  checks from the lens reference and passes the results to scanners. Never install,
  update, or regenerate lockfiles.
- **Bugs and security go elsewhere.** List them under **Out of lens** in the summary
  with `/ycc:hound` or `/ycc:warden`. A dependency update driven by a known
  vulnerability belongs to warden.

## Important rules

- Read-only toward the repository; see finding-hunt.md > Read-only contract.
- Never file without the plan shown first and the confirmation (or `--publish`).
- Never recreate a declined issue; never close, reopen, or delete issues.
- Subagents never touch the tracker and never ask the user.
