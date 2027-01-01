---
name: te-repos
description: List or merge TokenEconomizer's tracked repos
argument-hint: "[list | migrate | merge KEY [INTO]]"
disable-model-invocation: true
---

The arguments I typed after the command are: "$ARGUMENTS". Run this with the Bash tool and show its output verbatim in a code block.

```
te="${CLAUDE_PLUGIN_ROOT}/te/scripts/te"; [ -x "$te" ] || te="${TOKENECONOMIZER_HOME:-$HOME/.tokeneconomizer}/bin/te"; "$te" --cwd "$(pwd -W 2>/dev/null || pwd)" repos $ARGUMENTS
```
