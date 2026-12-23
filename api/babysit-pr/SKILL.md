---
name: babysit-pr
description: Watch a pull request through CI and review, then notify the user when it is ready for them to merge. Use when the user asks to monitor, watch, or babysit a PR.
license: MIT
metadata:
  author: ArnavBallinCode
---

# Babysit PR

Keep watching until the current PR head passes the readiness checks below.
The user owns the merge. During babysitting, never merge, enable auto-merge,
or add the PR to a merge queue. If auto-merge is already enabled or the PR is
queued, tell the user before pushing fixes and get authorization before
changing that setting.

## Waiting

Never write your own polling or `sleep` loop. Use one watcher per PR:

- **In T3 Code:** Handle current checks and comments first, then call
  `watch_pull_request` and end your turn. Call `unwatch_pull_request` before
  handing off, blocking, or asking the user a question.
- **Outside T3 Code:** Run `scripts/pr-wait <pr> [--repo owner/name] [--until ready|green|any-change]`
  from this skill's directory (exit 0 = ready/merged, 1 = needs action, 2 = bad
  input).

Only the thread that owns the PR watches it. A delegated child (a reviewer, an
Antigravity review round, any `delegate_task` child) never calls
`watch_pull_request`. A green CI event can arrive before review finishes, so
check readiness on every wake.

If a wake needs no action, end your turn silently (never post "still waiting").
If watching fails on GitHub rate limits, check
`gh api rate_limit --jq .resources.graphql` and use REST endpoints
(`gh api repos/<owner>/<repo>/pulls/<n>` and `.../commits/<sha>/check-runs`)
when GraphQL is low.

## Reviews and CI

- Check CI on the latest head. Review all open feedback, including threads from
  earlier commits that still apply. Verify every bot finding against the code
  before changing anything, and separate real breaks from CI flakes.
- Read `.macroscope/check-run-agents/*.md` if present before replying to
  Macroscope findings.
- Wait for configured review bots that are expected to review this PR,
  including advisory bots when their review is pending. Use the repository's
  configuration and the PR's checks or review requests to decide which are
  expected.
- Dismiss false positives or low-value asks with a written reason and resolve
  the thread (`leaving-pr-comments`).
- Before pushing a review fix, check sibling paths for the same failure
  and batch related corrections into one verified push.
- Keep the PR small: prove each fix, keep a permanent test only if it clears
  the repo's testing bar, and prefer deleting or narrowing code. If review
  fixes start growing the PR meaningfully, stop immediately and check with the
  user.

## Ready for the user to merge

Run `git fetch` and read the live PR again before notifying the user
(`watch_pull_request` alerts on conflicts, not `BEHIND`). Rebase if `BEHIND`,
`DIRTY`, or if new base commits touch this PR's files. Confirm on the latest
head:

- CI has finished and all required checks pass. Address failures in the PR's
  scope. Report remaining non-required failures and their impact.
- Expected review bots have finished and required approvals are in place.
  Address unresolved comments and outstanding change requests. If a reviewer
  must confirm a fix or resolve a thread, keep watching for them.
- The PR is open, out of draft, and mergeable, neither behind nor in conflict
  with the base. If the base or head changed in a way that affects
  verification, get fresh proof and wait for checks and review again.

Watcher exit code 0 is a wake-up signal. If any gate is pending, keep watching.
If someone else merges or closes the PR, report that outcome. If another PR
makes this one obsolete, unwatch, report it, and ask before closing unless
closure was authorized. If a blocker needs a decision, report it and the next
action.

When all gates pass, stop the watcher and notify the user with **Ready to
merge**, the PR link, the verified head, and a short CI and review summary.
Leave the PR open for the user to merge.
