---
name: ship-it
description: Meta-skill orchestrating commit, Draft PR creation through CI, Ready promotion, review-bot resolution, and user handoff via github sibling skills. Use only when explicitly invoked.
disable-model-invocation: true
metadata:
  group: github
  kind: meta
  requires: gh-author-pr, gh-create-pr, gh-babysit-pr, gh-resolve-pr-comments, gh-pr-comments
---

# Ship It

**Invocation:** Start only when the user explicitly requests this workflow.

**Meta-skill dependencies:** This workflow orchestrates five sibling skills from the `github` group and does not run standalone. Read each sibling's `SKILL.md` directly before executing its phase (side-effecting siblings set `disable-model-invocation: true`):

- [gh-author-pr](../gh-author-pr/SKILL.md) - PR title and body format precedence, Markdown safety, and secret preflight
- [gh-create-pr](../gh-create-pr/SKILL.md) - base-branch detection, commit, push, and PR creation or update
- [gh-babysit-pr](../gh-babysit-pr/SKILL.md) - CI check, review-bot, and base-branch monitoring
- [gh-resolve-pr-comments](../gh-resolve-pr-comments/SKILL.md) - review thread verification, fixes, declines, and resolution
- [gh-pr-comments](../gh-pr-comments/SKILL.md) - account-aware comment attribution and payload preflight

If any required sibling skill is missing locally, stop and tell the user to install the required set:

```bash
npx skills add MAHDTech/agent-skills \
  --skill ship-it --skill gh-author-pr --skill gh-create-pr \
  --skill gh-babysit-pr --skill gh-resolve-pr-comments --skill gh-pr-comments
```

For interactive draft approval before opening a PR, use `/gh-create-pr` directly.

## 1. Prepare branch and commit pending work

1. Detect `BASE_BRANCH` and `BASE_REF` using step 1 of [gh-create-pr](../gh-create-pr/SKILL.md). Never commit or push directly to the default branch: if on `BASE_BRANCH` or detached `HEAD`, create a descriptive feature branch (`feat/<short-slug>` or `fix/<short-slug>`).
2. Inspect `git status --short` and `git log "$BASE_REF"..HEAD --oneline`. If there are no staged/unstaged changes and zero commits ahead of `BASE_REF`, report that there is nothing to ship and stop.
3. If pending changes exist, stage only the intended files by explicit path (stop and ask if unrelated or suspicious untracked files are present), scan staged diffs and the commit message for secrets or private paths using [gh-pr-comments](../gh-pr-comments/SKILL.md), and commit with repository hooks enabled (never pass `--no-verify`).

## 2. Guard existing open PR state

Before pushing, check for an existing open PR for the current branch from the `origin` push repository (filtering by head repository owner and name so same-named fork branches never match; verify lookup exits `0` and is not truncated):

- If multiple open PRs match, stop and ask the user which PR to update.
- If the matched open PR has auto-merge enabled, stop before pushing and ask whether to disable auto-merge first so GitHub cannot merge ahead of review or handoff.
- If the matched open PR targets a different `baseRefName`, fetch `origin "$baseRefName"` and switch `BASE_BRANCH` and `BASE_REF` to that base.

## 3. Author and publish a Draft PR

1. Draft the PR title and description using [gh-author-pr](../gh-author-pr/SKILL.md) (resolving target repo/org GitHub PR templates, then repo rules, then [pr-format.md](../gh-author-pr/resources/manual/pr-format.md), plus render-safe Markdown and secret preflight).
2. Scan every outgoing commit (`git log -p -m "$BASE_REF"..HEAD`) for secrets, credentials, internal URLs, or private paths before pushing. Repeat this scan after hooks and before every later repair push.
3. Publish using step 5 of [gh-create-pr](../gh-create-pr/SKILL.md) in non-interactive orchestrated mode:
   - Open a **new** PR as **Draft** (`--draft` or `draft: true` in host PR tools) so CI clears before review bots scan it. If the repository plan rejects Draft PRs, fall back to Ready and note the fallback.
   - Update an existing **open** PR in place without demoting a Ready PR back to Draft (skip step 4 when already Ready).

## 4. Gate Draft CI and promote to Ready

Run this step whenever the PR is currently a Draft:

1. Capture `HEAD_SHA=$(git rev-parse HEAD)` and confirm it matches the PR's live `headRefOid`. Inspect workflow triggers, check runs, commit statuses, and required checks; skip waiting only when no checks run on Draft PRs.
2. Wait for Draft CI using [gh-babysit-pr](../gh-babysit-pr/SKILL.md) (or host PR watch tools; never poll in a loop or run bare `sleep`).
3. Handle Draft CI failures with a bounded cap (max 2 deterministic repair passes + 1 infrastructure-flake rerun):
   - Rerun clear infrastructure flakes once without pushing.
   - Fix clear repository defects locally, run covering checks, commit with hooks enabled, re-run the outgoing-commit secret scan, verify auto-merge is disabled, push while **staying Draft**, and restart this step on the new `HEAD_SHA`.
   - Leave the PR as Draft, stop watching, and report failures if a fix is ambiguous, out-of-scope, or retries are exhausted.
4. Once every expected Draft check passes, re-read live `headRefOid` immediately before promotion. If another commit landed while CI ran, stop without promoting and notify the user; otherwise mark the PR Ready (`gh pr ready <number>` or host PR update tool).

## 5. Shepherd Ready-stage CI and review bots

Run this step on every Ready PR entry (after Draft promotion, Ready PR update, unsupported-Draft fallback, or a Ready-stage repair push):

1. Refresh `HEAD_SHA` and monitor expected Ready checks and active or requested review bots (such as Copilot) via [gh-babysit-pr](../gh-babysit-pr/SKILL.md) (or host PR watch tools). On updates or repair pushes, re-request a configured bot review if it does not auto-trigger on `synchronize`. Apply missing-review and 15-minute stalled-review exits once all other checks complete so a broken bot never blocks handoff indefinitely.
2. Triage Ready-stage CI failures and unresolved review threads (shared bounded cap: max 2 Ready-stage repair passes + 1 flake rerun):
   - **Human reviewer threads:** leave untouched (never reply, resolve, or dismiss without explicit user direction) and summarize them in step 6.
   - **Review-bot threads:** verify each claim against source at `HEAD_SHA` using [gh-resolve-pr-comments](../gh-resolve-pr-comments/SKILL.md) in automated bot-triage mode and format every reply with [gh-pr-comments](../gh-pr-comments/SKILL.md). Decline false positives or out-of-scope nits with `file:line` evidence and resolve after confirming the reply URL; never push for a decline.
3. If verified CI defects or bot findings require code changes, fix them together in one batched pass (stop and report if ambiguous or cap exhausted), commit with hooks enabled, re-scan outgoing commits for secrets, verify auto-merge is disabled and carried-forward checks will trigger on `synchronize`, push once **while staying Ready**, reply to each fixed bot thread citing the commit SHA, resolve those threads, and return to item 1 on the new `HEAD_SHA`.

## 6. Notify the user for review

Never merge the PR, enable auto-merge, or bypass branch protection. Stop any active PR watch, then report concisely:

- Branch name and final commit SHA
- PR URL and state (`Ready` for review, or `Draft` if stopped on Draft CI)
- CI check summary and review-bot summary (fixed threads with commit SHA, declined threads with reason, and any open or human threads needing attention)

## Completion criteria

- Required sibling skills in `metadata.requires` were loaded and used rather than duplicated ad hoc.
- Pending work is committed cleanly on a non-default branch with hooks passing, auto-merge is checked before pushing, and outgoing commits are secret-scanned before every push.
- New PRs clear Draft CI before promotion to Ready; existing Ready PRs stay Ready.
- Ready-stage CI and review-bot threads are settled on the verified `HEAD_SHA` (human threads untouched), temporary files and PR watches are cleared, and the final summary and PR URL are reported to the user.
