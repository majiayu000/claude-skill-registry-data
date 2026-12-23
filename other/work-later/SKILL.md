---
name: work-later
description: Solve an upstream GitHub issue and prepare a merge-ready pull request with both branches in your fork for later submission upstream. Use when the user says "work-later" or "work later" for an issue.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Work later

Keep all new branches, pushes, and PRs in the designated fork. Leave the fork PR open so the same head can later be proposed upstream. This destination and stopping point also apply if another skill is active.

1. Resolve the upstream issue URL, acceptance criteria, and intended upstream target branch. Read relevant issue discussion and contribution rules. Identify the writable fork and verify its relationship to the upstream repository. Reuse the designated fork or create one through GitHub if needed and permitted. Check fork visibility and distinguish the actual remotes by URL before writing.
2. Fetch the upstream target and fork base. Use the matching branch in the fork if it points at the intended upstream base. When the fork branch is absent or has diverged, use a dedicated fork base branch at the upstream SHA, such as `work-later/base-123`. Preserve existing fork work. Create or reuse a dedicated issue head from that base, such as `work-later/issue-123`. Use the repository name as part of the branch name if issue numbers could collide.
3. Implement the issue, run relevant checks, and review the base-to-head diff. Push only the explicit head branch and any dedicated base branch to the verified fork. On a retry, find the existing issue PR in the fork and update the same head if it belongs to this task. Use a lease for an authorized history rewrite.
4. Open the PR against the fork by explicitly selecting the fork repository and its base and head branches. In T3 Code use its PR tool after verifying its thread repository and push destination are the fork. If the thread targets upstream or the destination is ambiguous, use a thread bound to the fork before filing. Elsewhere use the GitHub client with the fork supplied explicitly, for example `gh pr create --repo FORK_OWNER/REPO --base FORK_BASE --head FORK_HEAD`. Confirm the returned PR's base and head repository IDs both match the fork. Reject any tool default that targets upstream.
5. In the body, write `Upstream issue: <full-issue-URL>`. Use this reference and avoid issue-closing keywords in the fork PR body and commits. Record the intended upstream target, fork head owner and branch, exact head SHA, verification results, and any CI differences. Keep upstream issue comments, labels, and state intact.
6. Babysit the fork PR when checks or reviews are pending. Fix real findings. Confirm the latest head is open, review-ready, mergeable, and has satisfied the available gates. Keep auto-merge and merge queues off. Report required upstream checks that the fork could not run and any remaining fork blockers. Never merge the fork PR as part of work-later.

For later promotion, leave the user the fork PR, issue URL, and exact base and head coordinates. When they explicitly ask to submit upstream, refresh the head on the intended upstream base, rerun affected checks, and open a new upstream PR using the existing fork head. Use the repository's issue-closing convention there if appropriate and include the fork PR URL for review context.
