---
name: triage-backlog
description: Sort a repository's open issues and pull requests into batches (close now, fix now, needs a decision, follow-up), then work through the approved batches one by one, when asked to go through the whole backlog or to take the next batch.
argument-hint: "[issues|prs|all] [--label <name>] [--admin] [--approve] [next]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
My login: !`gh api user --jq .login 2>/dev/null || echo "unknown"`
Open issues and PRs: !`out=$(gh api 'repos/{owner}/{repo}' --jq .open_issues_count 2>/dev/null); echo "${out:-unknown}"`

## Instructions

**The one rule: every open item lands in exactly one batch with the evidence that put it there, and a batch the user approved runs to its end without being asked about again.** The bar is one plan the user can approve in a single reply. Open [examples/plan.md](examples/plan.md) before presenting a plan, and check the plan against [examples/rejected.md](examples/rejected.md).

### Process

1. **Parse `$ARGUMENTS`.** The scope is `issues`, `prs`, or `all` (the default), with an optional `--label` filter.
   - `--admin`, `--approve`, and a merge method carry to every merge. A flag or instruction the user gave once ("same steps as before") stays in force for every later batch, so write it into the plan file.
   - On a bare `next`, or an ask for the next batch, read the plan file and continue at step 7. The file, not the conversation, holds the state.

2. **Read how the repository decides**: `AGENTS.md`, `CONTRIBUTING.md`, and the maintainers' review comments on the last 20 merged PRs.

3. **List everything in scope** in two calls:

   ```bash
   gh issue list --state open --limit 500 --json number,title,labels,author,createdAt,updatedAt,comments
   gh pr list --state open --limit 200 --json number,title,author,isDraft,headRefName,baseRefName,labels,mergeable,reviewDecision,isCrossRepository,maintainerCanModify,createdAt,updatedAt,closingIssuesReferences
   ```

   - A list that returns exactly its limit was cut off. Raise the limit until the lists together reach the Context count, or ask the user to narrow the scope. Never plan on a partial list.
   - Judge an issue together with the PRs that claim it, through closing references and `#N` mentions in PR bodies.

4. **Give every item exactly one disposition**, after telling the user the item count and a time estimate. Work in parallel read-only passes, with `verify-issue` for an issue and `verify-pr` for a PR when installed.

   | Disposition | When | The plan carries |
   |---|---|---|
   | **close now** | It is already fixed, a duplicate, not reproducible on the current default branch, or out of the repository's stated scope, or it is a PR that was superseded or abandoned. | The commit, PR, or original issue that settles it, and a drafted reply. |
   | **fix now** | The fix needs no product or API decision and fits one reviewable PR. | For a contributor PR, whether its branch is pushable. When it is, the fix lands on that branch. |
   | **needs a decision** | Only the owner can make the product, API, or naming choice. | One question with the options and a recommendation. The item never runs on a guess. |
   | **follow-up** | It is real but larger than one PR. | The scope a follow-up would need. |

5. **Batch the plan.** Batch 0 is every close now item. In later batches, group fix now items that touch the same files or subsystem into one PR, and keep independent items as separate PRs. Order batches by value to users over risk, and size each so that all its PRs can be shipped in one sitting.

6. **Write the plan to a file in the scratchpad and present it** with the file's full path, so that a new session can be pointed at it. The file holds the scope, the carried flags, and every item with its disposition, evidence, batch, and status. Present one table per batch, the drafted closure replies, and the decision questions together at the end. Stop once for approval of the whole plan; the user may move items between batches in that reply.

7. **Run the approved batch**, with independent items in parallel in their own worktrees.
   - A close now item: post its reply (`draft-reply` when installed) and close it.
   - A fix now issue: fix it in a task worktree and ship it (`ship-pr` when installed) with the carried flags.
   - A fix now contributor PR: take it over on its branch (`adopt-pr` when installed), approve it (`approve-pr` when installed), and ship it the same way.
   - Stop only for a red check the batch cannot fix, a reviewer requesting changes, or a decision the plan did not foresee, and keep the rest of the batch moving.

8. **Close out each batch.** List the open items again, because some merge, close, or appear between batches. Update the plan file and classify new items into it; one that needs a decision joins the decision list, not a running batch. Report every item of the batch with its outcome and link, then present the next batch.

### Rules

- Nothing is posted, closed, or merged before the user approved the batch that holds it.
