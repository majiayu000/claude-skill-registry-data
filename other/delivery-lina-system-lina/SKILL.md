---
name: delivery
description: "Take an issue to a merged pull request under LINA's required checks and merge queue."
---

# Delivery

The command path from an issue to a merged pull request in a `lina-system` repository. The full
rules live in [docs/development/delivery.md](../../../docs/development/delivery.md); this skill does not restate them.

## When to use

Before you start an issue, open a pull request, or merge one in this repository.

## Procedure

1. Check the issue is open and unblocked:
   `gh issue view <n> --json body,labels,milestone,state`
2. Branch from the latest `dev`:
   `git switch -c <type>/<n>-<slug> origin/dev`
3. If the change is user-visible, add `changelog.d/<n>.md` (a heading `### Added`, `### Changed`,
   `### Fixed`, or `### Removed`, an empty line, and one bullet ending `(lina#<n>)`). Never edit
   `CHANGELOG.md` directly. Otherwise add the `no-changelog` label on the pull request.
4. Open one pull request into `dev` with `Closes #<n>`, checked `## Done when`, and real
   `## Verification` output (see
   [manual and skipped check examples](../../../docs/development/delivery.md#verification)):
   `gh pr create --base dev --title "<type>(<scope>): <what>" --body-file <file>`
5. Wait for all required checks on the head commit:
   `gh pr checks <pr> --required --watch`
6. On any P0 or P1 review finding, fix it on the branch and push; the new head gets its own review.
7. Merge only when required checks and `dev` CI are green:
   `gh pr merge <pr> --merge` (into the merge queue, never `--admin`).
