---
name: gh-author-pr
description: Draft GitHub pull request titles and descriptions using repo templates and rules first, falling back to the standard problem-first format. Use whenever drafting, opening, or updating a PR.
disable-model-invocation: false
resources:
  - https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
metadata:
  group: github
  source: t3dotgg/tstack
  license: MIT
---

# Author a Pull Request

Read-only authoring workflow for GitHub pull request titles and descriptions. Use it whenever drafting, creating, or updating a PR through any mechanism (`gh pr create`, host PR tools, `/gh-create-pr`, or `/ship-it`). This skill produces the PR title, body, and preflight checks; it does not commit, push, create, or edit a PR on its own.

## 1. Resolve format precedence

Always select the PR format from most specific to most general so fork contributions and repository conventions are respected:

### Priority 1: GitHub PR templates (target repository, then organization)

Check the target repository first. When working on a fork targeting an upstream repository, check the upstream target repository rather than only the fork:

1. Search the repository checkout for GitHub's standard PR template locations:
   - `.github/pull_request_template.md` or `.github/PULL_REQUEST_TEMPLATE.md`
   - `pull_request_template.md` or `PULL_REQUEST_TEMPLATE.md`
   - `docs/pull_request_template.md` or `docs/PULL_REQUEST_TEMPLATE.md`
   - `.github/PULL_REQUEST_TEMPLATE/*.md` (choose the template that best matches the PR type, such as bug fix, feature, or docs)
2. If no local template exists and `gh` is authenticated, check the target repository (for forks, the parent repository) and then the target organization's `.github` community health repository (`<target-owner>/.github`) for a default PR template:

   ```bash
   TARGET_REPO=$(gh repo view --json parent,nameWithOwner -q '(.parent.nameWithOwner // .nameWithOwner)' 2>/dev/null)
   TARGET_OWNER="${TARGET_REPO%%/*}"
   for path in \
     .github/pull_request_template.md \
     .github/PULL_REQUEST_TEMPLATE.md \
     pull_request_template.md \
     PULL_REQUEST_TEMPLATE.md \
     docs/pull_request_template.md; do
     gh api "repos/${TARGET_REPO}/contents/${path}" --jq '.content' 2>/dev/null | base64 -d && break
   done
   ```

   If the target repo check finds nothing, check `repos/${TARGET_OWNER}/.github/contents/.github/pull_request_template.md` and `repos/${TARGET_OWNER}/.github/contents/pull_request_template.md` (plus `.github/PULL_REQUEST_TEMPLATE`). If `gh` is unauthenticated or offline, do not block; continue to Priority 2.

When a GitHub PR template is found, keep its headings, required fields, and checklists intact. Fill every applicable section accurately and mark non-applicable checklist items honestly rather than deleting required sections.

### Priority 2: Repository-specific rules and overrides

Check repository guidance and explicit user instructions for PR title or body rules:

- Instruction files: `AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `.github/CONTRIBUTING.md`
- Commit and title tooling: `.versionrc`, `commitlint` config, or recent merged PR titles on the target base branch when no explicit convention is documented
- Explicit user overrides in the current conversation

When both a GitHub PR template (Priority 1) and repository-specific rules (Priority 2) exist, satisfy both: use the template's body structure while enforcing every repository rule (such as title format, issue-linking syntax, or punctuation bans). If repository rules define a custom PR body layout without a GitHub template, follow the repository's layout.

### Priority 3: Fallback default format

When neither a GitHub PR template nor repository-specific body rules define the PR description format, read [pr-format.md](resources/manual/pr-format.md) and follow its complete template (`_tl;dr_`, `## Summary`, `## Feature Diff` table with emoji legend, optional GitHub admonition, and collapsible `## Details` for larger PRs).

If a repository overrides only the **title** format (for example ticket-key prefixes instead of Conventional Commits) and defines no body template, use the repository's title format together with the fallback body template from [pr-format.md](resources/manual/pr-format.md).

## 2. Summarize verified changes against the target base

Derive the title and body from the actual diff and commit log against `BASE_REF`, excluding lockfile noise:

```bash
git diff "$BASE_REF"...HEAD --stat -- ":(exclude)*.lock" ":(exclude)package-lock.json" ":(exclude)pnpm-lock.yaml"
git log "$BASE_REF"..HEAD --oneline
```

Include only behavior, checks, and test results actually verified on the current branch.

## 3. Apply render-safe Markdown and preflight checks

Before returning or publishing the drafted title and body:

- **Escape pipes in Markdown tables:** Escape every literal `|` inside table cells as `\|` (including inside inline code spans such as regexes or union types like `` `(^\|/)resources/auto/` ``) so GitHub does not split columns mid-cell.
- **Render Markdown inside `<details>`:** Leave a blank line immediately after `</summary>` so GitHub renders headings, lists, and code blocks inside collapsible sections.
- **Label and space code fences:** Declare a language tag on every fenced code block and surround every fence with blank lines.
- **Keep PR bodies free of comment chrome:** Omit comment attribution callouts (those belong only on comments via `/gh-pr-comments`) and omit `Created with <model>` footers.
- **Run secret and private-detail preflight:** Scan the final title, body, quoted snippets, command output, and links for API keys, tokens, credentials, internal URLs, private hostnames, or machine-local paths (follow `/gh-pr-comments` for the full checklist when installed). Redact or stop and ask the user if any sensitive detail is present.
- **Use a temp file for CLI publishing:** When passing `--body-file` to a CLI tool, write the body outside the working tree (`PR_BODY="$(mktemp -d)/PR_DESCRIPTION.md"`) and delete that temporary directory after publishing.

## Completion criteria

- Format precedence resolved in order: target repo/org GitHub PR templates, then repo-specific rules and overrides, then fallback [pr-format.md](resources/manual/pr-format.md).
- Title and body derived from verified branch diffs and tests, with no unverified claims.
- Rendered Markdown validated (escaped table pipes, blank line after `</summary>`, labeled code fences, no attribution callouts or model footers) and scanned for secrets and private paths.

> Adapted from [t3dotgg/tstack](https://github.com/t3dotgg/tstack) (MIT).
