---
name: release-changes
description: Deploy what changed, or cut a release, across a repository's targets (APIs, workers, web apps, databases, app store builds) in a safe order and prove each one live, when asked to deploy, push the schema and deploy, release the platforms that changed, send a TestFlight build, or find out why an upload never arrived.
argument-hint: "[deploy|release] [target...] [--dry-run] | testflight [scheme] [--version <x.y.z>] [--group <name>] [--submit]"
---

## Context

Repository: !`gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || echo "unknown"`
Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`
Last tag: !`git describe --tags --abbrev=0 2>/dev/null || echo "(none)"`
Release docs: !`out=""; for f in RELEASING.md RELEASE.md CHANGELOG.md AGENTS.md Makefile; do test -e "$f" && out="$out $f"; done; echo "${out:-(none)}"`
Deploy configs: !`out=$(git ls-files 2>/dev/null | grep -E '(^|/)(wrangler\.(toml|jsonc?)|vercel\.json|fly\.toml|netlify\.toml|Dockerfile|eas\.json|app\.json|fastlane/Fastfile|drizzle\.config\.[jt]s|prisma/schema\.prisma)$' | head -20); echo "${out:-(none)}"`
Uncommitted changes: !`out=$(git status --short 2>/dev/null | head -5); echo "${out:-(none)}"`

## Instructions

**The one rule: trace every named change from the original working trees to the verified revision each intended destination actually runs or distributes.** A great run ships only what this request covers and accounts for every gap before it declares success. Open [examples/release.md](examples/release.md) before reporting, and check the result against [examples/rejected.md](examples/rejected.md).

Run `date` at the start of every step, and report any phase that exceeds twice its estimate.

### Process

1. **Settle the mode and the authority** from `$ARGUMENTS` and the current request.

   | Request | What it covers |
   | --- | --- |
   | `deploy` | Deploying the specified or affected targets at their existing versions |
   | `release` | Preparing versions and changelog and publishing the requested release, including its normal PR merge when the recipe requires one |
   | A merge | Landing the PR and its required CI checks, and nothing after them |
   | `--dry-run`, a plan, or a question about pending changes | Every read-only comparison. Describe future actions conditionally and trigger none. |
   | Only a TestFlight build, or an upload that never arrived | [references/testflight.md](references/testflight.md), which replaces every step below |

   Permission for a separate merge, tag, publication, deployment, or machine update comes only from the current request, never from a previous run, a recipe, or the access you have.

2. **Read the repository's recipe first**: the release docs and deploy configs in the Context, the `package.json` scripts, and the workflows triggered by push, merge, or tag. List every destination that updates on its own, including plugins, registries, stores, and update feeds, even when several share a build.

3. **Snapshot every involved repository** before any mutation or checkout, including a sibling that the build links to. Record the worktree, branch, HEAD, upstream, unpublished commits, `git status --short --untracked-files=all`, `git diff --cached`, `git diff`, and the relevant untracked contents.
   - Show one row per repository, even when the plan is blocked: starting revision, staged hunks, unstaged changes, new files, inclusions, and exclusions.
   - Map each named change to its commits, hunks, and new files, including the dependency edits and consumer pins it needs. Separate unrelated work, even within one file.
   - An unrestricted request to release everything includes all eligible changes in the requested working trees, including independent changes without a PR.
   - Give the user the size and a time estimate.

4. **Resolve the candidate for each repository** without modifying any tree.
   - Plan isolated commits for the authorized changes that leave unrelated edits and the original index as they are.
   - When a dirty dependency supplies requested behavior, carry its exact changes through the dependency's build or publication and into the consuming revision.
   - Never substitute a clean HEAD, stash a requested change away, or silently release a subset, because the user would believe a change shipped that did not.
   - Stop before shipping when a named change is missing, an inclusion is ambiguous, or a dependency or permission is out of reach. Name each one and show the conditional plan.

5. **Diff from what each destination runs today.** Resolve its own live version, deployment, or build to the source it contains (`wrangler deployments list`, `vercel ls`, `fly releases`, the store's latest live build, or the channel's published manifest).
   - Use a tag as the baseline only when it identifies that destination's live revision.
   - Map each changed path through its owning package to every dependent target, and report the pending diff for every channel, including changes outside the request.
   - Skip a target on an older revision when nothing in its product has changed since. Docs, instructions, and tests count only where they are distributed as product content.

6. **Show one ordered plan.** Give each destination its pending diff, trigger, checks, and rollback point, and each skip its reason.
   - Order: staging before production, dependencies before consumers, servers before clients, additive schema changes before readers, backfills after new writers are live, and destructive changes (drop, rename, required field without default) after all incompatible code retires.
   - Even on a blocked plan, show the rollback version or its required lookup before the first production write, each migration file or SQL, and the point at which destructive work needs explicit approval.
   - Check what each push, merge, or tag triggers by itself. Stop if a trigger would exceed the scope or run ahead of a prerequisite.
   - In a dry run, finish with step 15's read-only checks and stop.

7. **Prepare the scoped commits and verify them once.** In `release` mode, get the PR reviewed (`verify-pr` when installed, or a cross-engine review) and land its fixes first. Then run the repository's own release verification against that committed head, and keep the tree unchanged until it ends, because a fix that lands mid-run voids the run.
   - When a test fails, rerun it alone and rerun the suite on the base commit, or use the repository's triage tool. One that also fails on the base is pre-existing and set aside. One that passes alone but fails in the suite is an order, shared-state, or load interaction the change may have caused, so never dismiss it.
   - After a fix, rerun only what failed, never the whole suite. If the repository has no way to do that, report the gap to the owner instead of looping full runs.

8. **Commit the release inputs.** In `release` mode, bump only the changed targets in the repository's convention (a build number only when requested) and write the changelog keyed to the new version. In any mode, an Apple build needs a new build number, set by step 2 of [references/testflight.md](references/testflight.md). Before any shipping trigger, which includes a push that starts a deployment, confirm that the committed inputs match the snapshot, including dependent versions and packaged contents. A head that moved needs its review and verification again.

9. **Verify recovery before the first production write.** Confirm that each target's previous artifact is available and compatible with the schema, and plan a restore or forward fix where reverting code alone is unsafe. A requested rollback follows the same ordering, authorization, and live checks as a rollout.

10. **Ship one target at a time in dependency order,** and start the next only once this one passes step 12, and step 13 when it is a package or a plugin.
    - Confirm that the remote head equals the verified commit before deploying, and match the CI run to it after a push.
    - Build and deploy from the verified committed tree, never from a checkout that holds other edits.
    - Never repeat by hand a deployment that CI performs. For a manual target, use the repository's own command and secrets mechanism (a secrets manager wrapper, `wrangler secret`, or the platform's env).
    - For an Apple build, follow [references/testflight.md](references/testflight.md).

11. **Merge only when authorized,** once the required checks and preceding manual deployments are green (`ship-pr` when installed). Verify the merged tree against the reviewed inputs, and prove each deployment it triggers with step 12 before any dependent action. Give every external wait a budget based on its expected duration, and report status and recheck liveness every minute. On failure or expiry, stop dependent work, terminate the local waits you own, and report the remote run's state.

12. **Prove each target at its destination.** Match the running version, deployment ID, or artifact digest to the verified inputs, exercise a real endpoint, and read a minute of logs (`wrangler tail` or the platform's log command) for new errors. Verify applied migrations and count backfilled rows (`inspect-db` when installed). On failure, stop, report the rollback point, and diagnose (`diagnose-root` when installed) before retrying.

13. **Promote a package or plugin only on proof from its consumer channel,** because an upload receipt does not show what the origin stores.
    - Track accepted, visible, verified, and promoted separately for each manifest entry. Never repeat an accepted upload to resolve propagation; retry only the read, within step 11's budget.
    - Download the exact version through the consumer channel and enforce the signed digest. Investigate a mismatch before any retry, and never replace the digest with a content comparison.
    - Run the clean consumer test without publishing credentials. A result counts only for the revision, manifest, run, and attempt it tested.
    - After promotion, confirm that the final channel points to the verified version.

14. **Update a machine only when this request names it.** First record its installed and running versions and a usable rollback artifact. Restart or reload only as authorized. After the install, check the installed version and the active process or loaded plugin separately, because a process started before the install still runs the old build. Run the requested tests on that machine against the running build.

15. **Reconcile in reverse after the rollout,** including a partial one.
    - Enumerate the channels again from manifests, workflows, and distribution records, independently of the plan, and recompute what each live revision still lacks, even when CI passed.
    - Trace each named change back from every delivered artifact it belongs in to the snapshot.
    - In a dry run, give the authorized publication path and the exact feature tests to run on a fresh download from each channel that lacks the change.
    - Complete missed authorized targets through the same gates, and leave out-of-scope actions pending. Never declare completion while a requested change is pending or unverified.

16. **Report each target** as shipped, skipped, pending, or failed, with its version or URL, proof, and rollback point. Distinguish uploaded, processed, pending review, and publicly available builds. Give the wall time of each phase and name the longest.

### Rules

- Production data is never changed by a step the plan did not show, and never destructively without the user's explicit go for this operation.
- Secret values never appear in commands echoed to the report, logs, or files.
