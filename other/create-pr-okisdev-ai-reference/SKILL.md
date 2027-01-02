---
name: create-pr
description: create or open a GitHub pull request (PR) from the current branch with a title and body that follow the repo's conventions and the user's writing style
argument-hint: "[base-branch | --base <branch>] [--draft] [--cwd <path>]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "(not a GitHub repo or gh unavailable)"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`
Base branch (the repo default; step 1 replaces it when the arguments name a base): !`out=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); echo "${out:-main}"`
Remote status: !`git status --short -b | head -1`
Existing PR: !`gh pr list --head "$(git branch --show-current)" --state open --json url -q '.[0].url // "(none)"' 2>/dev/null || echo "(none)"`
Commits: !`b=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); b=${b:-main}; git log --pretty='%h %s' "$(git merge-base HEAD "$b")"..HEAD 2>/dev/null || echo "(none or base not found)"`
Diff stat: !`b=$(git symbolic-ref refs/remotes/origin/HEAD 2>/dev/null | sed 's@refs/remotes/origin/@@'); b=${b:-main}; git diff --stat "$(git merge-base HEAD "$b")"..HEAD 2>/dev/null || echo "(none or base not found)"`
Recent merged PRs (style reference): !`gh pr list --state merged --limit 8 --json number,title --jq '.[] | "#\(.number) \(.title)"' 2>/dev/null || echo "(none)"`
Repo PR template (if present): !`for p in .github/pull_request_template.md .github/PULL_REQUEST_TEMPLATE.md docs/pull_request_template.md PULL_REQUEST_TEMPLATE.md pull_request_template.md; do [ -f "$p" ] && { echo "--- using: $p ---"; cat "$p"; exit 0; }; done; echo "(no template found)"`

## Instructions

**The one rule: the PR reads as if the user wrote it**, backs every verified claim with the command that proved it, and says nothing about how it was made. Open the closer of [examples/fix.md](examples/fix.md) and [examples/feature.md](examples/feature.md) before composing, and check the draft against [examples/rejected.md](examples/rejected.md).

Start without asking.

### Process

1. **Settle the directory and the base** from `$ARGUMENTS`.
   - `--cwd <path>` names the repository or worktree to act in: rerun the Context probes there with `git -C <path>` and with `gh` run from `<path>`, and run every git and gh command there.
   - The base is `--base <branch>`, or a leading token that is not a flag and names a branch. When it differs from the `Base branch` probe, rerun Commits and Diff stat against it, and use it in the guards below.

2. **Run the guards.**
   - Abort if the current branch is the base or default branch. Move the authorized work onto a feature branch first (`integrate-branch` when installed), preserving staged and unstaged changes.
   - Abort if no commits exist between the branch and the base.
   - Abort if any commit subject matches `/^(WIP|wip:?|fixup!|squash!)/i`, and suggest `/commit-changes` to tidy the branch's commits. With `--draft`, proceed instead.
   - Warn and continue if the tree has uncommitted changes (they will not be in the PR), or if the branch is behind the base or contains merge commits.

3. **Check for an existing PR.** If `Existing PR` above is a URL, print it and stop without creating another.

4. **Push** with `git push -u origin HEAD` if the branch has unpushed commits.

5. **Compose the title and body.** With a repo PR template above, use it verbatim and fill in its placeholders. Delete a section that asks about AI or tool use whole and never fill it, because the rule against tooling traces outranks the template. Without a template, follow [references/body-format.md](references/body-format.md).

6. **Create the PR and print its URL**: `gh pr create --head <current branch> --repo <Repository probe> --title <title> --body "$(cat <<'EOF' ... EOF)"`.
   - Always pass `--head` and `--repo`, because in a checkout with several remotes gh cannot tell where the branch was pushed and stops with "you must first push the current branch". For a branch pushed to a fork, use `--head <fork-owner>:<branch>`.
   - Add `--base <base>` only when step 1 took a base from the arguments, and `--draft` only when it was passed.
   - Add a reviewer, label, or milestone only when the user explicitly asked.

### Title format

- Start with a conventional commit type. When the commits mix types, pick the most user-facing one: `feat` > `fix` > `perf` > `refactor` > `docs` > `chore` > `test` > `build` > `ci`.
- Add a scope `(name)` only when the change is confined to one package or app, using its short slug (`react-ai-sdk`), not the full `@org/...` name. Match the shape of `Recent merged PRs` above.
- Keep the full title under 72 characters. A PR that bundles several changes names its headline change and folds the rest into `and fixes`, never a comma list of features.

### Style

These rules apply to the title and the body, and to the prose inside a repo template.

- **Casing**: a casing rule the repository writes down for PR prose (`AGENTS.md`, `CONTRIBUTING.md`) wins. Otherwise write lowercase, headings included, except proper nouns (`React`, `GitHub`), acronyms (`API`, `URL`), and case-sensitive code identifiers.
- **Dashes**: never use an em dash, an en dash, or a hyphen as sentence punctuation. Break thoughts with a period, semicolon, comma, or parentheses.
- **Line breaks**: each paragraph and each bullet stays on one line, however long it gets.
- **No trace of tooling**: no session links, tool `Co-Authored-By` trailers, or generated-by lines.
