---
name: upgrade-deps
description: "Upgrade dependency versions and lockfiles across npm workspaces, Python uv projects, and GitHub Actions when asked to bump, upgrade, or update dependencies."
argument-hint: "[major|minor|patch] [--npm|--python|--actions]"
---

## Context

Current branch: !`git branch --show-current 2>/dev/null || echo "(unknown)"`

Uncommitted changes: !`git status --short 2>/dev/null || echo "(unable to read status)"`

JavaScript lockfile: !`for f in pnpm-lock.yaml yarn.lock package-lock.json bun.lock bun.lockb; do if test -f "$f"; then echo "$f"; exit 0; fi; done; echo "(none)"`

Root dependency scripts: !`test -f package.json && jq -r '.scripts // {} | [to_entries[] | select(.key | test("dep|upgrade|update|taze"; "i")) | "\(.key): \(.value)"] | if length == 0 then ["(none)"] else . end | .[]' package.json 2>/dev/null || echo "(none)"`

uv.lock files: !`out=$(find . -name node_modules -type d -prune -o -name uv.lock -print 2>/dev/null | head -20); echo "${out:-(none)}"`

Changesets: !`test -d .changeset && echo "yes (.changeset/)" || echo "(none)"`

Dependabot or Renovate config: !`out=$(find . -name node_modules -type d -prune -o \( -path './.github/dependabot.yml' -o -path './.github/dependabot.yaml' -o -name renovate.json -o -name .renovaterc -o -name .renovaterc.json \) -print 2>/dev/null | head -20); echo "${out:-(none)}"`

GitHub Actions workflows: !`out=$(test -d .github/workflows && find .github/workflows -maxdepth 1 -type f \( -name '*.yml' -o -name '*.yaml' \) -print 2>/dev/null | head -20); echo "${out:-(none)}"`

## Instructions

**The one rule: anything left short of its latest release is named in the report, with evidence from this run.** The user asked for the latest, so a great report accounts for every dependency that is not there. Before writing the report, open [examples/run.md](examples/run.md), and check the draft against [examples/rejected.md](examples/rejected.md).

Never commit; the run ends with a validated, uncommitted tree.

### Process

1. **Read the scope** from `$ARGUMENTS`. The bump level is `major`, `minor`, or `patch`, and defaults to `major`. `--npm`, `--python`, and `--actions` limit the run to those ecosystems.
2. **Check the tree.** If it is dirty, stop with a message. If the current branch is the default branch, run `git checkout -b chore/upgrade-deps` before modifying files.
3. **List the devDependencies that mirror a peer range**, with the command in [references/npm.md](references/npm.md), before any npm bump overwrites them.
4. **Bump the npm dependencies.** When the root `package.json` has the repository's own preview and update pair, such as `deps:check` and `deps:update`, run the preview and then the update. Otherwise follow the taze recipe in [references/npm.md](references/npm.md).
5. **Restore what the bump moved too far**, then install and dedupe again before validation:
   - A package governed by an SDK goes back to the version line that SDK supports, through the matching repin in [references/npm.md](references/npm.md).
   - A devDependency from step 3 that moved past its package's peer range goes back to the newest release inside it, because that pin keeps the package's tests on the major it advertises.
   - A hold stands only on its blocker's newest peer range, read in this run with `npm view <blocker>@latest peerDependencies`. When that range accepts the new major, bump the blocker and drop the hold.
6. **Upgrade Python.** In each directory with a `uv.lock`, run `uv lock --upgrade && uv sync`, then `uv run pytest` when tests exist. Python gets no changeset, because only locked versions change.
7. **Upgrade GitHub Actions**, unless a Dependabot or Renovate configuration exists.
   - Run `ratchet pin .github/workflows/*.{yml,yaml}` first. At the `major` level follow it with `ratchet upgrade .github/workflows/*.{yml,yaml}`; at `minor` or `patch`, with `ratchet update .github/workflows/*.{yml,yaml}`, which stays on the pinned major. Ratchet accepts only relative paths, and changes nothing when one is missing, so drop the extension the repository does not use.
   - `ratchet update` moves an action only within the version its `# ratchet:<action>@<version>` comment names, and skips a SHA whose comment is a plain `# vN`. Before running it, set each comment to the pinned major (`@v4`). At `patch`, undo an update that changed the minor. Without ratchet, write the same SHA and comment by hand.
   - Read the release notes of an action that crossed a major.
8. **Validate** with the repository's own build, lint, and test scripts, and never weaken or delete a failing test to pass.
   - When a package fails after a major bump, rerun the failing command on a worktree of the base. Only when the base passes, pin that one dependency back in its `package.json` and reinstall.
   - Move every config entry that names a bumped package at an exact version (`minimumReleaseAgeExclude`, `allowBuilds`, overrides, patches) to the new version.
9. **Write a changeset** only when `.changeset/` exists. Use the repository's generation script when it has one, and never hand-edit the bump levels it generates. Otherwise find the changed manifests with `git diff HEAD --name-only -- ':(glob)**/package.json'`, skip packages with `private: true`, and write one patch changeset for the rest.
10. **Report each ecosystem**: notable majors, every hold and pin back with its evidence, and every skip with its reason. Include the two groups the tools pass over:
    - Every exact pin that has a newer release, as held or bumped. Taze skips exact pins unless it runs with `--include-locked`.
    - Every version written inline outside a manifest (runtime pins, container images, CLI versions in scripts or workflows), as unmanaged, with its current and latest value.
