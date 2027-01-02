---
name: pr-description
description: Use when the user says "/ecx:pr-description", "/pr-description", "draft the PR body", "write a PR description", or "summarize this branch for reviewers".
---

# /ecx:pr-description

1. Find the target repo, head and base. If a PR already exists (`gh pr view --json baseRefName,headRefName,body`), honor its base and preserve the author's text unless edits were requested. Find the template in this order and stop at the first: `.github/pull_request_template.md`, `.github/PULL_REQUEST_TEMPLATE.md`, then a single file in `.github/PULL_REQUEST_TEMPLATE/`. If that folder holds several, ask which.
2. Review the complete outgoing diff, commit list and actual check results. Use relevant ECX handoff and cross-model review messages to locate evidence, then verify it in code or the check output. Identify what reviewers should check and what is out of scope.
3. Draft a short verb-led title and fill the repo template. When no template exists, use the default body below. Add migration, rollout and risk details only if applicable. Cite exact issue numbers when verified and link only issues genuinely resolved.
4. Provide copy-ready Markdown. Publish only when explicitly asked, for the named repo and branch: `gh pr create --draft --title <title> --body-file <file>` for a new PR, `gh pr edit <n> --body-file <file>` for an existing one.

## Output

```markdown
Title: <imperative title>

## Summary
<what changed and why>

## Verification
- <command or CI check and actual result>

## Reviewer notes
<where to start, or None>

## Risk
<what could break and how far, and whether it is easy to undo or one-way, or None>
```

## Rules

- Distinguish checks passed, skipped, pending and not run.
- Exclude private notes, credentials and unrelated diffs.
- Preserve the repo's terminology and avoid release claims for a draft PR.
