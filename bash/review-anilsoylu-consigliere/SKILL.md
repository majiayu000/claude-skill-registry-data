---
name: review
description: >-
  Review a finished diff: tier check, one reviewer, findings routed. For "review this", "review the branch", "review
  before the PR".
---

# Review

One pass. One reviewer. No step runs twice.

## Steps

Terms: **root** is the session running this skill. **The verifier** is the repo's own checks for the change (tests,
typecheck, lint, whatever its CI runs). Some permission setups block `$(…)` and `>` in root's shell, which is why the
steps below paste the sha and use `Write`. **`<skill-dir>`** is the folder holding this SKILL.md
(`~/.claude/skills/review` for a Claude Code user install, `.agents/skills/review` for most other agents).

1. **Tier.** `git fetch origin`, then `git merge-base origin/<default-branch> HEAD`, and paste the sha:

       node <skill-dir>/review-tier.mjs . <sha>

   `none` or `medium` → **stop, no review.** The verifier and root's own diff read cover
   those. Escalate the tier with a stated reason; never downgrade it.

2. **Scope.** Root runs `git diff <merge-base>...HEAD` and keeps the output. That diff is the
   review. Nothing else is in scope — not the working tree, not adjacent files, not the plan
   behind the change.

3. **Review.** Spawn `reviewer` fresh, once. No `reviewer` agent installed? Spawn a general-purpose
   subagent whose prompt opens with the body of `reviewer.md` (this folder) and tell it to stay read-only. An agent with no subagents
   reviews in a fresh pass of its own, with `reviewer.md` as its rules and only the inputs below. **Paste the diff text into the prompt** —
   `reviewer` has `Read, Grep, Glob` and no Bash, so it cannot fetch the diff itself, and a
   reviewer handed only a command reconstructs the wrong change from the working tree. Name
   the repo root so it can open the files around the hunks. Give it the user's request in
   one sentence — verbatim when the request is one sentence, otherwise root's one-sentence
   restatement of what was asked and not why — and the tier, and no rationale: a judge that
   has read the justification anchors to it. The requirement is not the rationale; without
   it a correct diff that does the wrong thing ships. It answers in the two sections
   `reviewer.md` fixes: `1. Correctness` (`C1, C2…`) and `2. Simplification & naming`
   (`S1, S2…`), each finding labelled `[ADOPT]` (blockers) or `[NOTE]`.

4. **Lint the review.** `Write` the diff and the findings — `[{id, label, severity, file, line, text}]`,
   plus `cause: "file:line"` for a finding on unchanged code that the change breaks — to
   `/tmp/review/`, then:

       node <skill-dir>/review-lint.mjs /tmp/review/diff.patch /tmp/review/findings.json

   It reads the shape of the review and never the code: IDs, labels, severities, caps, and
   whether every cited path is in the diff that was handed over. It reports and exits 0. A mismatch is yours to
   judge and never goes back to the reviewer.

5. **Route.** A `fork` fixes every `[ADOPT]`, citing each by ID. Root re-runs the verifier,
   and a green run closes the finding — nothing re-reviews the fix. **Write** `[NOTE]`
   findings, by ID and severity, under `## Found while working` in the PR body
   (`pr-update`), or in the final reply when there's no PR; a follow-up nobody wrote down is
   a finding nobody made.

6. **Stop.** Once the verifier is green, nothing short of a new `[ADOPT]` reopens the tree.

Record the model, the effort and the agent type beside the findings. Change the contract and an
unpinned count cannot tell you whether the diff moved or the judge did.

## If something fails

| Failure | Fix |
|---|---|
| `git merge-base` fails: no `origin/<default-branch>` | `git fetch origin`. With no remote, use the local default branch. |
| `review-tier.mjs` can't run (no `node`) | Choose the tier by hand from the diff's size and touched paths, and say the script didn't run. |
| The diff is too large to paste into the prompt | Stop and ask the user to split the branch. Never hand the reviewer a summary instead of the diff. |
| `review-lint.mjs` flags a path that is not in the diff | Drop or downgrade that finding yourself. It never goes back to the reviewer. |
| The verifier is red after the fork's fix | Give the fork the failing output and have it fix that. Nothing re-reviews. |
| The repo has no verifier | Run what exists (build, typecheck) and write in the PR body that the change has no automated check. |

## Why one pass

A reviewer asked for findings returns findings, so a second review of the same tree produces
a second set. What closes a review is the green verifier, not the reviewer running out of
things to say.
