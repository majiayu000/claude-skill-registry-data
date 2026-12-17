---
name: pr-description
description: Use when the user says "/pr-description", "draft the PR body", "write a PR description", or "summarize this branch for reviewers".
---

# /pr-description

1. Find the target repo, head, base and PR template. If a PR already exists, honor its base and preserve the author's text unless edits were requested.
2. Review the complete outgoing diff, commit list and actual check results. Use relevant ECX handoff and cross-model review messages to locate evidence, then verify it in code or the check output. Identify what reviewers should check and what is out of scope.
3. Draft a short verb-led title and fill the repo template. When no template exists, use the default body below. Add migration, rollout and risk details only if applicable. Cite exact issue numbers when verified and link only issues genuinely resolved.
4. Provide copy-ready Markdown. Publish or update a PR only when explicitly requested and for the specified repo and branch.

## Output

```markdown
Title: <imperative title>

## Summary
<what changed and why>

## Verification
- <command or CI check and actual result>

## Reviewer notes
<where to start, material risk or follow-ups, or None>
```

## Rules

- Distinguish checks passed, skipped, pending and not run.
- Exclude private notes, credentials and unrelated diffs.
- Preserve the repo's terminology and avoid release claims for a draft PR.
