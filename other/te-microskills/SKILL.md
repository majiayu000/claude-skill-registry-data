---
name: te-microskills
description: Show or forget repo facts TokenEconomizer adds at session start
argument-hint: "[forget ID ... | unforget ID ...]"
disable-model-invocation: true
---

The arguments I typed after the command are: "$ARGUMENTS". Run this with the Bash tool and show its output verbatim in a code block, with no commentary.

```
te="${CLAUDE_PLUGIN_ROOT}/te/scripts/te"; [ -x "$te" ] || te="${TOKENECONOMIZER_HOME:-$HOME/.tokeneconomizer}/bin/te"; "$te" --cwd "$(pwd -W 2>/dev/null || pwd)" microskills $ARGUMENTS
```
