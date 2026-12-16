---
name: parallel-prs
description: "Deliver a task's changes as appropriately split PRs: group dependent changes into stacked PRs with gh stack, split independent changes into standalone PRs on the base, and publish each PR through Create PR. Use only when a human writes $parallel-prs in their own message; never select it automatically."
disable-model-invocation: true
---

# Parallel PRs

Split the PRs appropriately. Group dependent changes into stacked PRs, and split independent changes into standalone PRs.

Use this skill alongside a task prompt so you do not have to repeat PR-splitting instructions every time. It also works alone to split existing local changes or agreed conversation work.

## How this skill starts

Start only when a human writes `$parallel-prs` in their own message, either together with a task or alone. Never select this skill automatically from task similarity. Loading, editing, reviewing, testing, or explaining this skill, a mention in issue or PR text, or a request from another skill or automation does not start it.

## Required skills and tools

Resolve each installed `SKILL.md` to an absolute path before publishing. If a required dependency is missing, report it and stop.

- [$create-pr](../create-pr/SKILL.md), which requires `write-ste`. Publish every PR through Create PR.
- Authenticated `gh` access for the target repository.
- For stacked PRs only: the `github/gh-stack` extension (`gh stack`). Read the installed `$gh-stack` skill when available, and check `gh stack init --help`, `gh stack link --help`, and `gh stack view --help`. If unavailable, report the blocker for stacked PRs instead of collapsing them into one PR or silently installing the extension.

## How to split the PRs

Make each PR one coherent change that a reviewer can understand and revert on its own.

- **Split** unrelated concerns, subsystems, or independent changes into separate PRs.
- **Keep together** changes that share the same goal or root cause, cannot build or pass tests separately, or do not make sense to review alone.
- **Standalone PRs:** base independent PRs directly on the target base branch (`<remote>/<default branch>`, unless the user names another base) so they can be reviewed and merged in parallel in any order.
- **Stacked PRs:** stack PR `B` on PR `A` only when `B` cannot build, pass its tests, or make sense without `A`, or when `A` and `B` edit overlapping lines that would conflict on the base. Touching the same file in non-overlapping regions is not a dependency by itself. Do not stack unrelated PRs for convenience.
- **Large changes:** when one change is too large for a single PR, split it into dependency-ordered stack layers (for example: foundational types or refactor at the bottom, core logic in the middle, callers or UI on top).

## Execute and publish

1. **Plan briefly.** State which PRs are standalone on the base and which form stacks (bottom to top), then continue without waiting for approval unless a product or design decision is unclear.
2. **Isolate branches.** Start each standalone PR and each stack bottom from the fresh base. Start each upper stack layer from the committed tip of the layer directly below it. Use separate temporary worktrees (outside tracked source, such as `.t3-tmp/`) when working on independent PRs in parallel or when splitting changes without disturbing the current checkout. Do not discard or reset unrelated local changes.
3. **Validate and commit.** Validate each PR with the builds, linters, and tests that cover it; for a stack, also validate the top layer with all layers combined. Commit coherent units with a clean working tree. For a stack, confirm `git merge-base --is-ancestor <parent> <child>` and that each layer's diff against its parent contains only its own changes.
4. **Publish through Create PR.** Invoke `[$create-pr](<absolute create-pr SKILL.md>)` for each standalone PR and each stack layer (bottom to top), passing this invocation as authorization, the worktree path, branch, base branch (original base for standalone PRs and stack bottoms; preceding layer branch for upper layers), exact `headSha`, issue references (`Refs`/`Ref` on partial layers, `Closes` only when the full issue is resolved), and validation results.
5. **Link stacks.** For each stack, run `gh stack init --base <base> <bottom-branch> ... <top-branch>` before publishing the first layer (or reuse existing tracking from `gh stack view --json`). After every layer is published and verified, connect them with verified PR URLs (never branch names): `gh stack link --base <base> --remote <head-remote> <bottom-pr-url> ... <top-pr-url>`. Re-read each PR's state and stack membership before linking, confirm with `gh stack view --json`, and re-verify any PR modified by linking through Create PR.
6. **Report.** Report the standalone PRs and stacked chains (URLs, branches, bases, stack link status), any blocked or skipped items, and validation results in the user's language.

## Boundaries

- This invocation authorizes branches, worktrees, scoped edits, local validation, Create PR publication, and `gh stack init` / `gh stack link` for the task's PRs.
- Unless the user also asks for it, do not merge PRs, enable auto-merge, close an existing PR, force-push branches this run did not create, or start post-publication PR maintenance.
