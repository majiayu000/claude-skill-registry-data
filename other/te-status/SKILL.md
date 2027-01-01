---
name: te-status
description: Show what TokenEconomizer learned and did for this repo
disable-model-invocation: true
---

Run this with the Bash tool and show its output verbatim in a code block. Add one sentence only if the output has a warning.

```
te="${CLAUDE_PLUGIN_ROOT}/te/scripts/te"; [ -x "$te" ] || te="${TOKENECONOMIZER_HOME:-$HOME/.tokeneconomizer}/bin/te"; "$te" --cwd "$(pwd -W 2>/dev/null || pwd)" status
```
