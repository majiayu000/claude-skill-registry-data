---
name: plan-archive
description: >-
  Archives a plan with no open PR to carry the move: a plan folder, change file or upgrade
  file that was dropped or replaced, or that shipped but was never archived (its PR merged
  and `pr-ready` wasn't run). A merged PR gives a `Shipped` status line with no question;
  otherwise it asks why it ended. Saves any lasting decision and archives it on a short-lived
  branch with a PR (or locally when it was never committed). A dropped plan's source issue
  stays open unless you say otherwise; a shipped plan's can be closed as completed. Use when
  you drop, abandon or replace a plan, or to archive one whose PR already merged. For a plan
  with an open PR, use `pr-ready`.
user-invocable: true
argument-hint: "[feature slug, or plan folder, change file or upgrade file path, optional]"
---

# plan-archive

Keep the plans folder to work that's still live. A plan that won't be built moves out, so an
active plan is easy to find and Claude stops reading an old design as if it were current.
This is for plans with **no open PR to carry the move**: dropped, replaced, or shipped with
the archive never done. A plan with an open PR is archived in that PR by `pr-ready`, which also
owns the rules both skills share (see "What `pr-ready` owns"). The normal path for finished
work stays `pr-ready`, before the merge.

## Where this writes

The project's archive folder (`<archive-path>`, as `pr-ready`'s "Where this writes" defines it).

- **Owns:** the same as `pr-ready`'s "Owns" bullet.
- **Writes outside it:** the same lasting files as `pr-ready` (memory entries, nested
  `CLAUDE.md` files, link fixes, a used-up source idea file moved to the archive).
- **Never** edits any other file in a plan folder, and never an idea file.

## What `pr-ready` owns

These rules are written once, in `pr-ready`'s "Finish the PR". Follow them here as they read
there; they aren't restated:

- **Save what outlives the plan** (step 2). For a dropped plan, the one thing most worth
  saving is why it was dropped, so it isn't tried again blind.
- **Fix links into the plan** (step 3).
- **Move it** (step 4, its move bullets only): the plan folder, change file or upgrade file, and a source idea file
  once the user says nothing in it is left. An upgrade to a beta or RC that is dropped is
  archived too, since no refresh is coming; one that shipped stays live, as there.
- The status line's place and shape (step 1), and the source issue rules (step 5). The wording
  here differs, see "Archive it", step 2.

## Preflight

1. **Resolve what is archived.** Use the argument; else list the plan folders, change files and
   upgrade files and ask which. Don't guess from age or contents.
2. **Find where it stands.**
   ```bash
   gh pr list --head <branch> --state all --json number,state,isDraft,mergedAt,url,headRefName
   ```
   A plan folder's branch is named after its slug. A change or upgrade file whose branch was
   deleted after the merge: find the PR from the commit that added the file
   (`git log --diff-filter=A --format=%H -- <file>`, then `gh pr list --state merged --search <sha>`).
   - **An open PR:** not this skill. Point at `pr-ready`. If the user wants the work thrown
     away, they close the PR themselves, then run this skill.
   - **Merged:** it **shipped** and was never archived. Note the PR number and merge date. An
     upgrade file for a beta or RC stays live, as in `pr-ready`: say so and stop.
   - **Closed without merging, or no PR at all:** it was **dropped or replaced**.
3. **Where does it live?** `git ls-files <path>`.
   - **On trunk** (a plan folder usually is; so is anything that shipped): archive on a
     branch with a PR.
   - **Only on a closed branch** (a change file or upgrade file is committed on its own
     branch, never trunk): note the file's branch. Step 2's PR gives it (its `headRefName`); with no PR, find it
     with `git log --all --oneline -- <file>` and `git branch -a --contains <sha>`. If the
     branch was deleted and no commit holds the file, stop and tell the user. Touch nothing
     yet: "Archive it" step 1 brings it over.
   - **Never committed anywhere** (untracked): archive locally, with no branch, no commit
     and no PR.
4. **Check the working tree is clean** (apart from an untracked plan) and you're on the
   version line's trunk, level with its remote. If not, stop and report.
5. **Check for unresolved review comments** in the plan, following `markdown-preview`'s
   "Comments before moving on". List any still open and ask before archiving.
6. **Find the source.** A plan folder's `BRIEF.md` `Source pitch:` or `Source idea:` line; a
   change or upgrade file's `Source:` line. For a shipped plan, read the issue's state
   (`gh issue view`): GitHub may have closed it through `Closes #N`. Another tracker's item
   (`AB#123`) isn't read or changed: the team's tracking tool owns it. An idea file may be
   archived (step 3 of "What `pr-ready` owns").

## Ask once

Before changing anything, ask for one yes. "Archive the plan" starts this skill; it isn't the
yes. Only an answer to this question, or an earlier message that already approves what it
covers, is. One question covers:

- **Why** it ends, only when it didn't ship: dropped (and why, in one line) or replaced (and
  by which plan, or by nothing yet written, and what carried over). Ask it only if the user
  hasn't already said. A shipped plan needs no why.
- what it will do: the branch name, the one commit, the push and the PR (or the local move
  alone, for an uncommitted plan);
- what it will save to memory or a `CLAUDE.md`, and any links it will repoint;
- a source idea file: whether anything in it is still left;
- the source issue:
  - **dropped:** it stays open, since a dropped plan hasn't done what the issue asked. The
    user can say now to close it. If they do, it's closed as not planned, with a one-line
    comment of the reason, at the Hand off (state label removed first).
  - **shipped:** nothing to do if GitHub already closed it. If it is still open, decide as
    `pr-ready`'s Finish step 5 does (the `whenFeatureCloses`
    value from `work-items`' `read`, never from reading `CLAUDE.md` by eye; and whether work
    is left in it).
    The same yes may close it as completed, with a one-line comment naming the PR, at the
    Hand off (state label removed first); with work left, it stays open.

## Archive it

1. **Cut the archive branch first** (committed plan or file; not for an untracked one). Branch
   off trunk, named per `git-workflow` (for example `docs/archive-<slug>`). For a file only on a
   closed branch, then `git checkout <branch> -- <file>` (its screenshots folder too). A branch that exists only on the remote needs `origin/<branch>` there. Nothing else is touched, and the PR adds
   the file to trunk already archived.
2. **Write the status line**, in the place `pr-ready`'s "Finish the PR" step 1 gives:

   ```md
   > **Status:** Shipped in #<PR> into `<trunk>` on <DD-MM-YYYY>. <one line: anything left undone>
   > **Status:** Dropped <DD-MM-YYYY>. <one line: why>
   > **Status:** Replaced by `<other-slug>` <DD-MM-YYYY>. <one line: what carried over>
   ```

   `Replaced by <name>` names a plan, change file or upgrade file by name, never a path. The
   PR has merged, so a Shipped line carries the date, unlike `pr-ready`'s. "Anything left
   undone" is also a loose end for the Hand off.
3. **Save, fix links, move** (`pr-ready` steps 2 to 4; from step 4 only its move bullets,
   not its "one commit on the PR's branch" line, which is step 4 here). For a dropped plan,
   why it was dropped is always saved, unless a lasting file already says it. Other decisions
   save only what future work needs; if there are none, say so rather than inventing an entry.
4. **Commit and open the PR.** Committed plan or file: one commit on the step 1 branch,
   `docs: archive <slug> plan`. The question's yes also covers the push; then invoke
   `pr-describe` (Skill tool) to open the PR. Never commit the move to trunk. Untracked
   plan: stop after step 3. Nothing to commit.

## Rules

- Never commit the move to trunk, and never merge the PR.
- Never comment on or close the source issue without the user's say-so in the one question.
- Never edit a plan's files beyond its status line.
- A plan with an open PR is `pr-ready`'s, not this skill's.

## Hand off

Report what was archived and where, how it ended (shipped, dropped or replaced, and why), what
was saved, the links repointed, any idea file archived, the PR link (or "archived locally,
nothing to commit"), and what happened to the source issue (left open, already closed by
GitHub, or closed as completed or not planned). Then any loose ends, one line each.

- **If another skill started this one**, return the loose ends and the issue's label removal, comment and close
  as drafts (in that order), and stop. That skill decides what runs next.
- **Otherwise**, close the issue only if the user said yes to it. A closed issue carries no
  state label (`issue-labels`' State labels), so in this order: remove the issue's own state
  label (one of the `State labels` names; skip if it has none), post the comment, then close
  (`--reason completed` for a shipped plan, `--reason "not planned"` for a dropped one):

  ```bash
  gh issue edit <n> --remove-label "<state label>"
  gh issue comment <n> --body "<one line>"
  gh issue close <n> --reason completed   # or: --reason "not planned"
  ```

  Then invoke `work-items`
  (Skill tool) and follow "Filing follow-ups" for the loose ends; with no setting, list them
  in the reply, one line each. Tell the user the PR is theirs to merge.
