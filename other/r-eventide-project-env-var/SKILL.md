---
name: r?
description: Say whether an item or implementation record is ready to implement. An alias of /ready?.
argument-hint: "[<item or implementation>]"
disable-model-invocation: true
---

The operator typed `/r? $ARGUMENTS`. `/r?` is an alias of `/ready?`, and does exactly what it does.

1. Where the first word is `help`, say that this command takes no `help`, and that `/process help` prints the help of its command domain. Do nothing more.
2. Otherwise, load the rule that governs the act. From the project root, run `slasher/system/foundation/load-rules.sh ready-says-whether-a-record-is-ready-to-implement`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints, and the rules its triggers then name.
3. The words typed, where any were, identify the record. Where none were typed, ask which record, as the rule says.
