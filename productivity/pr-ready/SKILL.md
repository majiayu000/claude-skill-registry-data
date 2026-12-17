---
name: pr-ready
description: >-
  Finishes a build's open pull request once you've tested it: archives its plan folder,
  change file or upgrade file in the PR, saves what the plan decided, decides `Closes #N` or
  `Part of #N` for the source issue, rewrites the PR description and marks the PR ready for
  review. One yes covers all of it, and the merge too when you ask for it (`--merge`). Works
  for any build route, including a `quick-fix` PR with no plan, where it only sets `Closes`
  and marks the PR ready. Use when you've tested a PR's work and want it ready to merge. For a
  plan whose PR already merged or was closed, use `plan-archive`.
user-invocable: true
argument-hint: "[--merge] [PR number | feature slug | plan, change or upgrade file, optional]"
---

# pr-ready

The last step before a merge. Nothing runs after the merge, so everything the merge needs is
done here, in the PR: the plan moves to the archive in a commit on its branch, the description is
written with links that point at the archive, and the source issue closes through `Closes #N`
when the PR merges.

## Where this writes

The project's archive folder (`<archive-path>`), set next to the plan-folder path in
`CLAUDE.md`'s "Feature workflow" section (default `docs/archive`, one sub-folder per kind).

- **Owns:** the move, and one `> **Status:**` line at the top of the moved file (a plan
  folder's `README.md`, or the change or upgrade file under its title). That line is the only
  edit this skill makes to it.
- **Writes outside it:** `.claude/memory/` entries and nested `CLAUDE.md` files for what the
  plan decided, link fixes in lasting files, moving a used-up source idea file to
  `<archive-path>/ideas/`, and the change or upgrade file's Follow-ups links.
- **Never writes the PR body.** `pr-describe` does, after the archive commit. This skill only
  marks the PR ready.
- **Never** edits any other file in a plan folder. They record what happened at the time.

## Preflight

1. **Find the PR.**
   ```bash
   gh pr view <argument or current branch> --json number,state,isDraft,baseRefName,headRefName,url,body
   ```
   Open, draft or not: carry on. Merged: nothing is left to finish here. If it built a plan
   folder, change file or upgrade file (a beta or RC upgrade file stays live, as "Finish the PR" says) still
   in its live folder, point at `/plan-archive`, which
   archives it after the merge; otherwise say so and stop. Closed without merging: the plan
   was dropped. That is `plan-archive`'s job, not this skill's; say so and stop.
2. **Check the working tree is clean** and the branch is the PR's, level with its remote (use
   its worktree if it has one). If not, stop and report.
3. **Find what the branch built**, in this order:
   - a plan folder, `<plans-path>/<feature-slug>/` (the branch is named after the slug);
   - a change file, `docs/changes/<slug>.md`;
   - an upgrade file, `docs/upgrades/v<major>.md`;
   - none: a `quick-fix`, or any PR with no file to archive.

   Already in the archive and not in its live folder: the move was done earlier in this PR.
   Skip the status line, the memory and link steps and the move; only redo the issue line
   and the description.
4. **Stop on unfinished work.** A plan's `PLAN.md`, or a change or upgrade file's task list,
   with an unticked task (`- [ ]`): the work isn't built. Name the tasks left and send the user
   to `feature-build`, `change-build` or `major-upgrade`, whichever built it.
5. **Check for unresolved review comments** in the plan folder or file, following
   `markdown-preview`'s "Comments before moving on". Archiving takes it out of the working
   set, so list any still open and ask before going on.
6. **Find the source issue.**
   - Plan folder: `BRIEF.md`'s `Source pitch:` or `Source idea:` line. Run:

     ```bash
     node "${CLAUDE_PLUGIN_ROOT}/skills/work-items/scripts/work-items.mjs" read
     ```

     Take the decision from its `whenFeatureCloses` value, never from reading `CLAUDE.md`
     by eye.
   - Change or upgrade file: the issue its `Source:` line names, if any.
   - No file: the issue the PR body already closes, or the one the user names.
7. **Is the description still current?** Decide this now, before any edit here: this skill's
   own commits would hide it. Read the live body's `<!-- described-at: <sha> -->` marker (last
   line, written by `pr-describe`). If
   `git diff <sha>..HEAD --stat -- . ':!<plans-path>' ':!<archive-path>'` prints nothing, the
   body is **current**. If it prints files, there is no marker, or `pr-describe` didn't write
   the body, it is **stale**. Keep the answer for Finish step 6. A rerun after this skill's own archive commit reads as
   stale and gets a full rewrite, which is harmless.
8. **More than one version line?** A feature that ships to `v17/dev` and `v18/dev` has one PR
   per line. A run handles only its own PR and never touches another's branch or body. Look
   for the other lines' open PRs (`gh pr list --head <branch>`, or the user names them), and
   ask in the one question which PR merges last.
   - **This PR merges last, or is the only one:** it archives, and carries the issue line
     from Finish step 5.
   - **It doesn't:** no archive and no move. It gets `Part of <ref>` and "ready", and its
     `Before merge` line names the PR that archives. The user runs this skill on that PR.

## Ask once

Before changing anything, stop with **one yes/no question**. "Make the PR ready" starts this
skill; it isn't the yes. Only an answer to this question, or an earlier message that already
approves what it covers, is.

State what the run will do as plain statements, then ask once, "Go ahead?". Don't turn the
parts into separate questions; one yes covers all of them. State:

- the move: archive and push on this PR's branch. On a PR that doesn't merge last, only its
  `Part of` line and "ready"; on a beta or RC upgrade PR, no archive, `Part of` and "ready"
  (see "Finish the PR");
- the issue line, picked for the user: `Closes #N`, or `Part of #N` when something is left
  in the issue (Finish step 5);
- a source idea file, if the plan has one (`Source idea:` names a file, not an issue): used up,
  so it moves to `<archive-path>/ideas/`, or work left, so it stays;
- the follow-ups it will file (see Hand off), as `work-items`' "Filing follow-ups" asks;
- marking the PR ready, if it's a draft (they can say no and click the button on GitHub);
- with more than one version line, which PR it takes to merge last (Preflight step 8);
- only when the request asks for it (`--merge`, or words such as "mark it ready and merge
  it"): the merge of this PR, once the checks pass; on the PR that merges last, also the other
  lines' PRs first, if they're already ready. With no `issue-sync` Action, the merge is also
  followed by clearing the merged issues' state labels (and closing any still open one
  that `Closes` names). Without such a request, never offer to merge.

Take testing as done when the request says so ("I've tried it out"); ask about it only when
it doesn't, inside the same question. If one part can't be decided (which PR merges last, whether the issue has work
left), name the choice inside the same question with your pick, so a plain yes accepts it.

A PR with no file to archive has no archive, status or idea part: it states the `Closes`
line, marking ready, and the merge if asked for.

## Finish the PR

Skip the steps that don't fit the route. With no file to archive, or on a version line's PR
that doesn't merge last, go straight to step 5.

**A beta or RC upgrade PR** takes this skill too, but nothing moves: its upgrade file stays
live for the next refresh. Its issue line is always `Part of <ref>`, since only the
final-release PR closes the issue: an existing `Closes` line in the body becomes `Part of`,
and `pr-describe` gets no `--closes`. Go straight to step 5, then do 6 and 7 as usual, and
list the file's picked backports not ported yet, with their commits, in the hand-off.

1. **Write the status line.** Plan folder: at the top of its `README.md`, under the title
   (create the README with a title, the line and a plain list of the files if there is none).
   Change or upgrade file: under its title.

   ```md
   > **Status:** Shipped in #<PR> into `<trunk>`. <one line: anything left undone>
   ```

   It has no date: the PR hasn't merged yet, and the PR has the date. "Anything left undone",
   and any loose end found on the way, is also a follow-up for the Hand off. Never copy the
   line into other files.

2. **Save what outlives the plan.** Read `DECISION-LOG.md`, `ARCHITECTURE.md` and `SPEC.md`
   (a change or upgrade file: its Decisions section). For each decision future work needs,
   pick its lasting home:
   - A rule for one directory or module: that directory's `CLAUDE.md`.
   - A project-wide decision: `.claude/memory/`, type `decision`, in the format of
     `.claude/memory/README.md`.
   - A longer "how this works": the project's reference docs, if it keeps any. If not, keep
     only the rule and its reason, in one of the two homes above.

   Skip what a lasting file already says. Most of a plan is how the work got done, and that
   stays in the archive.

3. **Fix links into the plan.**
   ```bash
   git grep -n "<plans-path>/<feature-slug>" -- ':!<plans-path>' ':!<archive-path>'
   ```
   Each hit breaks `CLAUDE.md`'s "Plans and the archive" rule. In code, replace the link with
   the reason itself, in a line or two. In a `CLAUDE.md`, memory or reference docs, point it at
   the home from step 2. If nothing in step 2 fits, step 2 missed something: go back. A change
   or upgrade file is linked by name, so the same search applies to its path. An old path link
   in another plan is history: leave it.

4. **Move it.**
   - Plan folder: `git mv <plans-path>/<feature-slug> <archive-path>/plans/<feature-slug>`.
   - Change file: `<archive-path>/changes/<slug>.md`, and its `<slug>-screens/` folder with it.
   - Upgrade file: `<archive-path>/upgrades/v<major>.md`, and its screenshots folder with it.
   - A change or upgrade file's Follow-ups line with no issue link is still open. Draft it for
     the Hand off; file nothing here.
   - A source **idea file** (`Source idea:` names a file, not an issue): when the yes accepted
     that nothing is left, `git mv <ideas-path>/<idea-name>.md <archive-path>/ideas/`. Never edit it.

   Then one commit on the PR's branch, `docs: archive <slug> plan`, and a plain push. No
   other PR.

5. **Decide the issue line.** For the source issue found in Preflight:
   - Another tracker's item from a plan (`Source pitch: AB#123`): always `Part of <prefix>#<id>`,
     whatever `whenFeatureCloses` says, and never `Closes` or `Fixes` before it (see
     `work-items`' "Part of lines"). The team's tracking tool decides what happens to it.
   - A pitch or idea issue from a plan: `whenFeatureCloses` from Preflight step 6's (Find the source issue) `read` output decides. `close`, and nothing left
     in it: `Closes <ref>`. `leave`, no setting, or work left in it: `Part of <ref>`, since the
     team closes it.
   - Any other issue this PR finishes (a bug a change file or a fix is for): `Closes <ref>`.
   - An issue the PR already closes: its `Closes` line stays. Add no line.
   - A beta or RC upgrade PR: `Part of <ref>`, whatever the two bullets above say (see the
     beta or RC paragraph above).
   - With two version lines, only the PR that merges last (the archiving one) can carry
     `Closes`; a PR that doesn't merge last carries `Part of <ref>`.

   Post no comment and close nothing here (step 8's `sync-pr` after the merge is the one
   exception): GitHub closes the issue when the PR merges, and
   `issue-sync`'s Released comment says which release shipped it.

6. **Update the description.** Don't edit the body yourself: invoke `pr-describe` (Skill tool)
   for the PR, passing `--closes <ref>` when the issue line is `Closes`, or `--archived-by <PR>`
   (the PR that archives) on a PR that doesn't merge last. The body names an archive location
   only once the archive commit exists on the PR that carries it. Then, from Preflight
   step 7:
   - **Current:** also pass `--lines-only`. Links in the body are pinned to commits, so the
     move doesn't break them.
   - **Stale** (review fixes from testing, no marker): no `--lines-only`. It rewrites the
     whole body after the move, so its links point at the archive.

   A PR with no file to archive follows the same test. If `pr-describe` changed the saved
   `PR-DESCRIPTION.md` in the archive, commit that as a second commit,
   `docs: update <slug> PR description`, and push. Never amend the first commit: the body's
   links are pinned to it.

7. **Mark it ready.** If the user said yes and the PR is a draft, run this script without
   `--merge`, unless step 8 is about to run in this same pass (its command readies a draft
   too). A merge held back for follow-ups still gets the PR readied here:

   ```bash
   node "${CLAUDE_PLUGIN_ROOT}/skills/pr-ready/scripts/ready-merge.mjs" <n> [--gh <path>, when the project uses a gh other than `gh`]
   ```

8. **Merge, only when the request asked for it.** Without the request, stop at "ready for
   review". Skip it while follow-ups are still waiting to be filed (drafts handed back, or
   filing not yet done): say "merge pending until the follow-ups are filed". Follow-ups only
   listed in the reply because the project has no Follow-ups setting don't block it. Never
   merge ahead of the filing and link commit. Otherwise run, for this PR:

   ```bash
   node "${CLAUDE_PLUGIN_ROOT}/skills/pr-ready/scripts/ready-merge.mjs" <n> --merge <squash|merge|rebase> [--gh <path>, when the project uses a gh other than `gh`]
   ```

   The script marks a draft ready, waits with `gh pr checks <n> --watch`, and merges only if
   the checks passed (never `--admin`). Never call `gh pr merge` yourself. Pick the method as
   `git-workflow`'s "Merging, and cleaning up after" says.
   - **It stops (exit 1):** checks failed, or the repo's rules block it. Report the line, as
     that section says, and don't merge another way.
   - **It merged:** if the project has no `issue-sync` Action
     (`.github/workflows/issue-sync.yml` missing, see `issue-labels`' The Action), run this
     from the project root, with the code repo's `<owner>/<repo>`, so the issues the merge
     closed lose their state label. It is part of the merge you were asked for, not a second
     yes:

     ```bash
     node "${CLAUDE_PLUGIN_ROOT}/skills/issue-labels/scripts/issue-labels.mjs" sync-pr "<owner>/<repo>#<n>"
     ```

     Then offer the cleanup as that section says, and ask first.

   On the PR that merges last, run the script with `--no-ready` for the other lines' PRs
   first; it refuses a draft. If one is a draft, or its checks fail, stop and name it, so its
   own run readies it.

## Feedback after the plan is archived

The PR can still change after this.

- **A fix to the code:** make it on the branch. The plan stays archived; a decision worth
  keeping is added to its `DECISION-LOG.md` there, by the skill making the fix.
- **The design has to change:** the plan has to be live again. With the user's yes,
  `git revert` the archive commit (and the description commit after it), push, put the PR back
  to draft (`gh pr ready <n> --undo`), and run `pr-describe` again so the body has its
  `**Before merge:**` line back. Hand off to `feature-design`, and run this skill again when the
  rework is tested.

## Rules

- Archive in the open PR's own branch, never on trunk or in another PR.
- Never archive a plan that still has unticked tasks.
- A feature on two version lines is archived in the PR that merges last, once, and only that
  PR can carry `Closes`. A run never edits another PR's branch or body.
- Merge only when the request asked for it, after the one yes. Never comment on or close
  the issue, except the `sync-pr` run after a merge (step 8).
- Never write the PR body: `pr-describe` does.

## Hand off

Report what was archived and where, what was saved to memory or a `CLAUDE.md`, the links
repointed, any idea file archived, the issue line (`Closes` or `Part of`, with the issue), the
PR link, and whether it's ready for review, or merged. Then the follow-ups: the status line's
leftovers and any other loose ends, one line each.

- **If another skill started this one**, return the follow-ups as drafts to file, and stop.
  That skill decides what runs next.
- **Otherwise**, invoke `work-items` (Skill tool) and follow "Filing follow-ups" for the
  follow-ups; if any were filed, it reports the links. For a change or upgrade file's
  Follow-ups, write each issue's link beside its line in the file (the archived one, or the live upgrade file of a beta or RC), commit
  `docs: link filed follow-ups for <slug>` and push. With no setting, list them in the
  reply, one line each. Then run step 8 if asked. Unless it merged, tell the user the PR is
  theirs to merge, and don't offer to merge.
