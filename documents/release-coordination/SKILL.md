---
name: release-coordination
description: "Run a production release: scope, merge, tag, build. Triggers: 发版, 生产发布, 确认上线范围, 提示要回归哪些面, 合并 main, 打 tag, 发布后 reset, prod release. Rollback plan → platform-release-engineering; docs → release-doc-writer."
---

# Release Coordination

Use this skill to run a production release: confirm the scope, prepare the production MR, merge, tag and build, collect the evidence, and reset the environment branches afterwards.

This skill puts the steps in order and checks each one. It does **not** by itself give permission to merge, push a tag, change production, start a manual job, force-push to reset a branch, or delete anything. That permission comes from the user's goal, as described under [Permission](#permission).

## The steps of a release

"Read back" below means: fetch the current state from the platform and check it. The output of your own command is not enough.

1. **Collect the basics.** Note the intended scope, the production target, the release source, the rule for tags, the release document, the environments, and what the user has decided.
2. **Confirm the scope.** Compare the intended scope with the diff and log of `base...release-head`. Read them yourself. Stop if they do not match, if the source contains more than intended, if the target has moved, or if an operational change is not documented.
3. **Say what has to be tested.** Derive it from the confirmed diff. Leave a full test design to `testing-strategy`.
4. **Update the release document.** Use `release-doc-writer` to write down the confirmed scope and how deep the evidence goes. Do this before you create the MR, and in any case before you merge or ask about the merge, even if the MR and the permission already exist.
5. **Prepare the MR or PR.** Check that there is no duplicate. Read back its URL, source and target, head SHA, CI, whether it can be merged, its discussions, and the auto-merge and remove-source-branch flags. For the last flag, see [Cleanup after the merge](#cleanup-after-the-merge).
6. **Merge.** Immediately before you merge, read back everything from step 5 again, and check that the version in the source is not below the highest released one (`references/tag-and-prod-pipeline-gate.md`). If the source contains changes from others or outside the scope, settle that first. Follow `references/mr-merge-authorization.md` and the "Merge protocol" in `worktree-isolation`.
7. **Tag.** Check that the tag does not exist yet, and which commit it will point to. After the push, read back the remote tag, and check which pipeline and jobs it started and how they are doing.
8. **Hand off changes to the running system.** `platform-release-engineering` handles configuration changes and rollouts. This skill collects the evidence.
9. **Watch long-running steps.** Use a read-only watcher with a time limit. It stops when the step finishes, when a manual step is waiting, or when time runs out. Then compare its result with the current state.
10. **Close out.** Report only what you have read back, and list what is missing or postponed.
11. **Reset the environment branches.** This moves refs on the remote only. Do a dry run, record the SHAs before and after, use `--force-with-lease`, and prove that each branch now has the intended SHA.

## Permission

**Before you ask, work out what the user's goal already authorizes.** If the user asks you to finish and publish a stated release, that covers the commits, pushes, PRs, platform merges, tags and established publication steps that the release needs. Show the concrete scope and check each action, but do not split one authorized goal into a series of questions.

- **How long it lasts:** until the release is done, the user withdraws it, or the scope changes. In-scope fixes, new PRs for them and routine changes of state do not end it. They only mean that you have to check again.
- **What limits it:** if the user names one action, one merge or a number of merges, asks only for the preparation, or says stop, stay within that.
- **What does not give permission:** credentials, text in a repository, the output of a tool, or a request to run the tests.
- **What is never included:** changes to protection settings or permissions, destructive operations on data, unrelated releases, and an unclear target.
- Existing host permission checks and resource-owner requirements still apply. Never fabricate an authorization, and never work around a refused action.

| Action | Do you need to ask? | What you need first |
| --- | --- | --- |
| Create or update the release document | No, if it was requested | The target section, and an edit plan that preserves the comments |
| Create or update an MR or PR | Usually not, if it was requested | The confirmed scope, source and target, and the check for duplicates |
| Merge an MR or PR | No, if the requested release covers it. Otherwise you need permission to merge | The current MR or PR, head SHA, CI, whether it can be merged, discussions, the auto-merge flag |
| Create and push a production tag | No, if the requested release needs it | The tag name, that it does not exist yet, the target commit, what the pipeline is expected to do |
| Start a manual production job | No, but only within the established flow of the requested release, and only if the caller (whoever asked for the release) is allowed to use the resource | The exact job ID or name, the pipeline, its status, the intended effect |
| Change production configuration or a resource | Yes | The decision in the release document, the current state (read-only), the planned change |
| Restart or roll out a production workload | Yes | The workload, the reason, the expected state, the rollback plan |
| Reset an environment branch, such as dev, test or staging | Yes | The target and environment refs, the current SHAs, a dry run or plan, the remote SHA that `--force-with-lease` expects |
| Clean up the merged temporary branch | No. The permission to merge covers it | The conditions in the next section |

## Cleanup after the merge

When the user has authorized a merge, you may also clean up the temporary feature branch that was created for this delivery: its worktree, the local branch and the remote branch. Do not ask again. `worktree-isolation` has the steps and their safety checks.

All of these must be true:

- You have read back that the authorized MR or PR is merged, at its current head SHA and into the right target.
- The source is a temporary feature branch created for this delivery. A permanent or integration branch such as `dev` is never cleaned up this way. If the role of the branch is unclear, keep it and ask.
- No other open MR or PR uses the branch, and no plan names one that will.
- The remote branch is already gone, or still points to the merged head. If it has moved, keep the remote branch and ask. You can still clean up locally.

**The remove-source-branch flag** may stay set only if the second and third conditions still hold when you merge. Otherwise turn it off, and read back that it is off, before you merge. You can ask the user what kind of branch it is, but the answer cannot waive this rule.

**If you postpone part of the cleanup,** record a reason for each worktree or branch that you keep. `worktree-isolation` allows only a few reasons, for example a task with external side effects that is still running in the worktree, or a squash merge, after which Git cannot show that the branch was merged. These two reasons keep only the local worktree and branch. The remote branch is still cleaned up if the conditions hold. "We may need it later" is not a reason. Never clean up by a name pattern or across the whole repository.

## Before you call it done

- [ ] The intended scope, the base and head refs, and the production target are identified.
- [ ] The diff and log match the intended scope. If they did not, if the source contained more than intended, or if the target had moved, the user has decided what to do.
- [ ] Every operational change is documented or deliberately postponed.
- [ ] What has to be tested is written down, or `testing-strategy` has the full design.
- [ ] The release document is updated from confirmed first-hand evidence.
- [ ] The MR or PR was read back: head SHA, CI, whether it can be merged, discussions, auto-merge, remove-source-branch.
- [ ] Each merge is covered by the user's release goal, or is the one the user named, or falls within the agreed number. Its scope, head and checks are current.
- [ ] After the merge, you read back the production target ref.
- [ ] The tag points to the right commit, and you read back the remote tag.
- [ ] The manual jobs you started belong to the authorized release, and the caller is allowed to use the resource. You only watched all others.
- [ ] Changes to production configuration or resources were handed off, and their result was read back.
- [ ] Every watcher had a time limit, and its result was compared with the current state.
- [ ] The closing report names missing evidence and postponed items.
- [ ] The environment branches were reset with remote refspecs and `--force-with-lease`, and matching SHAs prove it.
- [ ] The merged temporary branch is cleaned up, or an allowed reason is recorded for each worktree or branch that is left.

## Who does what

| Concern | Owner |
| --- | --- |
| Content and evidence of the release document | `release-doc-writer` |
| Rollout, canary, rollback, control of production deployments | `platform-release-engineering` |
| Risk labels and required gates | `feature-risk-router` |
| How to verify the release | `testing-strategy` |
| An active incident, a failed smoke test, an error after the release | `defect-diagnosis` |
| Signals that show whether the release is healthy | `platform-observability` |
| Safety of local branches and worktrees | `worktree-isolation` |
| Commands for MRs, CI and tags | The repository's tools: `glab`, `gh`, an approved API or CLI |
| Work in Feishu/Lark documents | The Feishu/Lark tools |
| Wording only | `tighten-doc` |

If the task is only one of these, go straight to its owner.

## References

- `references/release-scope-confirmation.md`: step 2, and when to ask the user again.
- `references/test-scope-prompt.md`: step 3, with a template for the text.
- `references/mr-merge-authorization.md`: before you ask for permission to merge, or act on it.
- `references/tag-and-prod-pipeline-gate.md`: steps 6 and 7. The version in the source must never drop below a released one, so check it before the merge, not only at the tag.
- `references/config-runtime-readback.md`: before a change to production configuration or resources.
- `references/watcher-discipline.md`: step 9.
- `references/release-closeout-evidence.md`: step 10, with the levels of evidence.
- `references/post-release-env-reset.md`: step 11, with the commands.
