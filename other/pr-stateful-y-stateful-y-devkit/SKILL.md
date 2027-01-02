---
name: pr
description: 'Create a branch (if needed), commit all changes, push, and open a GitHub Pull Request. Use when user says "/pr", "open a PR", "create a pull request", "submit for review", or wants to push changes and open a PR in one step.'
license: MIT
---

# PR: Branch, Commit, Push, and Open Pull Request

Create a new branch if on the default branch, commit staged/unstaged changes, push, and open a PR with a title and description matching the repository conventions.

## Workflow

### 1. Determine repository context

```bash
# Get current branch and default branch
git branch --show-current
git remote show origin | grep 'HEAD branch' | awk '{print $NF}'

# Get remote URL to determine owner/repo
git remote get-url origin
```

Parse `owner` and `repo` from the remote URL (handles both SSH and HTTPS formats).

### 2. Detect PR title conventions

Check existing merged PRs or branch naming to infer the title format:

```bash
# Check recent PR titles via gh CLI (if available)
gh pr list --state merged --limit 5 --json title 2>/dev/null || true
```

Common patterns to detect and follow:
- **Conventional Commits**: `feat: add X`, `fix: resolve Y`, `refactor: extract Z`
- **Imperative mood**: `Add retry logic`, `Fix null pointer`
- **Ticket prefix**: `[PROJ-123] Add feature`

If a pattern is detected, follow it. Otherwise default to conventional commit style.

### 3. Check for PR template

```bash
# Look for PR template in standard locations
for f in .github/PULL_REQUEST_TEMPLATE.md .github/pull_request_template.md docs/pull_request_template.md; do
  [ -f "$f" ] && cat "$f" && break
done
```

If a template exists, fill it in with relevant content from the diff. Keep it minimal and accurate.

### 4. Create branch if needed

If the current branch is the default branch (main/master), create a new branch:

```bash
current=$(git branch --show-current)
default=$(git remote show origin | grep 'HEAD branch' | awk '{print $NF}')

if [ "$current" = "$default" ]; then
  # Derive branch name from the change type and scope
  # Examples: fix/stale-observation-state, feat/add-retry-logic, refactor/extract-utils
  git checkout -b <type>/<short-description>
fi
```

Branch naming: `<type>/<kebab-case-description>` derived from analyzing the diff.

### 5. Stage and commit

```bash
# Check if there are uncommitted changes
git status --porcelain
# Check if the project tracks review reports
git ls-files reviews/
```

If there are staged or unstaged changes, take the folder this skill was loaded from, make it an absolute path, read `../git-commit/SKILL.md` from it, and follow its workflow to commit all of them, except this review output:

- **Reports**: when `git ls-files reviews/` prints nothing, leave out untracked files under `reviews/`. The `qa` and `pr-review` skills write their reports there, and a report is committed only in a project that tracks that folder.
- **Checkpoints**: never commit `reviews/.qa-checkpoint.json` or `reviews/.pr-review-checkpoint.json`. They hold findings that nobody verified.

The request to open a PR is the instruction to push.

If there are no other uncommitted changes, skip this step. If the branch then holds no commit that the default branch lacks, stop and tell the user that there is nothing to open a PR for.

### 6. Push

```bash
# Push and set upstream if needed
git push --set-upstream origin "$(git branch --show-current)"
```

### 7. Open the Pull Request

```bash
gh pr create --draft --base <default branch> --head <branch> --title "<title>" --body-file <file>
```

- **title**: Matches the detected convention. Under 72 characters.
- **body**: The filled PR template if one exists, otherwise a concise summary. Write it to a file, so that quoting cannot change it.
- **draft**: On by default. Drop `--draft` only when the user explicitly asks for a ready-for-review PR.

### 8. Report result

After the tool returns, report:
- PR number and URL
- Target base branch
- Title used
- Draft status (note that it opened as a draft, and how to mark it ready)
- Review output left out of the commit, if any

## Title Generation Rules

Write the title as the first line of a git-commit message, unless the repository's recent PRs show another pattern.

## Body Generation Rules

1. If a PR template exists, fill in its sections:
   - **Description**: 1-2 sentence summary of what and why
   - **Type of Change**: Check the relevant box
   - **Motivation/Context**: Brief explanation, link issues if applicable
   - **Checklist**: Check items that apply
2. If no template, write a minimal body: 1-3 sentences describing the change

## Safety

- NEVER force push
- NEVER push to the default branch directly
- NEVER skip pre-commit hooks (run them if available before committing)
- If on a shared branch (not created by this workflow), ask before pushing
- If the branch already has an open PR, inform the user and ask whether to update it or create a new one
