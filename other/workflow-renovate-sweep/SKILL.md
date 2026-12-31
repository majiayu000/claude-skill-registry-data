---
name: workflow-renovate-sweep
description: Sweep every open Renovate pull request across a GitHub organization's repositories — approve the ones whose checks all pass, apply per-run migrations to matching dependency bumps (for example deleting workflow files a new reusable-workflow major drops, and linking the tracking issue the PR closes), fix PRs whose checks fail and push the fixes as GitHub-signed commits, approve pushed PRs with a second admin account to satisfy last-push-approval rules, and finish with an HTML report of what was done and why. Use when asked to review, triage, approve, unblock, fix, or clean up open Renovate PRs or dependency-update PRs org-wide or across many repositories, to approve green Renovate PRs, to fix failing Renovate checks, or to roll a breaking reusable-workflow upgrade through Renovate PRs. Not for a single non-Renovate PR review, Dependabot alerts, configuring Renovate itself, merging PRs, or code-scanning triage.
license: MIT
---

# Sweep open Renovate PRs

Work through every open Renovate PR in an organization: approve what is green, migrate what a
per-run rule matches, fix what is failing, and report. The sweep **approves and pushes; it never
merges** (an approval may still trigger an already-armed auto-merge, which is expected).

Helpers live beside this file: [scripts/renovate-prs.py](scripts/renovate-prs.py) (inventory and
classification), [scripts/push-signed-commit.py](scripts/push-signed-commit.py) (signed pushes), and
[templates/report.html](templates/report.html) (the report). Depth — the failure playbook, the
subagent brief, API details — is in [reference.md](reference.md).

## 0. Inputs

Settle these before touching anything; ask only for what the request and defaults leave open:

- **Org** and **visibility** (default: the current repo's owner, `public`).
- **Approver for pushed PRs** — a second `gh` account (for example `admin-<org>`) listed by
  `gh auth status`. PRs nobody pushed to are approved by the active account.
- **Migrations** (optional) — rules of the form *"for bumps of X to vN: delete/edit these files; link
  the issue titled T"*. See [reference.md § Migrations](reference.md#migrations).

## 1. Preflight

```sh
gh auth status                                   # both accounts present; note which is active
gh api rate_limit --jq '.resources | {core: .core.remaining, graphql: .graphql.remaining}'
gh api repos/<org>/<repo>/rules/branches/main --jq '.[].type' | sort -u
gh api repos/<org>/<repo>/rulesets/<id> --jq '.rules[] | select(.type=="pull_request") | .parameters'
```

From the rules, record whether `required_signatures`, `require_last_push_approval` and
`dismiss_stale_reviews_on_push` apply, and which branches PRs may push to. These decide how you push
(step 4) and who approves (step 6). Try a local signed commit in a scratch repo; if signing fails, all
pushes go through `push-signed-commit.py`, which GitHub signs.

## 2. Inventory and classify

```sh
python3 scripts/renovate-prs.py <org> --out renovate-prs.json
```

Classes: `green`, `pending` (for example `renovate/stability-days` — not green, **leave it**),
`failing`, `nochecks`, `locked` (archived repository — cannot be reviewed). Then mark PRs that a
migration rule matches, whatever their class. Tell the user the counts before acting.

## 3. Approve green PRs

For each `green` PR with no migration match, re-check the head has not moved, then approve with the
**active** account: `gh pr review <url> --approve --body "All checks passing."`. Expect armed
auto-merges to fire and Renovate to rebase sibling PRs — always push with the head you just read.

## 4. Apply migrations

For each matched PR: shallow-clone its head branch, apply the rule, and before pushing check that the
change is complete and safe:

- `grep` the repo for other references to what you remove (docs, scripts) — report them, don't
  widen the change unasked.
- Check org-level defaults before adding per-repo files (a repo file *replaces* an org default, such
  as the PR template in the org `.github` repo).
- Check sync sources that would re-add a removed file (for example a settings repo that fans
  workflows out to every repo).

Push one Conventional Commit per PR with `push-signed-commit.py` (with a `Signed-off-by` trailer if the
org requires sign-off), then link the tracking issue by appending `Closes #N` to the PR body via
`gh api -X PATCH repos/<o>/<r>/pulls/<n> -F body=@file`.

## 5. Fix failing PRs

Triage before fixing: read the failed job log, and check the **default branch's** CI. A red default
branch means a shared root cause; a green one means the PR is stale or the bump itself broke
something. Follow [reference.md § Failure playbook](reference.md#failure-playbook). With many repos,
fan out one subagent per repo or root cause using the brief in
[reference.md § Subagent brief](reference.md#subagent-brief).

Rules: never undo or downgrade the bump; never weaken a security gate, version constraint, or trust
policy without the user; stale PRs with no pushes from you → tick Renovate's `<!-- rebase-check -->`
box (and dispatch `renovate.yaml` if it supports it); apply a shared fix to each PR separately;
timebox each PR and report what blocks it.

## 6. Approve pushed PRs

Only when every check on the **current** head passed and that head is the commit you pushed (or
Renovate's rebase), approve as the admin account:

```sh
GH_TOKEN="$(gh auth token --user <admin-account>)" gh pr review <url> --approve --body "<reason>"
```

Never print the token. If a harness or policy refuses this approval, **do not route around it** —
list the exact commands for the user to run.

## 7. Verify and report

Re-read every PR's final state (`state`, `merged`, approvers) and every linked issue. Copy
[templates/report.html](templates/report.html), fill **only its JSON block** (validate it with
`python3 -m json.tool`), and deliver it the way the environment publishes pages. Lead with what the
user must do; give every unapproved PR a reason. Report counts that add up to the inventory.

## Hard rules

- Never merge, close, reopen, force-push, edit the default branch, or open new PRs/issues.
- Never `git push` to a branch whose target requires signatures you cannot make locally.
- Poll CI at most every two minutes; parallel agents share one rate limit — see
  [reference.md § API notes](reference.md#api-notes).
