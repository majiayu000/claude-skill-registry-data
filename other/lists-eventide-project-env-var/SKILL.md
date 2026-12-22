---
name: lists
description: List the Open and Active lists.
argument-hint: ""
disable-model-invocation: true
---

The operator typed `/lists $ARGUMENTS`.

1. Where the first word is `help`, say that this command takes no `help`, and that `/list help` prints the help of its command domain. Do nothing more.
2. Otherwise, list the Open and Active lists. Load the rule that governs lists. From the project root, run `slasher/system/foundation/load-rules.sh a-list-is-an-item-that-holds-entries-in-priority-order`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints, and the rules its triggers then name.
