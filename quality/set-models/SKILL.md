---
name: set-models
description: Shows or changes which model each CatKit helper uses in this project.
disable-model-invocation: true
argument-hint: "[helper model]"
---

Request: $ARGUMENTS

1. With no request, run `node "${CLAUDE_PLUGIN_ROOT}/scripts/set-models.mjs"` and show the table.
2. Otherwise work out the helper and the model (opus, sonnet, haiku, fable, default) and run the program without `--apply`.
   Say what a stronger or weaker model means for quality and cost; never move the reviewer, architect or auditor to a weaker
   model without saying clearly that it lowers the quality of checks. `fable` may need paid usage credits.
3. After a yes, run it again with `--apply`.

The change is a `model-<helper>` line in "Project facts". `/catkit:feature` passes it to the helper in every kind of run, in
place of its own choice (so `reviewer opus` also puts quick runs on Opus). When calling a helper
by hand, pass that model too.
