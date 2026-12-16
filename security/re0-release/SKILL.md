---
name: re0-release
description: "Walk a pending change through this repo's shipping and releasing checklist end to end, then tag and publish once confirmed. User-invoked: run it when you've decided to ship."
disable-model-invocation: true
---
Ship a release of this repo in one deliberate command: check a pending change against the shipping and releasing checklist, commit it, then tag and publish once confirmed.

## Goal & Workflow
User-invoked only (shipping is a deliberate human decision, so running it decides the local release commit). Calls `sip` if installed, applies commit-economy directly, never calls other user-invoked skills, and asks only before the public tag/push.
1. **Check checklist.** Audit pending diff against root `AGENTS.md`'s Shipping section (except bump and `sip`, handled in steps 2-3); stop and report any gap.
2. **Classify bump.** New skill = minor; fix/docs-only = patch; removed skill without replacement = major. For existing-skill changes, classify by kind (bugfix + its plumbing = patch; new user-reachable capability = minor) and state which case applies.
3. **Taste-test.** Run the **sip** skill and apply findings (skip and note if absent); an item it leaves to the person waits for the step 8 confirmation, and one approved there is committed before the tag.
4. **Bump** `package.json` version per step 2.
5. **Draft commit message.** One bullet per durable change, folding supporting edits in; omit what diff/version already prove; no co-author tag except closing `Co-authored-by` for a carried/squashed human contributor; match local log or use subject + single-line `-` bullets; rewrite rather than append. If existing commits need cleanup, tell the person to run `/re0-git` (never call it).
6. **Commit locally.** Commit the bump with that message, and name in the report the bump, its case, the commit and the one before it, which is its undo.
7. **Write release notes** to gitignored `.re0/release/RELEASE_NOTES.local.md`: one `##` heading naming the release's durable idea (not version); one short present-tense paragraph of what is true now; only earned sections (`### New`, `### Also`, `### The catalog (N skills)` only if roster changed, `### Install` always last as an indented block with `.agents/install-block.md` verbatim); inline `(#123, @handle)` credits; backticked skill names/paths; nothing tag/version already proves.
8. **Confirmation.** Ask before the public tag/push. Sign tag: `git tag -s vX.Y.Z -F .re0/release/RELEASE_NOTES.local.md --cleanup=verbatim`, verify `git tag -v vX.Y.Z`, push `main`, then push tag.
9. **Watch workflow.** Follow `gh run list --workflow release.yml --branch vX.Y.Z`, `gh run watch <run-id> --exit-status`, and `gh release view vX.Y.Z`. Fix failures at cause and rerun (`gh run rerun <run-id> --failed`); delete/re-cut a defective tag at the same version (bump version only if a published artifact was wrong). Never run workflow-owned release steps by hand.
10. **Close contributions.** After confirmed release, have a reviewer/maintainer approve and close each landed external PR with a comment linking/crediting the release.
11. **Retire cycle.** After release workflow succeeds, `mv` (never `git mv`) untracked `.re0/iteration/active/<version>-<workname>/` to `.re0/iteration/completed/<version>-<workname>/` (skip if no `re0-plan` folder).

## Rules & Verification
- Never invent CLI flags; never run workflow-owned release/publishing steps by hand (only re-cutting own bad tag); propose splitting mixed diffs before committing; verify `package.json` matches tag before push; move (never delete) iteration folders; obey every human stop (checklist gap, tag/push confirm).
- Confirm and report: (1) `package.json` version matches tag; (2) commit message hands off cleanly; (3) release notes match house style; (4) tag workflow succeeded; (5) no workflow step run by hand; (6) external PRs approved+closed with credit; (7) iteration folder moved to `completed/` (or skipped); (8) any skips/gaps named.
