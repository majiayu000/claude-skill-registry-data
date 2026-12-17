---
name: speeding-up-ci
description: Use after a CI-related PR (one that touches .github/ or has a "ci" title prefix) is merged, when the ci-pr-merged hook says so, or when asked to speed up CI / harden GitHub Actions workflows with zizmor. Produces one follow-up PR; never merges it.
---

# Speeding up CI (+ zizmor hardening)

A CI-related PR just landed on `main`. Open **one follow-up PR** that makes CI faster and keeps the workflows zizmor-clean. Stop at PR creation — the user decides on the merge.

## 1. Branch from fresh main

Follow `.claude/rules/git-workflow.md`:

```bash
git fetch origin main
git worktree add .worktrees/ci-speedup-<topic> -b ci/speedup-<topic> origin/main
```

Never stack this on the PR that triggered it.

## 2. Measure before changing anything

```bash
gh run list --workflow ci.yml --branch main --status success --limit 10 \
  --json databaseId,createdAt,updatedAt
gh run view <id> --json jobs --jq '.jobs[] | {name, startedAt, completedAt, steps: [.steps[] | {name, startedAt, completedAt}]}'
```

Write down the slowest jobs and steps (wall clock and the critical path). Every change in the PR must name the step it shortens.

## 3. Pick speed-ups (cheapest first)

| Candidate | Check |
|---|---|
| Caching | pnpm store (`actions/setup-node` `cache: pnpm`), cargo (`Swatinem/rust-cache`), electron / electron-builder caches |
| Skipping work | `paths` / `paths-ignore` filters, `concurrency` with `cancel-in-progress` for PRs |
| Parallelism | Split independent jobs (lint / typecheck / test) so they run side by side; drop needless `needs:` |
| Install cost | `pnpm install --frozen-lockfile --prefer-offline`; filter to the packages a job needs |
| Runner cost | Do **not** add mac/win runners to PR CI. `platform-smoke` stays `workflow_dispatch` only |

If no change is worth it, don't make one. Write the measurements in the PR or as an issue instead.

## 4. zizmor (always, even if nothing got faster)

Run in online mode so that `ref-version-mismatch`, `impostor-commit` and the other online-only audits run too:

```bash
GH_TOKEN="$(gh auth token)" zizmor --format plain .github/workflows
```

- The exit code is non-zero when there are findings. Look at the summary line (`N findings ... 0 high`).
- Fix every finding in the workflows you touched, and every high finding anywhere.
- Typical fixes: pin actions by full SHA with a correct `# vX.Y.Z` comment, `permissions: {}` at the top level and per-job least privilege, `persist-credentials: false` on `actions/checkout`, move `${{ }}` expressions out of `run:` into `env:`.
- Suppress a finding only with an inline `# zizmor: ignore[<audit>]` and a one-line reason.

## 5. Verify and open the PR

```bash
pnpm lint && pnpm typecheck
GH_TOKEN="$(gh auth token)" zizmor --format plain .github/workflows
```

Push, open the PR with a `ci:` title, and wait for CI to pass. The PR body must contain:

- a before/after table of the steps you changed (from step 2 and from this PR's own CI run)
- the zizmor summary line before and after

Report the PR URL to the user. **Do not merge.**
