---
name: ps
description: Print the Priorities list, without its Completed section. An alias of /priorities.
argument-hint: ""
disable-model-invocation: true
---

The operator typed `/ps $ARGUMENTS`. `/ps` is an alias of `/priorities`, and does exactly what it does.

1. Where the first word is `help`, say that this command takes no `help`, and that `/priority help` prints the help of its command domain. Do nothing more.
2. Otherwise, print the Priorities list, without its Completed section. Load the rule that governs the act. From the project root, run `slasher/system/foundation/load-rules.sh priorities-and-priority-act-on-the-priorities-list`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints, and the rules its triggers then name.
