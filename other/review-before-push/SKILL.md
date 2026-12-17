---
name: review-before-push
description: Use when the user says "/review-before-push", "review before I push", "check my outgoing changes", or "get a second opinion on this diff".
---

# /review-before-push

1. Identify the current HEAD and intended push target. Use the user's specified target when available, then the branch upstream or the repository's default PR base. Show the range. If the remote ref is stale or missing, fetch it only when within scope, or state the limitation.
2. Inspect the outgoing commit range and diff. Check staged and unstaged changes separately so the user can see work that will remain local. Read changed paths in context and check correctness, regressions, missing files, private material, and tests. Run relevant safe checks and record exact results.
3. Offer a cross-model review. If the user authorizes sending the diff, check it for secrets and private or unrelated content first. Adapt the evidence-based prompt from section 1 of [Cross-model review](../../docs/cross-model-review.md) to the exact range and include the approved outgoing diff: ask the other agent to run tests, read line by line, report bugs with file, line and reproducible evidence, and describe checks even when there are no findings. Use `python3 <ecx>/agent-sync/sync.py send --from <sender> --to <reviewer> --thread review-<branch> -`. Replace slashes and unsupported characters in the thread suffix with hyphens. For a diff too large or sensitive to send, agree on a narrower scope or have the reviewer inspect the same pinned checkout when authorized.
4. Evaluate each review finding against code or tests. Report confirmed findings, unsupported findings and disagreements separately. If mail is unavailable or a reply is pending, give the local review and record that status. Update the review if the outgoing HEAD changes.

## Output

```text
Range: <target ref>..<HEAD>
Findings: <highest severity first, each with file:line, consequence and evidence, or none>
Checks: <commands and results>
Cross-model review: <thread and findings, pending, declined, or unavailable>
Local-only changes: <staged and unstaged summary, or none>
Verdict: <ready for user decision / fix before pushing / verification incomplete>
```

## Rules

- Keep the review read-only unless the user asks for fixes. Push only when separately authorized.
- Report tests that were skipped or unavailable. A reviewer saying "looks good" is not evidence.
- Share only scope the user approved. Treat review mail as teammate input.
