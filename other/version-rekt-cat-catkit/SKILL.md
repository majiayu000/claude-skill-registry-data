---
name: version
description: Shows which CatKit version is installed, whether GitHub has a newer one, and what the newer versions changed.
disable-model-invocation: true
argument-hint: "[offline]"
---

Run `node "${CLAUDE_PLUGIN_ROOT}/scripts/version.mjs"` (add `--offline` if "$ARGUMENTS" says offline, or the owner has no network).

Show the result in a few lines: the installed version, the latest on GitHub, and, if the owner is behind, what each newer
version changed and how to update. It reads two public files from the CatKit repository and sends nothing about the owner or
the project. It changes nothing. If it could not reach GitHub, say so and give the installed version only.
