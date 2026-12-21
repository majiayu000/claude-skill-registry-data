---
name: pr
description: Writes the title and description of a pull request for this branch from what it really adds to the default branch, ready to paste. Never pushes or opens it.
disable-model-invocation: true
argument-hint: "[who will read it, or what to stress]"
allowed-tools: Bash(node "${CLAUDE_PLUGIN_ROOT}/scripts/branch-state.mjs")
---

Write the pull request for this branch. Note from the owner: $ARGUMENTS

You only write text. Never push, create or edit the pull request, merge or commit.

1. **Look:** `git fetch origin --prune` if there is a remote (say if it fails), then
   `node "${CLAUDE_PLUGIN_ROOT}/scripts/branch-state.mjs"`.
   - On the default branch, no `base`, or no `commits`: say there is nothing to describe, and why, and stop.
   - Uncommitted files are **not** part of it: name them and offer `/catkit:commit` first.
2. **Read** the commit messages in `commits` and the diff `git diff <base>...HEAD`. The description follows the diff; where a
   commit message claims something the diff does not show, leave it out and say so.
   - `commits` holds only what the default branch does not have, so work merged earlier from this branch is not repeated.
     This relies on merge commits: after a squash merge, check for repeated work and tell the owner.
3. **Write** for someone who did not see the chat. Title: `type(scope): title` in the project's rules, covering the whole
   branch (check it with `scripts/git-rules.mjs --title` if the project has it). Description, short and in plain words:
   - **Why** and **What changes**, grouped by effect, not one line per commit.
   - **Tests:** only checks you saw run now or that a commit message reports (say which); never invent a result.
   - **Risk and follow-up,** including what is not verified and any step needed after merging.

   Follow a pull request template if the project has one. No attribution lines, no secrets or private details, and neutral
   wording for an unfixed security problem.
4. **Pushed before?** If `unpushed` has commits and `upstream` exists, add a short **New since the last push** list outside
   the description, for a comment on a pull request that is already open. You cannot tell from Git whether one is open; say
   so rather than guess. If `upstream` is empty, the branch still needs publishing.
5. **Save** it to `.catkit/pr/description.md` (ignored by Git) and show the title and the description each in its own code
   block, ready to paste. End with the owner's steps: push, open or update the pull request, wait for checks, merge.
