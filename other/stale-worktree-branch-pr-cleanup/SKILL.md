---
name: stale-worktree-branch-pr-cleanup
description: Sweep a Git repository for stale worktrees, leftover branches, merged branches piling up, and old PRs or MRs. Use for cleanup after parallel agents or a janitor pass. Preview safe removals, apply approved cleanup, and report orphan folders, stale PRs, lagging submodule pointers and deploy drift.
license: MIT
compatibility: Node.js 18+, Git with an origin remote, Windows/macOS/Linux. Optional gh or glab with a saved login for forge checks. No npm dependencies.
---

# Stale worktree, branch and PR cleanup

## When to use

Run a whole-repo sweep after parallel chats finish or whenever old worktrees and branches pile up. The sweep works with any branch naming and can be installed on its own.

## Quick reference

Run from the repository or one of its linked worktrees. Use the full path to this skill's `scripts/` directory.

| To do this | Run |
| --- | --- |
| Preview | `node scripts/sweep.cjs` |
| Apply approved cleanup | `node scripts/sweep.cjs --apply` |
| Preview or apply remote branch deletion | Add `--remote` to the preview and, once approved, to the apply command |
| Use different age limits for this run | Add `--hours N --days N` (defaults to 2 hours and 14 days) |
| Get structured output | Add `--json` |

Start with a preview and show the removals and keep reasons. Apply when the person has authorized cleanup. Remote deletion requires explicit authorization and `--apply --remote` on every run. The setup interview can save that authorization as `remoteBranches: "delete"`. Read [the rules](references/rules.md) for how the sweep establishes merge evidence and handles work in progress.

## What it never does

- Merge, review, close or comment on a PR or MR.
- Delete orphan folders, advance a submodule pointer, or deploy anything.
- Force-remove a worktree or delete protected branches.

## Config

The sweep runs with defaults when `.stale-cleanup.json` is absent. For persistent settings, follow the [setup interview](references/setup.md). Use `node scripts/config.cjs --recommended` to preview settings and `node scripts/config.cjs --validate` to check the saved config.

A configured `deployCheck.command` runs in preview and apply. It must be read-only and print exactly one full commit SHA to stdout.

## Output

The first line gives the totals for removals or proposed removals, kept items, and report-only findings. Each item has a reason. JSON returns `mode`, `status`, `totals` and `items`, including draft and conflict state for stale open PRs and MRs.

| Exit | Meaning |
| --- | --- |
| `0` | Sweep ran |
| `2` | Invalid usage or config, or repository state could not be read |
| `3` | Another sweep holds the repository lock |
| `4` | Fetch or forge failed. Fetch failure stops cleanup. Forge failure allows ancestry-only cleanup. |

When the CLI is missing or logged out, surface the forge diagnostic with its install or login link. Explain any removals already performed before reporting exit `4`.
