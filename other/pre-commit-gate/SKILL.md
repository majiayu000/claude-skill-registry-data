---
name: pre-commit-gate
description: Runs the project's checks and the quality gate on the current change, scans it for secrets, and drafts the commit message. Never commits.
disable-model-invocation: true
---

Check the current change before a commit.

1. `node "${CLAUDE_PLUGIN_ROOT}/scripts/quality-gate.mjs" --run`.
2. Secret scan of the uncommitted changes with gitleaks if installed; otherwise say it was not run.
3. Check that no `.env` or `*.local.md` file is staged, and that documents the change makes wrong are updated.
4. If everything passes, draft the message in the project's format and list the files to stage. If something fails, say what
   and stop.

Never commit, push or stage by yourself.
