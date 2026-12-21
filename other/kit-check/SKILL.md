---
name: kit-check
description: Compares a project with the kit's templates, or with "freshness" lists documents that may be out of date.
disable-model-invocation: true
---

Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/kit-check.mjs"` (add `--stack <web|python|unity|android>` if asked or not detected).

Explain the result in a few lines: what is worth taking over and why, what is probably different on purpose. To take
something over, read both versions (templates are in `${CLAUDE_PLUGIN_ROOT}/templates/project/`), show the exact change and apply it only after
a yes. Never replace a whole file the project customised.

## freshness

If asked for freshness (or "$ARGUMENTS" says so), run `node "${CLAUDE_PLUGIN_ROOT}/scripts/kit-check.mjs" --freshness`
instead. It is a script only: report its list in a few lines and change nothing. For a monthly review, then go through the
list one item at a time: read the document, propose the exact edit, apply it only after a yes; for open deltas, read the
target first and mark the row applied.
