---
name: commit
description: Commit the work on the current branch, and push nothing.
argument-hint: "[help]"
disable-model-invocation: true
---

The operator typed `/commit $ARGUMENTS`.

1. Where the first word is `help`, print the text of `help.md` in the `push` skill's directory, beside this skill's, and do nothing more.
2. Where any other words were typed, say that this command takes none, and commit nothing.
3. Otherwise, load the rule that governs the act. From the project root, run `slasher/system/foundation/load-rules.sh commit-commits-the-work-on-the-current-branch`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints.
