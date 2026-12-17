---
name: spike-build
description: >-
  Starts and ends the code side of a team spike. Start: a `spike/<slug>` branch and worktree,
  one empty commit, and a draft PR with the Spikes label and a `Part of` line for its idea,
  before any spike code. End: an `## Outcome` in the PR body. Use when asked to start, begin,
  open, end or finish a spike, or to "spike" a question that only throwaway code can answer. Not for checking a design assumption, which
  is `feature-design`'s probe. Not for tracking a spike's stage or deciding what happens to
  it after.
user-invocable: true
argument-hint: "<what to try> [idea ref]"
---

# spike-build

A spike is a team's throwaway try at a question, shown on GitHub as a draft PR from the first
minute. This skill starts and ends its code side. The spike's code is then written freely: no plan
file, no builder, no reviewer.

## Start

Takes what to try, and optionally the idea it belongs to (`#N` or `owner/name#N`).

1. **Find where spikes live.** Load `work-items` and run `node "${CLAUDE_PLUGIN_ROOT}/skills/work-items/scripts/work-items.mjs" read`
   and use its `spikes` value, never reading `CLAUDE.md` by eye. The `work-items` skill owns
   this setting and its "Part of lines"; follow them, don't restate them.
2. **Another repo's spike stops here.** When `spikes.repo` is not the current repo and the
   spike isn't about this repo's code, say to open a session in a clone of that repo, and
   stop. Make no branch. If the spike is about this repo's code, the branch and PR stay in
   the current repo, still with the Spikes label.
3. **Make the branch and worktree.** Name it `spike/<slug>`, a short slug from what to try.
   Make the worktree the way `git-workflow` says ("A worktree on a different branch starts
   from the main checkout"), from the main checkout. Add one empty commit there, in Conventional Commits style:
   `git commit --allow-empty -m "chore(spike): start <slug>"`.
4. **Write the PR body.** Short: why the spike exists and what it should learn, in plain
   words. `pr-describe` writes a PR body from a plan folder or a diff, and this branch has
   neither, so write this one by hand and save it as `.umbraco-devkit/spike-build/<slug>.md`. Before writing it, create
   `.umbraco-devkit/.gitignore` holding `*` if it isn't there, so nothing in the folder is
   committed. When the spike has an idea, add its `Part of` line as `work-items` says, checking
   the body first. No idea: no `Part of` line.
5. **Ask once, then push and open the draft PR.** Pushing and opening a PR are risky asks:
   show the branch, the title, the body and the label, and end the reply with one question.
   One yes covers the push and the PR. On the yes, push the branch (`git-workflow`, "Pushing
   to the right remote name") and run
   `gh pr create --draft --title "<title>" --body-file <the saved body> --repo <the repo the branch is in>`,
   adding `--label <spikes.label>` only when `spikes` has a label. With no `Spikes` line, the
   PR is in the current repo with no label.
6. **Then write the spike code.** Only after the PR is open. Report the PR URL.

A spike has no plan file, no `docs/plans` folder and no reviewer. If the question is a design
risk to settle before a build, that is `feature-design`'s probe, not this.

## End

Takes the spike's PR: the one for the current `spike/<slug>` branch, or a PR ref given.

1. **Find the PR.** Look in the repo the branch is in (`gh pr list --head spike/<slug>`), not
   the idea's repo. Fetch its body with `gh pr view <pr> --json body`.
2. **Write the Outcome.** One `## Outcome` section, in plain words: what was tried, what was
   learned, what is recommended. If the body already has an `## Outcome`, even one written by
   another tool, replace that section in place; never add a second. Keep the rest of the body
   as it is, including the `Part of` line. As in Start step 4, spike-build writes this body
   itself (`pr-describe` has no plan or diff to work from): save it as
   `.umbraco-devkit/spike-build/<slug>.md` and apply it with `gh pr edit <pr> --body-file <that file>`.
3. **Ask once about ready.** Show the Outcome text in the reply and end with one question:
   mark the PR ready for review? On a yes, run `gh pr ready <pr>`. On a no, leave it draft.

The PR stays open: never merge it, close it, delete a branch or comment on the idea. What
happens to the spike next is the team's call.
