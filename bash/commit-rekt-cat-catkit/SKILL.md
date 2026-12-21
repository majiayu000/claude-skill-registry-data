---
name: commit
description: Commits the current change after your yes. Checks it, picks its files, writes the title and body, shows both and asks. Never pushes.
disable-model-invocation: true
argument-hint: "[a note about the change]"
allowed-tools: Bash(node "${CLAUDE_PLUGIN_ROOT}/scripts/branch-state.mjs")
---

Commit the current change. Note from the owner: $ARGUMENTS

Typing this command asks for a commit; it is not yet a yes to what goes in it. **Commit only after the owner agrees to the
files and the message you show.** Never push, merge or deploy.

1. **Look:** `node "${CLAUDE_PLUGIN_ROOT}/scripts/branch-state.mjs"`.
   - Nothing uncommitted: say so and stop.
   - A merge is open (`merging`): say so, list unresolved files and ask what to do; do not write an ordinary commit over it.
   - On the default branch: do not commit. Propose a branch `<type>/<short-name>` and, after a yes,
     `git switch -c <name>` (the uncommitted work comes along).
2. **Choose the files.** Read the diff and the new files. Say which belong to this change and which do not; if they hold
   more than one change, propose one commit for each and take the first. Never include a file marked `neverCommit`, and never
   use `git add -A`, `git add .` or `commit -a`. If something unrelated is already staged, or a file is only partly staged,
   say so and ask; do not unstage or restage it on your own.
3. **Check.** `node "${CLAUDE_PLUGIN_ROOT}/scripts/quality-gate.mjs" --run` (add `--require-tests` for a bug fix). Scan the
   uncommitted changes with gitleaks if installed; otherwise say it was not run. If a check fails, show it and stop. Say if a
   document is now wrong.
4. **Write the message** to `.catkit/commit/COMMIT_MSG` (make sure Git ignores it, as `/catkit:feature` does). Reuse the
   `COMMIT_MSG` of a run in `.catkit/runs/` only if it still matches the chosen files. Format: `type(scope): title` in the
   project's rules, an empty line, then **Why**, **What**, **Tests** and **Risk and follow-up**, with a `Bug-kind:` footer for
   a fix. Under Tests, name only checks you saw run, and say what was not verified. No attribution lines. Neutral wording for
   an unfixed security problem. If the project has `scripts/git-rules.mjs`, check the file with `--message`.
5. **STOP: show** the branch, the files to be committed, the files left out and the whole message. Ask whether to commit.
   Change what the owner asks and show it again. "No" leaves everything as it was.
6. **Commit** after the yes: `git add -- <the files>`, then `git commit -F .catkit/commit/COMMIT_MSG`. If a hook refuses,
   show why and fix the cause; never use `--no-verify`. A changed message or file list needs a new yes.
7. Report the commit, what is still uncommitted, and that nothing is pushed. For a pull request, point to `/catkit:pr`.
