---
name: verify-pr-comments
description: Fetch review comments on a GitHub PR (bots + humans) and verify each claim against the actual code, reporting which to accept / reject / defer with concrete evidence and fix drafts.
argument-hint: "<pr-number-or-url>"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Default branch: !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`

## Instructions

**The one rule: judge each comment against the code at the current head.** The bar is a matrix a maintainer could act on without rereading the threads, with every verdict pinned to `file:line` or to a probe. Open [examples/triage.md](examples/triage.md) before writing, and check the draft against [examples/rejected.md](examples/rejected.md).

Start without asking. Whether the PR should merge is a question for `/verify-pr`.

### Process

1. **Fetch the comments and the head.** `$ARGUMENTS` is a PR number or a full PR URL. GitHub splits review comments across three endpoints:

   ```bash
   gh api repos/<owner>/<repo>/pulls/<num>/reviews --paginate    # review bodies
   gh api repos/<owner>/<repo>/pulls/<num>/comments --paginate   # inline comments
   gh api repos/<owner>/<repo>/issues/<num>/comments --paginate  # issue-level comments
   gh api repos/<owner>/<repo>/pulls/<num> --jq .head.sha
   gh api repos/<owner>/<repo>/commits/<head-sha> --jq .commit.committer.date
   ```

2. **Fetch the state of each inline thread**, which only GraphQL exposes, with the paginated read in [references/threads.md](references/threads.md). A comment in a resolved thread gets the verdict **Resolved**, even when the thread is also outdated, and is not verified again unless the user asks.

3. **Set the noise aside.** A body that makes no claim about the code (a changeset summary, a deployment URL, a review bot's walkthrough or status footer, badges and buttons) is counted in the report and gets no verdict.

4. **Sort the rest into Fresh and Stale** by the signal its type carries. A stale comment is not verified unless the user asks.

   | Comment | Fresh when | Otherwise mark it |
   |---|---|---|
   | Inline comment | its thread has `isOutdated: false`, or no thread state came back for it | Stale (last seen at `<sha[:7]>`) |
   | Review body, which has no thread | its `commit_id` equals the head SHA | Stale (last seen at `<sha[:7]>`) |
   | Issue-level comment, which has no `commit_id` and which bots edit in place | its `updated_at` is not older than the head commit's date | Stale (updated `<updated_at>`) |

5. **Verify each fresh comment** in the files as they stand at the head, including what it asserts about other files.
   - Judge a suggested fix as it is written, because GitHub commits a ```` ```suggestion ```` block with one click. Check its types, callers, and tests before calling it correct, because bots often suggest a fix that fails type-check or breaks a caller.
   - Settle a claim about render counts, memoization, or effect ordering with a probe that counts executions on the base and on the head, not by reasoning.

6. **Give each fresh comment one verdict.**

   | Verdict | When |
   |---|---|
   | **Confirmed** | The claim is correct and the suggested fix works as it is. |
   | **Partial** | The claim has merit, but the fix is wrong or incomplete. Propose an adjusted one. |
   | **Refuted** | The claim is incorrect. |
   | **Out-of-scope** | The claim is valid, but its fix leaves the files the PR touches, needs a product or API decision, or deserves its own review. Defer it to a follow-up. |

   A valid claim whose fix stays in the files the PR touches, under the PR's own checks, is Confirmed or Partial, even when it predates the PR or sits beside its intent.

7. **Report** in this structure, in the language of the user's request:

   - **PR summary**: title, head SHA, and the counts of fresh, stale, resolved, and noise comments.
   - **Comment matrix**, one row per comment that is not noise:

     | # | Author | Location | Claim (short) | Verdict | Action |
     |---|--------|----------|---------------|---------|--------|
     | 1 | `claude[bot]` | `foo.ts:12` | "type is redundant" | Confirmed | inline `Pick<...>` |

   - **Per-comment detail** for each Confirmed or Partial entry: 2 to 3 lines of evidence and a concrete fix draft.
   - **Rejected / deferred comments**: one line each, with the reason.
   - **Recommended actions**, with Confirmed blocking issues first, then Partial, then comments to reject in a reply and bots to re-trigger (such as "tag `@cubic-dev-ai`, its last review is stale on `<sha>`").

### Rules

- When a human reviewer contradicts a bot, give the human's intent more weight and note the bot's disagreement in the report.
- This skill is read-only. Fixes happen in a follow-up step.
