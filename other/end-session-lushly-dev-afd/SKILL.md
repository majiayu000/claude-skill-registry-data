---
name: end-session
description: >
  Closes an AFD session safely: checks PRs landed by content, files findings,
  records knowledge and deletes remote branches last. Use when wrapping up
  ("end session", "close out", "safe to archive?"); `check` reads, `park` pauses.
argument-hint: check | park
---

# End Session

The goal: nothing durable exists only in this transcript, and nothing unlanded is
lost when the harness reclaims the worktree.

## Modes

- **`check`:** the audit only. Read-only apart from `git fetch`: no issues, edits,
  merges or deletions.
- **Full** (no argument): audit, land, capture, clean up, report.
- **`park`:** audit, capture, then report with a resume pointer.

Order is the safety property: cleanup comes last because an earlier phase may still
need the branch. Never remove the local branch or the worktree; the harness owns
both.

## 1. Audit

Audit every branch the session pushed, not only the current one: list the session's
PRs (`gh pr list --author @me --state all --limit 20`) and run the checks below for
each branch.

```bash
git status --short
git fetch origin '+refs/heads/main:refs/remotes/origin/main'
git ls-remote --heads origin <branch>        # empty: never pushed, or deleted on merge
# only when it exists:
git fetch origin "+refs/heads/<branch>:refs/remotes/origin/<branch>"
git log --oneline "origin/<branch>..HEAD"    # unpushed commits
gh pr list --state all --head <branch> --json number,headRefName,url \
  --jq '.[] | select(.headRefName == "<branch>")'   # keep the select
gh api repos/lushly-dev/afd/pulls/<n> --jq .merged  # per PR
```

Read `.merged`, not `.state`, which is `closed` for merged and abandoned alike. A
missing remote branch is not "nothing unpushed": head branches are deleted on merge,
but a never-pushed or hand-deleted branch looks the same, so resolve it through
`.merged` and the content check. That check settles every ambiguous signal ("0
commits ahead", the queue's own new commit): after the fetch, run start-session's landing check;
a diff of the branch's files against `origin/main` that is empty, or shows only
other PRs' later changes, means landed.

Then the part no script can do: **sweep this session's conversation** for problems
raised but never fixed, filed or carried by a PR: deferred review findings, flaky
tests, parity gaps between the language ports, surprising behavior, "we should
probably…" asides. List them before touching anything.

## 2. Land the work

Every session PR ends merged, closed with a recorded reason, or left open with the reason
`prepare-pr`'s step 9 requires (a decision that is the owner's, or no independent review).

- **Check for supersession before waiting.** A parallel session may have landed an
  equivalent change; close a redundant PR as superseded.
- **Red CI** goes back through `prepare-pr`, which owns push and update.
- **Enqueue the session's own reviewed, green pull request** (AGENTS.md authorizes it),
  with `prepare-pr`'s step 9 and no other command: `main` merges through the merge queue,
  and step 9 binds the enqueue to the head whose checks you verified. The pull request has
  landed only when its state is `MERGED`; a queued one and one the queue removed are both
  still open, and step 9 says how to tell them apart.
- **A wait that would block the close-out indefinitely** switches to `park`.

**Park** describes a stopped owner, not merely unfinished work. Finish or stop this
session's own background waits and child processes before reporting parked, and
never stop another session's. A session still running or awaiting live CI is in
flight, not parked. A draft awaiting human validation can close out as not ready,
naming the PR, who validates it and what they check. So can a pull request left open
for `prepare-pr`'s step 9 reason, naming that reason.

## 3. Capture

- **Untracked findings** become GitHub issues (`gh issue create`) or an explicit
  decline; "not worth tracking" is a recorded verdict, not a skipped step. File
  a parity gap as its own issue and record it in `docs/language-parity.md`.
- **Open items go to issues, not prose.** A dated document (an audit, an evidence
  record, a review) keeps no "still open" list: file each item and link the issue
  there, since nobody rereads a dated document. A living document (a `STATUS.md`, a
  specification's status block, a feature plan) keeps its follow-ups table.
- **Durable knowledge** goes to its owner: repository conventions to the owning
  skill under `.claude/skills/` (`.agents/skills` mirrors it; a Botcore projection is
  edited at its canonical source, per `manage-skills`), cross-session facts to memory.
  Capture only what a future session cannot cheaply re-derive.
- **Close the task.** Verify that the PR itself updated the `docs/features/` plan or
  moved it to `complete/`; don't assume it. Close or comment on the claimed issue if
  the PR did not close it. An issue you claimed and are leaving unfinished with no open
  PR: `node scripts/issue-claim.mjs release <n> --reason "<where it stands>"`, so
  another session can take it. One with an open PR stays claimed through the PR.
- **Close-out edits ship through a new PR.** Never push onto an already-merged
  branch; those commits would not reach `main`.

## 4. Clean up: last, and confirmed

Only when every PR is merged or explicitly abandoned and a fresh re-read shows a
clean tree, no unpushed commits and no open session PRs. State you could not check
blocks like known unpushed work. `remote ref does not exist` is the expected end
state after a merge, not a failure. For a surviving remote branch, confirm with the
user, then `git push origin --delete <branch>`. Never delete `main`, a
`changeset-release/*` branch, or any branch whose content has not landed.

## Report

End every mode with this layout; the status is the literal last line:

```markdown
## Session close: <title>

- Verified at: <UTC time of the final PR and branch re-read>
- Pull requests: #N merged | #N closed (<reason>) | #N open (<reason>) | none
- Issues filed: #N <title> | none
- Knowledge captured: <skill, doc or memory> | none
- Task/plan: <issue closed, plan moved> | n/a
- Remote branches: deleted | auto-deleted | retained (<why>)
- Left behind: <known items needing nothing from the reader> | none
- Owner steps waiting: <tag to push, or the release a merged change needs, with its tracking PR or issue> | none

**Follow-ups:** <numbered items needing the user> | none

**Ready to archive** | **Not ready to archive: <reason>** | **Not ready to archive: parked, resume at <next action>**
```

Keep every row (`none` or `n/a`; a missing row reads as unchecked). An owner step goes in its own row, not again under Follow-ups. PR state is
volatile: take the final read after the last piece of work, just before writing.
When you cannot re-read, claim the act ("pushed at 14:02Z"), not the state.
