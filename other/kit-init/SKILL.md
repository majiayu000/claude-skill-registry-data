---
name: kit-init
description: Set up a project for sstack by writing a short AGENTS.md, a CLAUDE.md that imports it, and .agents/project.md with the verified stack and commands. Use once per project, or to update these files when the stack changes.
disable-model-invocation: true
metadata:
  stage: start
---

# Set up a project

The plugin brings the skills. A project needs a few files of its own, because an installed
plugin cannot load rules into it.

## Creates

| File | Purpose |
| --- | --- |
| `AGENTS.md` | Short rules for every agent |
| `CLAUDE.md` | One line that imports `AGENTS.md` |
| `.agents/project.md` | Stack, verified commands, structure, boundaries |
| `.agents/decisions/README.md` | Index of long-lived decisions |
| `.claude/settings.json` | Optional. Offers the plugin to teammates |

`.agents/features/` appears with the first spec.

## Steps

1. **Check the tree** with `git status`. With uncommitted changes, tell the user and ask before
   going on.
2. **Read the project:** manifests, scripts, CI, README, folders, and existing agent files.
3. **Never overwrite.** For a file that exists, show what you would add and ask. Keep the
   project's own rules. For an earlier sstack setup, show the change to rules 7 and 8
   in the [starter](assets/project/AGENTS.md). Keep stricter restrictions.
4. **Copy** the starters from [assets/project/](assets/project/) and fill in every placeholder
   from what you found.
5. **Run each command** before listing it as verified. Leave out what does not apply. Note
   failures that existed before. Do not run anything that deploys, migrates or writes to shared
   systems.
6. **Ask the user** only for what files cannot answer: the product in one sentence, the stage,
   and what agents must never do.
7. **Offer, do not assume:**
   - `.claude/settings.json` for teams. Merge with an existing file.
   - `.evidence/` in `.gitignore`.
   - `create-verification-skill`, so that agents can prove changes in the real app. This is the
     most useful next step.
8. **Report** the files, the commands with real results, and the first request to try.

Keep `AGENTS.md` under 60 lines. Every session pays for it. Commit nothing unless asked.

## Moving from sdd-kit

Existing `.agents/features/` and `.agents/decisions/` stay as they are. Move the filled-in
`.agents/rules/project.md` to `.agents/project.md`. The other rule files, the copied `sdd-*`
skills, the mirror and the doctor scripts are replaced by the plugin. List them and remove them
only after the user agrees.
