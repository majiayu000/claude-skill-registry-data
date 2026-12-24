---
name: review-before-push
description: Use when the user says "/ecx:review-before-push", "/review-before-push", "review before I push", "check my outgoing changes", or "get a second opinion on this diff". Runs Claude Code's /code-review and Codex's review on the outgoing range, then checks each finding before reporting.
---

# /ecx:review-before-push

Two first-party reviewers do the reading; this skill adds what neither does: push-safety checks, and one verified list from both.

1. **Range.** Find HEAD and the push target: the user's target, else the upstream, else the repo's default PR base. Show `<base>..HEAD`. If the remote ref may be stale, `git fetch` it when that is in scope, or say so.
2. **Push-safety checks** (the reviewers skip these):
   - staged and unstaged work that will stay local (`git status --short`);
   - secrets or private files in the outgoing range (`git diff <base>..HEAD` for keys, tokens, `.env`, credentials);
   - the repo's own checks: run its test and lint commands and record the exact results.
3. **Claude's review.** Run `/code-review medium <base>..HEAD`, and `/security-review` too when auth, input handling or secrets are touched. From Codex, run `claude -p "/code-review medium <base>..HEAD"` instead.
4. **Codex's review.** With the user's OK to send the diff to the other model: `codex review --base <base> -` with the evidence prompt from section 1 of [Cross-model review](../../../docs/cross-model-review.md) on stdin. (The Codex plugin's `/codex:review` runs the same reviewer, but only the user can type it.) Codex runs the same command. Only if the `codex` command doesn't exist, fall back to agent mail: `python3 <ecx>/agent-sync/sync.py send --from <you> --to <reviewer> --thread review-<branch> -`.
5. **Reconcile.** Check every finding against the code or a test before reporting it. Sort into: confirmed (with evidence), unsupported (could not reproduce), and disagreements between the two reviewers. A reviewer saying "looks good" is not evidence.

## Output

```text
Range: <base>..<HEAD>
Confirmed: <highest severity first, each with file:line, consequence and evidence, or none>
Unsupported / disagreements: <finding, which reviewer, why it did not hold>
Checks: <commands and results>
Local-only changes: <staged and unstaged summary, or none>
Verdict: <ready to push / fix before pushing / verification incomplete>
```

## Rules

- Read-only unless the user asks for fixes. Push only when separately authorized.
- Report checks that were skipped or unavailable, and a reviewer that could not run.
- For a gate that loops until both models agree, point to the Codex plugin's review gate rather than building one here.
