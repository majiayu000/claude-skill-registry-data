---
name: cleaning-up-merged-branches
description: Use right after a PR is merged (gh pr merge succeeded, or the pr-merged-cleanup hook says so), or when asked to free disk space / prune stale worktrees and branches. Removes the merged PR's worktree, local branch and remote branch, then sweeps other already-merged leftovers.
---

# Cleaning up merged branches

Worktrees here carry `node_modules/` and Rust `target/` directories that easily reach several GB each. Once a PR is merged, its worktree and branches are dead weight — remove them.

Trust the **commit**, not the branch name: a name can be reused or come from a fork. Delete a branch only when its tip is exactly the commit GitHub merged.

## 0. Only after GitHub says MERGED

```bash
gh pr view <n> --json state,headRefName,headRefOid,isCrossRepository \
  --jq '"\(.state) \(.isCrossRepository) \(.headRefName) \(.headRefOid)"'
```

Stop and do nothing when:

- the state is not `MERGED` (`gh pr merge --auto` returns before the merge happens);
- `isCrossRepository` is `true` (the branch lives in a fork; a same-named branch here is unrelated);
- the branch is protected: `main` or `release-please--*` (release-please owns those).

## 1. Leave the worktree first

Run everything below from the main checkout (repo root), never from inside the worktree you are deleting:

```bash
cd "$(git rev-parse --path-format=absolute --git-common-dir)/.."
git status --short          # dirty? do not switch; just `git fetch origin main`
git switch main && git pull --ff-only origin main
```

## 2. Remove the worktree

```bash
git worktree list                     # find the path whose [branch] is <headRefName>
du -sh <path>                         # note the size to report it
git worktree remove <path>
```

- Ignored files (`node_modules/`, `target/`) do not block removal.
- If it refuses because of **modified or untracked** files, look at them (`git -C <path> status --short`). Use `--force` only when they are build artefacts or scratch output; if anything looks like unpushed work, ask the user.
- Nested worktrees (e.g. `.worktrees/vitest-bench/.bench-base`) must be removed before their parent.
- Worktrees live in `.worktrees/` (manual) and `.claude/worktrees/agent-*` (Agent isolation) — check both.

## 3. Delete the branches — only if the tip matches

Squash and merge commits make `git branch -d` refuse, so `-D` is needed — which is why the tip check comes first:

```bash
oid=<headRefOid from step 0>
b=<headRefName>
repo=$(gh repo view --json nameWithOwner --jq .nameWithOwner)
[ "$(git rev-parse --verify -q "refs/heads/$b")" = "$oid" ] && git branch -D "$b"
[ "$(gh api "repos/$repo/git/ref/heads/$b" --jq .object.sha 2>/dev/null)" = "$oid" ] \
  && gh api -X DELETE "repos/$repo/git/refs/heads/$b"
git fetch --prune origin
git worktree prune
```

Delete the remote branch through the GitHub API, not `git push origin --delete`: the husky pre-push hook runs the bench on every push (deletions included) and fails when `tsx` is not installed in that checkout. The API call also reads the tip straight from GitHub, so no `git fetch` of the branch is needed first.

A missing ref is fine (already deleted, e.g. by GitHub or another session). A ref that exists but points elsewhere has commits that were never merged: **leave it and report it**.

## 4. Sweep other merged leftovers

Storage matters, so also clean what earlier sessions left behind. For each worktree branch / `origin/*` branch (skipping `main` and `release-please--*`):

```bash
gh pr list --state merged --head <b> --json headRefOid,isCrossRepository \
  --jq '.[] | select(.isCrossRepository | not) | .headRefOid'
```

Treat the branch as merged only if its local or remote tip equals one of the printed OIDs, then apply steps 2–3 to it. Leave open PRs, branches with no PR and branches whose tip moved on alone; list them in the report instead.

## 5. Report

Tell the user, in Japanese, what was removed and roughly how much space was freed (sum of the `du -sh` values), plus anything left because it was unmerged, dirty or had a different tip.
