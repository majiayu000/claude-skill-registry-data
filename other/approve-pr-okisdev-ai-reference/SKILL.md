---
name: approve-pr
description: Approve a GitHub PR as a maintainer once verify-pr clears it, posting the GitHub approval or declining, with an optional hand-off to ship-pr for the merge.
argument-hint: "<pr-number-or-url> [--merge] [--request-changes] [--comment] [--squash|--admin|--delete-branch]"
metadata:
  requires: "verify-pr verify-pr-comments draft-reply"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`
My login: !`gh api user --jq .login 2>/dev/null || echo "unknown"`

## Instructions

**The one rule: approve the head you judged, once, then stop.** Before writing, open [examples/approval.md](examples/approval.md), or [examples/decline.md](examples/decline.md) when the decision table says do not approve, and check the draft against [examples/rejected.md](examples/rejected.md).

Start without asking. Post only the approval on your own; a non-approving write needs an explicit opt-in. Where a step names another skill, invoke it and act on its output rather than redoing its work.

### Process

1. **Parse the PR and flags.** The leading positional of `$ARGUMENTS` is a PR number or a full PR URL. With no flag, approve only. `--merge` hands the PR to `ship-pr` after a successful approval, together with any merge flags (`--squash`, `--admin`, `--delete-branch`), which `ship-pr` validates. `--request-changes` and `--comment` opt into a non-approving write.

2. **Fetch PR state and run the self-approval guard.** Read `gh pr view <n> --repo <o>/<r> --json number,author,headRefOid,baseRefOid,baseRefName,state,reviewDecision,isDraft,commits`.
   - `state` is not `OPEN`: report and stop.
   - `author.login` equals the My login probe: stop before any write, because GitHub rejects approving your own PR. Report that it needs a different maintainer, or `/ship-pr <n>` to drive it to merge while it waits for one.
   - `isDraft` is true: say so in the report. Review bots skip drafts, so the absence of threads on one proves nothing about review.
   - Commits by your login sit on the PR: read whether the base branch's gate counts your approval, from `require_last_push_approval` in `gh api repos/<o>/<r>/rules/branches/<base>` and in the branch protection, and from any review gate check whose output names ignored reviewers. When it does not count, post nothing and report the reviewer or waiver the merge needs instead.

3. **Take verify-pr as the gate**, and consume its final recommendation verbatim.
   - The workflow already holds a complete verify-pr report whose Verified head and base equal the `headRefOid` and `baseRefOid` from step 2: use it. The base must match too, because a retargeted base changes the diff without moving the head.
   - Otherwise: invoke `/verify-pr <n>`. On a re-approval after the author pushed, pass `--since <the previously approved head>`.

4. **Triage unresolved threads.** Read them fresh every time, with the recipe in [`verify-pr-comments/references/threads.md`](../verify-pr-comments/references/threads.md). If any are unresolved, invoke `/verify-pr-comments <n>`. A thread that is Fresh and valid (Confirmed or Partial) and unaddressed blocks approval, even when branch protection does not enforce it. Resolved, Stale, Refuted, and Out-of-scope threads do not.

5. **Map the verdict to an action.**

   | verify-pr verdict and threads | Action |
   |---|---|
   | merge as-is, no fresh blocking thread | post the approval (steps 6 and 7) |
   | merge as-is, but a Fresh valid (Confirmed/Partial) unaddressed thread | do not approve; report the blocking thread |
   | merge after small fixes | do not approve; when the user asked to land the PR and every fix passes the fold-in test, hand it to `adopt-pr` when installed, which fixes it on the PR's own branch and comes back here for the gate; otherwise report the remaining blocking items; `--comment` only on opt-in |
   | push back | do not approve; report verify-pr's rationale verbatim; `--request-changes` only on explicit opt-in |
   | close or redirect | do not approve; report the close recommendation verbatim; never execute the close |

   An opted-in write goes through `--body-file -` with the quoted heredoc of step 7. Then stop.

6. **Draft the approval body.** When commits of yours sit on the PR, this is a takeover: `draft-reply`'s takeover review writes the body and returns it for step 7 to post. Otherwise write a short conversational note to the author, in prose without headings, a paragraph or two in all.
   - Give the verdict and the one reason it holds, and anything still standing with why it does not block.
   - Separate what you executed from what you only read, on each side of the change. A result read in a CI log is not a run of yours.
   - Cite a maintainer's decision by the comment that made it, not by a later PR that applied it.
   - Leave out check and review-bot status, which changes after posting, and anything the diff already says. Cite `#N` only after `gh issue view` or `gh pr view` confirms that it is the one meant.

7. **Post the approval.** Re-read `headRefOid` and `baseRefOid` first. If either moved since step 2, abort and re-run from step 2. Then find your latest prior review:

   ```bash
   gh api --paginate --slurp repos/<o>/<r>/pulls/<n>/reviews | jq '[.[][] | select(.user.login=="<me>")] | last | {id, state, commit_id}'
   ```

   - `APPROVED` with a `commit_id` equal to the current head: refresh its body in place rather than stacking a duplicate.

     ```bash
     gh api --method PUT repos/<o>/<r>/pulls/<n>/reviews/<id> -F body=@- <<'EOF'
     <body>
     EOF
     ```

   - Anything else: submit a new review. An approval of an older head stays bound to that head, so editing it approves nothing new.

     ```bash
     gh pr review <n> --repo <o>/<r> --approve --body-file - <<'EOF'
     <body>
     EOF
     ```

   Post regardless of check state, and never watch checks, because `ship-pr` owns the wait and the merge gate. If `reviewDecision` is still `REVIEW_REQUIRED` afterwards, report what is outstanding (for example a code-owner review on a protected path).

8. **Hand off the merge** only when `--merge` was passed and the approval posted: give the PR number and the merge flags to `/ship-pr <n>` and stop. When `ship-pr` is not installed, report that the merge did not run. Never merge directly.

### Rules

- Leave no trace of tooling in anything posted under the user's name: no `Co-Authored-By` trailer naming a coding tool, no generated-by line, no session link.
