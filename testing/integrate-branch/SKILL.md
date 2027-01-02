---
name: integrate-branch
description: Create a named branch, move unfinished work to a new or existing branch, merge branches locally, sync or reconcile with upstream, or resolve Git conflicts and identify superseded changes.
argument-hint: "[branch-name] [--base <branch>] [--keep-base] [--cwd <path>]"
---

## Context

Worktrees: !`git worktree list --porcelain 2>/dev/null || echo "(none)"`

Local state: !`git status --short --branch --untracked-files=all 2>/dev/null || echo "(not a repository)"`

Default base: !`git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || echo "(unknown)"`

## Instructions

**The one rule: carry only the intended changes across, preserving every owner's staged and unstaged work separately.** Open [examples/integration.md](examples/integration.md) before acting, and check the handoff against [examples/rejected.md](examples/rejected.md).

### Prepare

1. **Settle the request** from `$ARGUMENTS`, including whether the result should be committed or left pending. With `--cwd <path>`, rerun the probes there and anchor every command to that path or to a linked worktree you verified belongs to it.
   - A request to assess a conflict or choose between alternatives: inspect and recommend only.
   - A bare name: create that branch, even on a clean tree. Use the name literally, after checking that `git check-ref-format --branch "$name"` returns the identical string, and stop if it already exists. Use an existing branch only for a requested transfer or integration.
   - Long work: give a time estimate first, run `date` at each step, and report a step that passes twice its estimate.

2. **Record the starting state** of each checkout involved: its owner, branch, `git rev-parse HEAD`, upstream, `git status --porcelain=v2 -z --untracked-files=all --ignored=matching`, `git diff --cached`, and `git diff`.
   - Where paths could collide, list ignored directories down to files.
   - Save a private copy, outside the tree, of the bytes, modes, links, and index entries at risk.
   - When an operation is already in progress, resume it only if it is the requested one.

### Create a branch or move work to one

1. **Choose the base** of a new branch. `--keep-base` means HEAD, and `--base <branch>` means that exact base; reject both together. Otherwise use the default branch at its freshly fetched remote tip, without moving the local base, and report a failed fetch before relying on stale data.

   Relatedness test: inspect `git log --oneline "$base"..HEAD` and its patches. Without a flag, keep HEAD as the base only when the work being carried needs all the commits ahead. Leave unrelated commits behind.

2. **Switch** when all pending work can stay in this checkout. Never stage as part of creation.

   | Situation | New branch | Free local branch |
   |---|---|---|
   | Same tip as HEAD | `git switch -c "$name"` | `git switch --no-guess "$target"` |
   | Different base, clean tracked files, path collisions checked | `git switch --no-overwrite-ignore --no-track -c "$name" "$base"` | `git switch --no-overwrite-ignore --no-guess "$target"` |

   For a selective transfer, an overlap, or a different base with pending tracked edits, follow Moving pending work instead. Either way, finish with Verify and hand off.

### Moving pending work

1. **Export both layers** from the source root into a private absolute scratch directory:

   ```bash
   git diff --cached --binary --full-index --no-renames HEAD -- "$file" > "$tmp/index"
   git diff --binary --full-index --no-renames -- "$file" > "$tmp/work"
   ```

   Pass a group of paths, or both ends of a rename, in one command, so that no patch overwrites another. In a shared file, isolate only the authorized hunks in each layer, and stop if they cannot be separated safely.

2. **Pick the destination checkout**: an authorized existing one, `git worktree add "$out" "$target"` for a free local branch, or `git worktree add --no-track -b "$name" "$out" "$base"` for a new one. If someone else occupies the destination, rehearse detached and report the handoff without changing their files or ref.

3. **On clean destination paths, apply the two layers in order**, after rehearsing them in scratch. Skip an empty patch, here and in step 6.

   ```bash
   git apply --check --index "$tmp/index"
   git apply --index "$tmp/index"
   git apply --check "$tmp/work"
   git apply "$tmp/work"
   ```

4. **On overlapping text, merge the layers in scratch.** These commands build the desired index, replay the destination's unstaged edits on it, then add the source's. Resolve each conflict before using its output.

   ```bash
   git merge-file -p "$destIndex" "$sourceHead" "$sourceIndex" > "$nextIndex"
   git merge-file -p "$nextIndex" "$destIndex" "$destWork" > "$partial"
   git merge-file -p "$partial" "$sourceIndex" "$sourceWork" > "$nextWork"
   ```

   - Generate one patch from the old to the new index and another from the old to the new working copy, using `git diff --no-index --binary` on matching relative paths in sibling scratch directories (exit 1 means differences).
   - Apply the first with `git apply --cached -p2` and the second with `git apply -p2`, running each with `--check` first.
   - For a purely unstaged return, keep the destination index intact and merge the result into its working copy.
   - Stop on an unresolved binary, filter, mode, or path conflict.

5. **Copy selected untracked files without clobbering**, preserving links and modes, and leave excluded and ignored files in place. Stop on a collision or a changed ignore classification.

6. **For a move, remove the source copy last**, after verifying the destination and rechecking the original snapshots. Reverse the working layer, and check that the file now matches the source index:

   ```bash
   git apply -R --check "$tmp/work"
   git apply -R "$tmp/work"
   ```

   Then reverse the index layer, running both checks before either reversal:

   ```bash
   git apply -R --check --cached "$tmp/index"
   git apply -R --check "$tmp/index"
   git apply -R --cached "$tmp/index"
   git apply -R "$tmp/index"
   ```

   With mixed ownership, reverse only separately reviewed patches that preserve all other edits, or leave the original intact and report a copy. Remove an untracked original only when it was explicitly moved and compares equal.

### Sync, merge, or resolve a conflict

1. **Compare the two sides.** Fetch the actual remote, pin both tips, and inspect `git merge-base "$dest" "$src"`, `git log --left-right --cherry-mark --oneline "$dest...$src"`, and each side's diff from the ancestor.
   - Unrelated histories: stop.
   - Source already contained: check the requested behavior before declaring success.
   - Only behind, and a tip update is wanted: run `git merge --ff-only --no-autostash --no-overwrite-ignore "$src"` in a clean authorized destination, and skip to Verify and hand off.
   - Ahead: never push the branch as part of a sync.

2. **Rehearse in a trial worktree** at a fresh path, `git worktree add --detach "$trial" "$dest"`, before touching a busy destination. For the whole branch, run `git -C "$trial" merge --no-ff --no-commit --no-autostash "$src"`, so that even a possible fast-forward pauses. For a subset, apply only the reviewed patches. When a merge is already in progress, work in its checkout without starting another.

3. **Resolve by meaning.** Map the stages in `git ls-files -u` to actual commits, because a rebase reverses their roles.
   - Combine independent requirements. Omit an obsolete edit only with evidence that the replacement covers its behavior.
   - Ask about incompatible product choices, giving the consequences of each.
   - Check cleanly merged files for semantic regressions too.

4. **Return the result.**
   - Pending: check that `git -C "$trial" ls-files -u` prints nothing and `git -C "$trial" diff --quiet` passes, because the export leaves out unstaged corrections. Then export the trial with `git -C "$trial" diff --cached --binary --full-index "$dest" > "$tmp/result"`. In the unchanged destination run `git apply --check "$tmp/result"`, then `git apply "$tmp/result"`, which leaves it unstaged. Use `--index` on both commands only for requested staged output on clean paths. For dirty overlaps, use the layers in Moving pending work.
   - Pending, but the ancestry is required: applied content carries none, so leave the merge pending in its checkout and report the next decision.
   - Committed, only with commit authority: perform the reviewed merge in the authorized clean destination and verify its tree against the trial with `git write-tree`. When `git config --get commit.gpgsign` or repository policy requires signing, use `git commit -S` and confirm that `git cat-file commit HEAD | grep -c '^gpgsig '` prints 1 with `set -o pipefail`.

### Verify and hand off

1. **Verify the destination**: its branch and tip, `git log --oneline "$base"..HEAD`, both diffs and their `--check`, `git ls-files -u`, and excluded paths byte for byte. Run a focused check for each retained behavior.

2. **Clean up the trial** only after the destination matches it. When it is unchanged and exclusively yours, run `git -C "$trial" merge --abort` or reverse its recorded patches, then `git worktree remove "$trial"`. Otherwise keep it and report its path.

3. **Delete a branch only on request**, after rechecking that it is the user's, no checkout holds it, its tip is unchanged, and `git merge-base --is-ancestor "$old" "$dest"` passes. Use `git branch -d -- "$name"` and stop on refusal.

4. **Hand off** the absolute destination checkout, branch, HEAD, and expected staging state. Name which behavior survived, each superseded edit with its evidence, and where every pending change lives.

### Rules

- Leave another owner's checkout and locks and the shared stash alone, and get exclusive access before writing to a checkout someone else uses.
- Recheck tips, worktree owners, index, and file contents immediately before each mutation. On unexpected drift, stop and keep the recovery material.
- Use literal pathspecs for all user filenames.
- Never use blanket staging, restore, clean, destructive reset, forced checkout, or stash pop. When uncertain, keep both copies.
- Committing, pushing, publishing, rewriting history, and deleting branches each need separate authority from the user.
- Stop on a hook or signing failure, and never bypass either.
