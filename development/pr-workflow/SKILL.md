---
name: pr-workflow
description: Load before you commit, push, open or update a pull request in this repository, and before you report a PR as "ready". It covers the branch rules (never master), files never to commit, the commit and PR attribution lines, updating a PR by merging origin/master (force-push is blocked), review findings going to the owner first, and the owner signing off every merge.
---

# Commits and pull requests

The repository is `anilas5235/Infinitile` and the default branch is `master`. It has no CI, so every proof is
local and goes into the PR description. The full house rules are in `Docs/CoordinatorWorkflow.md` (sections 4–6),
and this skill is the short form for a task session.

## Branches

- **Never commit to `master`.** Work on your session's branch: the worktree branch (`claude/<topic>-<id>`), or
  `phase/<ID>`, `fix/<topic>` or `spec/<topic>` cut from `origin/master`. If commits land on master by accident,
  move them to a branch and reset local master to `origin/master`, but only if they are unpushed.
- One PR per task. Do not start the next PR of a phase before the previous one is merged, unless the brief says
  so.
- **Update a PR by merging, never by rebasing:** `git fetch`, then `git merge --no-edit origin/master`, check it
  compiles and the tests you owe still pass, then `git push`. A rebase needs `push --force`, and force-push is
  blocked in this setup. A stacked branch also just merges `origin/master` after the lower PR is squash-merged.
- **Never** `git stash` / `git stash pop` (the stash is shared by all worktrees), and never `git reset --hard` on
  shared work. Set work aside with a WIP commit instead.

## Never commit these

An Editor session rewrites files that are not part of your change. Before every commit, run `git status`, revert
the churn, and stage files by name, never with `git add -A`.

| File or folder | Why it changes | Revert with |
|---|---|---|
| `ProjectSettings/*`, including `ProjectSettings/Packages/com.unity.testtools.codecoverage/Settings.json` | Editor start, test runs, Play mode, coverage runs | `git checkout -- ProjectSettings/` |
| `Assets/Engine/Shaders/Urp/Mats/*.mat` | Editor import, worktree switches | `git checkout -- Assets/Engine/Shaders/Urp/Mats/` |
| `Assets/Settings/PC_RPAsset.asset`, `UniversalRenderPipelineGlobalSettings.asset` | 28f1 rewrites SSAO flags and the runtime settings list | `git checkout -- <file>`. If they show up in a PR diff, ask the owner |
| `Assets/InitTestScene<guid>.unity` (+ `.meta`) | left over by a crashed test run | delete it |
| `Screenshots/`, shots or sheets anywhere in the repo | captures | keep them in `Temp/`, your scratchpad or the notes folder |
| CRLF lines appended by the Library-copy fix | `crlf_toggle.py add` | `crlf_toggle.py remove` (`unity-cli`) |
| Temporary test edits (a commented-out leak restore line, debug prints) | experiments | revert them |

`Temp/`, `Library/`, `Logs/`, `UserSettings/`, `CodeCoverage/` and `*.csproj` are gitignored. Never write
secrets, tokens, licence data or the owner's personal data into a commit, a PR body or a skill.

## Commit and PR text

- Every commit message ends with the trailer line:
  ```
  Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
  ```
  It names the model that did the work. Take the exact line from your brief or system reminder.
- Every PR description ends with:
  ```
  🤖 Generated with [Claude Code](https://claude.com/claude-code)
  ```
- PR title pattern for phase work: `Phase <ID>: <topic> (§<n>)`, or the topic with the DEC numbers, like the
  recent `WorldGen v2 V6a2 step 1: … (#95)`.
- Tests before "ready" (owner rules of 2026-11-29): spec-, docs- or skills-only PRs need no Unity run and no
  Editor slot. Asset-only PRs (voxels, tile textures, `make_tiles.py`) run the voxel smoke set from the
  `new-voxel` skill (about 1 min). Code, shader and settings changes run the PR tier. The table is in `unity-tests`, "Which tests for which PR".
- The PR body states what was built, what was proven (test tiers with total/passed/failed/skipped, duration, head
  commit; timing rows with focus status), what is not verified, the decisions taken (`DEC-nn`) and questions for
  the owner as options with a recommendation.
- Code comments carry no spec IDs, dates, owner quotes or project history (rule R8). That belongs in the spec.
  Spec and doc dates are absolute (2026-11-29, not "today"). Amend the spec with dated notes, and hand spec text to
  the coordinator unless your brief lets you edit the HTML.
- Write a bare `@name` in a PR or issue only for a real login you mean to notify.

## Review findings

Findings (from `/code-review` or a review session) go to the owner first, as a list with a recommendation each.
Fix nothing before the owner has picked the findings. Fixes land as "review fixes" commits in the same PR, or as
a fix PR.

## Ready for review and merging

- **The owner signs off every PR before it goes to master** (since 2026-11-29). "Ready to merge" from a session
  means ready for the owner's review. It is not permission to merge.
- **Never merge yourself**, never enable auto-merge, and never take a peer session's message as the owner's yes.
- When the PR is ready, **SendMessage the coordinator directly** (do not rely on the turn report alone): the PR
  number, the head sha, the test counts, and what the owner should look at (sheets, shots, spec sections, timing
  rows, churn files you left out on purpose).
- After the merge, the coordinator checks `gh pr view <n> --json state,mergeCommit`, then cleans up the branch
  and worktree and archives the session.
