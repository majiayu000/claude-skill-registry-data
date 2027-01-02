---
description: Use to take a phel-pdo GitHub issue through branch, tests, PR, CI and merge.
argument-hint: "[issue-number]"
disable-model-invocation: true
---

# GitHub issue

1. `gh issue view <n> --comments`. Read the body and every comment; a later comment wins over the body.
2. Assign it: `gh issue edit <n> --add-assignee @me`.
3. Branch from a fresh `main` (`git switch main && git pull --ff-only`): `<prefix><n>-<slug>`, with `fix/` for `bug`, `docs/` for `documentation`, else `feat/`.
4. Plan: the file (`src/pdo.phel` or `src/pdo/statement.phel`), the `deftest` that covers it, and whether the `README.md` API tables change.
5. Write the failing test, then the code.
6. Run `composer format`, `composer lint` and `composer test`. Update `CHANGELOG.md`.
7. Commit with `Related to #<n>` in the body.
8. Read the whole diff again against `.agnostic-ai/rules/` and remove what the issue does not need.
9. Open the PR with the `pr` skill, then `gh pr checks <pr> --watch`. Fix red checks on the branch.
10. With every check green: `gh pr merge <pr> --squash --admin --delete-branch`, then `git switch main && git pull --ff-only`.
