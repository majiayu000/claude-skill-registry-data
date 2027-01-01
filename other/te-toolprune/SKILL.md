---
name: te-toolprune
description: Show, restore, or apply tool pruning for this repo
argument-hint: "[show | apply [TOOL ...] | restore [TOOL ...] | refresh-catalog | measure]"
disable-model-invocation: true
---

The arguments I typed after the command are: "$ARGUMENTS". Run this with the Bash tool and show its output verbatim in a code block.

`measure` is the one action that costs: it sends two small paid requests to Haiku, one with every tool and one without those pruned.

```
te="${CLAUDE_PLUGIN_ROOT}/te/scripts/te"; [ -x "$te" ] || te="${TOKENECONOMIZER_HOME:-$HOME/.tokeneconomizer}/bin/te"; "$te" --cwd "$(pwd -W 2>/dev/null || pwd)" toolprune $ARGUMENTS
```
