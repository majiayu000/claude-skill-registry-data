---
name: ir
description: Read an instruction item's new instructions, confirm them, and carry them out. An alias of /instructions read.
argument-hint: "[help]"
disable-model-invocation: true
---

The operator typed `/ir $ARGUMENTS`. `/ir` is an alias of `/instructions read`, and does exactly what it does.

1. Where the first word is `help`, print the text of `instructions-help.md` in the `instructions` skill's directory, beside this skill's, and do nothing more.
2. Otherwise, load the rule that governs instruction items. From the project root, run `slasher/system/foundation/load-rules.sh an-instruction-item-holds-instructions-the-agent-reads-on-command`. Where the project has no `slasher/` directory, run `system/foundation/load-rules.sh` with the same rule name. Follow the rule it prints, and the rules its triggers then name.
3. Read the instruction item's new instructions, as the rule says of `read`.
