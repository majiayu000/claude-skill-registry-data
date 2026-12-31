---
name: release-doc-writer
description: "Write release notes, test handoffs and launch notes. Triggers: 提测文档, 上线文档, 发布文档, 补上线范围, 发布证据."
---

# Release Doc Writer

Use this skill to write, complete, review or update a document for a release: a test handoff, release notes, a launch document, the handoff notes in an MR, or the release section of a Feishu/Lark document. Such a document says what is delivered, which configuration and data change, which dependencies, scripts, workers and queues are involved, what was verified, and what constrains a rollback.

This skill is responsible for what the document says and for the evidence behind it. It does **not** give permission to deploy, merge, tag, change production or reset a branch, and it does not run the release. For that, use `release-coordination`.

## Write from evidence

1. **Establish the commit range.** Identify the repositories or services, the base ref and the head ref. Record what kind of evidence you have: the commit log, a summary of changed files, the line-by-line diff, CI output, runtime state, or a document that you fetched again after an edit.
2. **Write the scope from that evidence.** Group it by what a user or an operator can now do. Never infer the scope only from branch names, MR titles, memory or another model's summary.
3. **Stop if the scope does not match.** If the diff or the log shows more or less than the release was meant to contain, do not describe the scope as settled. Hand the decision back to `release-coordination` first.
4. **Check before you write "no config change".** Look at the definitions and defaults, the places that use them, every place where deployment sets them (files, pipeline variables, secrets, the platform's own settings), and what happens if a value is absent. Check enough to back up the claim.
5. **Cover operations.** Inspect every migration, job, dependency, external service, worker, queue, script and feature switch that the change touches. For each one, record whether it is enabled, deliberately disabled, postponed or not run.
6. **Write the testing scope.** Derive from the confirmed diff what has to be tested. This is a plan, not a result. Leave a full test matrix and the design of test commands to `testing-strategy`.
7. **Write the verification.** List only tests, CI runs, smoke tests, runtime checks, logs or metrics that were actually run or seen. For anything else, write "not verified" or "pending verification", in the language of the document.
8. **Write down what constrains a rollback.** Name concrete constraints that you can see in the diff, the configuration, the data or the running system. Leave the rollback strategy to `platform-release-engineering`.
9. **Check your edits.** After you edit a shared document, fetch the edited section again, and its comments if the tool can show them.

## Edit without losing comments

- Look at the target section and its comments before you edit.
- If the document has comments or comment anchors, avoid replacing the whole document.
- Keep the structure: a table stays a table, a list stays a list, and the heading levels stay as they are.
- Replace only the placeholder, cell or block that you intend to change. Append only if there is no placeholder.
- Never overwrite a section that has nothing to do with the task.

## If you also prepare the MR or PR

Update the release document first. Then cite the document and its decisions in the description of the MR or PR. Creating or updating an MR is not permission to merge it. `release-coordination` handles the permission to merge and the order of the release steps.

## Before you call it done

- [ ] The repositories or services and the base and head refs are recorded.
- [ ] The scope comes from the Git diff or log, or from equivalent first-hand evidence.
- [ ] If the scope did not match, the branch contained more than intended, or the target ref had moved, the decision went back to `release-coordination`, and the document does not call the scope confirmed.
- [ ] The testing scope comes from the diff, or from `release-coordination`, and is not presented as verification.
- [ ] For the configuration, you checked the definitions, the defaults, where it is used, and how it is deployed.
- [ ] Every migration, job, dependency, script, worker and queue that the change touches is checked.
- [ ] What is enabled, disabled, postponed or not run is written down.
- [ ] No sentence about verification claims more than the evidence shows.
- [ ] Edits to a shared document are small and keep its comments.
- [ ] You fetched the edited section again and checked it.
- [ ] Your final answer says how deep the evidence goes and what is missing.

## When another skill fits better

- Running a production release: permission to merge, tagging, the pipeline, or resetting the environment branches afterwards → `release-coordination`.
- A strategy for a gradual rollout, a canary or a rollback, or controlling deployment and configuration in production → `platform-release-engineering`.
- Deciding which risk gates apply before a release → `feature-risk-router`.
- Which tests to run, or how to verify a behavior → `testing-strategy`.
- An active production error or a failed smoke test → `defect-diagnosis`.
- Better wording once the facts are settled → `tighten-doc`.
- How to call the Feishu/Lark API → the Feishu/Lark tool for that kind of document.

## References

- `references/release-evidence-workflow.md`: the levels of evidence, and what each one allows you to claim.
- `references/release-testing-scope-section.md`: the fields of the testing scope.
- `references/comment-safe-release-doc.md`: how to edit a shared document step by step.
