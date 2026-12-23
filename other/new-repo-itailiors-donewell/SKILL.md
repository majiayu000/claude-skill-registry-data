---
name: new-repo
description: Set up a repo from the DoneWell kit. Use when a session starts in a repo with no CLAUDE.md (the SessionStart hook says so), when asked to "set up this repo", "start a new project", or "use the kit on this repo" (adopt mode for a repo that already has a CLAUDE.md). Adds only the pieces that fit this repo, on a branch.
---
# New repo setup from the kit

The kit is at `~/.claude/donewell/kit/` (its clone path is in `~/.claude/donewell/SOURCE`). Global rules there
(`taste.md`, `workflow.md`) already load in every session: never copy them into the repo.

## 1. Look before asking
- Read `kit/MANIFEST.md`.
- List the folder two levels deep, read `package.json` / `pyproject.toml` / `ProjectSettings/ProjectVersion.txt` /
  `Packages/manifest.json` / `wxt.config.*` / any `README`, grep `.py` files for `import bpy`, and `git remote -v`.
- Read the person's first message: it often names the kind ("web game", "for reels"), the host ("GitHub Pages")
  and the look.

## 2. Decide the kind(s) and the pieces
- Match the MANIFEST signals. Folder signals beat words; words decide only when the folder is empty or unclear.
- Pieces = core + each matching kind's starter + each guide whose signal is there. Nothing else.
- Ask the person only if a wrong guess would change what gets added, and at most 2 questions, each with your pick
  ("Web app on GitHub Pages, I'd guess. Right?"). If the folder or message answers it, don't ask. They prefer the
  recommended answer, so with no reply, go with your pick and say so.

## 3. Brief
The first brief's Goal is the setup. List the pieces with one reason each, and under "Not in this round" what was
left out and why (e.g. "no Blender guide: nothing 3D here").

## 4. Write the pieces (on a branch `claude/kit-setup`, never on main)
- `CLAUDE.md` from `kit/templates/CLAUDE.md`: under 40 lines, every `{...}` filled with facts from this repo or
  removed. Unknown facts are left out or marked "(not decided yet)", never invented. Keep the kit stamp line with
  the number from `kit/VERSION`.
- Definition of done: run each command before writing it in. One that can't run yet (no tests, tool missing, needs
  the Unity Editor or Blender on the PC) is written with where and when it runs, not as if it passes now.
- `docs/taste.md` from the template: only this project's rules. Name the look references if the person gave any; if not,
  leave the line that asks for them before the first look pass.
- `.claude/workflow.json` from the template, with `person` set to the `person` in `~/.claude/donewell/profile.json`: the same checks as the Definition of done, judge steps only for what
  people see or hear. `askFirst` only for real shared or locked paths.
- Starter files (`.gitignore`, deploy workflow, scripts) only when missing; never overwrite.
- Folder notes only where MANIFEST says they belong; a new repo usually has none.

## Adopt mode (the repo already has a CLAUDE.md)
Never rewrite the person's CLAUDE.md. Add what is missing (workflow.json, docs/taste.md, starter files), add the kit stamp
line, and list anything in their CLAUDE.md that disagrees with the kit for them to decide. Leave existing rules alone.

## 5. Finish
- Commit on the branch. If there is a remote, push and open a **draft** PR (body from `kit/templates/pr-body.md`).
  Never merge.
- Repo settings, making it public, Pages, adding it to the Claude GitHub app, installs on their PC: list them as
  "Yours to do", don't do them.
- Count your questions to the person before sending the brief and again before the report: 2 in the whole run, at most.
  Keep the 2 that change what gets added; answer the rest with your own pick.
- Report: pieces added, pieces left out (one line each), questions you answered for yourself, then Checked / Not checked.
