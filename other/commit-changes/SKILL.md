---
name: commit-changes
description: Commit my WIP or a requested subset of current changes in separate commits by purpose, leaving existing history untouched, or regroup messy commits already on the branch (even pushed ones) into clean ones when asked to tidy, squash, or reorganize them.
argument-hint: "[base-branch | --base <branch>] [--cwd <path>]"
---

## Context

Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`

Uncommitted changes: !`git status --short 2>/dev/null || echo "(not a git repository)"`

Uncommitted diff stat: !`git diff --stat HEAD 2>/dev/null || echo "(none or not a git repository)"`

Recent commit subjects (style reference): !`git log --pretty=%s -12 2>/dev/null || echo "(none)"`

## Instructions

**The one rule: each commit is one purpose and holds exactly the paths you planned for it.** Open [examples/grouped.md](examples/grouped.md) before grouping, and check the plan against [examples/rejected.md](examples/rejected.md).

Commit only the work this request authorizes, in this repository. A commit request grants no push, PR, merge, or release.

### Process

1. **Settle which ask this is.** `--cwd <path>` in `$ARGUMENTS` names the repository or worktree to act in: rerun the Context probes there with `git -C <path>` and run every git command there.
   - Commit the current changes: the default, and the only meaning of a call from another skill. Continue without pausing for confirmation.
   - Rewrite existing commits: only when the user explicitly asks to tidy, squash, or reorganize commits already on the branch. Follow [references/rewrite-history.md](references/rewrite-history.md) instead, which prints a plan, asks before any reset, and keeps a backup.

2. **Capture the scope before changing the index.** Record `start=$(git rev-parse HEAD)`, the staged paths (`git diff --cached --name-only --no-renames`), `git diff --cached`, `git diff`, `git diff HEAD`, and `git status --short -uall`, and read new files directly.
   - Stop when `git ls-files -u` prints anything, because staging would mark that conflict as resolved.
   - On a branch with no commits yet, skip each comparison with HEAD, and use `git read-tree --empty` where a step unstages or starts an index from HEAD.

3. **Decide what is included.** A request to commit the working tree or unrestricted WIP covers every eligible change in that snapshot, including independent work outside the latest task. Leave other owners' work and concurrent edits untouched. Hold a path whose ownership is uncertain or whose edits cannot be separated and, when committing whole files, one whose working copy would discard staged work. Commit the other groups anyway, and report what you held.

4. **Map every included change to exactly one planned commit.**
   - Assign each file to its primary purpose rather than splitting it, and pair a test with the behavior it covers.
   - Put configuration, dependency bumps, renames, types, schemas, and generated definitions first, and documentation last.
   - Write conventional commit messages in the repository's style (scope, casing, body wrap, sign-off).

5. **Choose one staging method** for the whole run.

   | Request and index | Method |
   |---|---|
   | Staged changes only | Temporary index |
   | Whole files, and an excluded path is staged | Leave it staged and use Path-limited commit |
   | Whole files, and nothing is staged | Explicit paths |
   | Whole files, and every staged change belongs to the plan | Record `git diff --cached --name-only --no-renames`, run `git restore --staged :/`, then use Explicit paths; otherwise the first commit takes everything already staged |

6. **Commit the groups in order.** For each one:
   - Recheck for concurrent edits before each write, and keep them out of the plan.
   - Commit by the chosen method, adding `-S` unless `git config commit.gpgsign` is true.
   - Prove the signature before continuing: `test "$(git cat-file commit HEAD | grep -c '^gpgsig')" = 1 || exit 1`.
   - Compare `git show --format= --name-only --no-renames HEAD` and its patch with the plan.

7. **Reconcile** the commits with the whole authorized snapshot. Show `git log --oneline <start>..HEAD` and a `git status` that is clean or holds only exclusions and later edits, with their staging preserved.

### Staging methods

Set `GIT_LITERAL_PATHSPECS=1` on every command that takes file names, so that brackets or wildcards in a name cannot stage a neighbor. Git's own `:/` pathspec works only without it.

**Explicit paths.** Run `git add -- <files>` (`git add -f <file>` only for a recorded path that git ignores), never `git add -A` or `git add .`. Compare `git diff --cached --name-only --no-renames` with the group's list, using a `diff` that exits nonzero on a mismatch, then run `git commit`. For a long group, write its paths to a scratchpad file, one per line:

```bash
GIT_LITERAL_PATHSPECS=1 git add --pathspec-from-file=<file> && diff <(git -c core.quotePath=false diff --cached --name-only --no-renames | sort) <(sort <file>) && git commit -F <message file>
```

Never hold a path list in a shell variable or define a helper function, because zsh does not split an unquoted variable and an alias can shadow the function's name.

**Path-limited commit.** Run `git add -- <group paths>`, check `git diff --cached --name-only --no-renames -- <group paths>` and `git diff --cached -- <group paths>`, then run `git commit --only -F <message file> -- <group paths>`. A bare `git commit` would take the excluded staged paths too.

**Temporary index.** Never restage working files or use `--only` here, because both commit working-copy content.

1. Start each group's index from HEAD (`GIT_INDEX_FILE`, `git read-tree HEAD`).
2. Copy the group's staged entries with `git ls-files --stage -z -- <group paths>` from the real index into `git update-index -z --index-info` in the temporary one. Remove staged deletions there with `git update-index --force-remove -- <deleted paths>`.
3. Check the temporary cached diff against the plan, commit using that index, and discard it.

### Rules

- Never reset, rebase, or modify an existing commit outside a requested rewrite, and never force-push without the user's explicit permission.
- A signing failure stops the run and is reported. Never bypass it with `--no-gpg-sign` or `commit.gpgsign=false`.
- When a pre-commit hook fails, fix the cause and commit again. Never use `--no-verify`.
- A plan written as a command block includes each group's path comparison, commit, and signature check, then the final reconciliation.
- Leave no trace of tooling in a commit message: no `Co-Authored-By` trailer naming a coding tool, no generated-by line, no session link.
