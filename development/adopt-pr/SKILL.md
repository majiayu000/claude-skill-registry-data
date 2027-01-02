---
name: adopt-pr
description: Take over another author's pull request as a maintainer, fixing and simplifying it on its own branch (or superseding it when it cannot be saved), then hand it to approval and merge, when asked to fix, optimize, or finish a contributor's PR instead of waiting for them.
argument-hint: "<pr-number-or-url> [--ship] [--supersede] [--admin]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
My login: !`gh api user --jq .login 2>/dev/null || echo "unknown"`
Worktrees: !`out=$(git worktree list 2>/dev/null | head -5); echo "${out:-(none)}"`

## Instructions

**The one rule: the contributor's work lands, improved, under their name, and nothing is pushed to their branch before the user has seen the change or told you to ship it.** Open [examples/adopt.md](examples/adopt.md) before reporting, and check the report against [examples/rejected.md](examples/rejected.md).

### Process

1. **Parse `$ARGUMENTS`.** `--ship`, or an ask that says to ship, means push, approve, and merge without stopping; otherwise the run stops at step 6. `--supersede` forces a replacement PR. Merge flags such as `--admin` pass through to the merge.

2. **Judge the PR first** (`verify-pr` when installed). A close or redirect verdict ends the run with that verdict and a drafted closing reply (`draft-reply` when installed). Otherwise its Blocking and fold-in findings are the work list.

3. **Decide amend or supersede, and say why.** Amend when the head can take a push (`isCrossRepository` false, or `maintainerCanModify` true) and the approach holds, because building beside a salvageable PR wastes the contributor's work. Supersede when the approach must be rewritten or the head cannot take a push.

4. **Work in a separate task worktree**, never in the primary checkout.
   - Amend: run `git worktree add --detach .claude/worktrees/adopt-<n> origin/<base>`, then `gh pr checkout <n> --detach` inside it, and confirm that `git rev-parse HEAD` equals the PR's `headRefOid`.
   - Supersede: branch from the fresh base instead, and carry the contributor's commits or a `Co-authored-by:` trailer with their name and email.

5. **Fix every finding, then simplify the PR's own diff** (`refactor-repo` scoped to the changed files when installed). Touch a file outside the PR only for a test the fix needs. Run the repository's checks for the touched packages.

6. **Without `--ship`, stop and report**, leaving the diff uncommitted for the user to review: the decision, each change with its reason, the checks run, and the worktree path.

7. **On `--ship` or the user's go, commit and push.** Commit by purpose (`commit-changes` when installed) on top of the contributor's commits. Never force-push or rewrite them.
   - Amend: push explicitly to the PR's head ref (`git push https://github.com/<headRepositoryOwner>/<headRepository>.git HEAD:<headRefName>`, the three values from `gh pr view <n> --json headRepositoryOwner,headRepository,headRefName`), and confirm that the PR's `headRefOid` moved to your commit.
   - Supersede: open the new PR, and close the original with thanks and a pointer to the new one (`draft-reply` when installed).

8. **Hand off.** Approve (`approve-pr` when installed; a superseding PR is your own, so another maintainer approves it), then merge (`ship-pr` when installed) with the passed-through flags. The merge step removes the worktree.
