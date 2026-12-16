---
name: re0-merge
disable-model-invocation: true
description: "Review and land an external contribution the way this suite does: gate it against the thesis, land it with the author's credit intact, complete a new skill rather than merging it raw, then approve, credit, and explain before closing."
---
Land a contribution fairly: credit preserved, the maintainer's changes legible, accepted on the record.

## Goal & Workflow
User-invoked maintainer guide for judging external PRs against the suite's thesis, landing via the smallest outcome with contributor credit intact, and closing with approval and credit.
1. **Gate before landing.** Default-deny additions unless the suite is worse without them; judge each PR individually (bugfix = easy yes; tooling must mechanize an existing manual rule; new skill must close an uncovered gap; thesis-tied decline keeping branch is a valid end).
2. **Cold-read first.** Read the full contribution as a stranger via the **shower** skill (or manual cold-read if absent).
3. **Verify, don't re-fix.** Test author fixes with throwaway regression cases rather than rewriting them.
4. **Approve on acceptance** before landing (records acceptance even if later closed as superseded).
5. **Land by smallest outcome:**
   - **As it is:** all triggered checks ran (not skipped) and passed -> merge.
   - **Follow-up commits:** push maintainer fixes/tests/renames onto contributor branch (merge base in; never rebase/force-push contributor commits) -> squash-merge under contributor's name.
   - **Carry:** if rewrite/retarget/push-blocked needed, cherry-pick onto `carry/pr-<n>` preserving authorship (or `Co-authored-by` if rewritten), link `Carries #123 by @handle` + differences, separate maintainer commits, and close original as superseded with thanks + carry link once merged.
6. **Link resolved issues.** Use per-issue closing keywords (`Fixes #123, fixes #124`) for default-branch PRs, or link via Development UI for non-default/missed issues; verify via `closedByPullRequestsReferences`.
7. **Squash-merge on host** (verify host keeps signature/author) with repository-form commit message; tell the person to run `/re0-git` if branch commits need cleanup.
8. **Complete new skills before merge.** Give a plain real-word/tight name, proper invocation lane/home, and register on every repo roster surface.
9. **Credit after release confirms.** Once released, comment on every landed/superseded PR linking the release, credit `(#123, @handle)` in release notes, and warmly explain any unrequested rename, reframe, or carry.

## Rules & Verification
- User-invoked only (`re0-git` and `re0-release` are user-invoked too — instruct the person rather than calling them); default-deny with thesis-tied decline reasons; preserve authorship; smallest landing outcome; separate pre-merge approval from merge/release comment; explain all deviations; run `shower` or manual cold-read.
- Confirm: (1) approved before merge/supersede; (2) smallest outcome documented; (3) resolved issues confirmed in `closedByPullRequestsReferences`; (4) contributor credit preserved and maintainer commits unrewritten on top; (5) linear signed squash history; (6) carried originals closed as superseded and all landed PRs credited on release; (7) new skills registered + green; (8) declines keep branch + thesis reason; (9) renames/reframes/carries explained.
