---
name: list
description: Create a list, print it, or add, reorder, link, and finish its entries.
argument-hint: "[new <title> | <list> | add <title> [at <n>] | move <n> to <m> | top <n> | link <n> <record> | complete <n> [<date>] | help]"
disable-model-invocation: true
---

The operator typed `/list $ARGUMENTS`.

1. Where the first word is `help`, print the text of `help.md` in the `list` skill's directory, and do nothing more.
2. Otherwise, load the rule that governs lists. From the project root, run `slasher/system/foundation/load-rules.sh a-list-is-an-item-that-holds-entries-in-priority-order`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints, and the rules its triggers then name.
3. Read the first word typed as the subcommand: `new`, `add`, `move`, `top`, `link`, or `complete`. Any other words name the list to print. With no words typed, ask which list is meant, as the rule says.
