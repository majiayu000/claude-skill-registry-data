---
name: skill-creator
description: Create a new, well-formed Laji skill (a folder with SKILL.md) from a workflow, a past fix, or the user's description. Use when the user asks to create, save, or turn something into a skill, or asks how to author one.
---

# Skill Creator

A skill is a folder whose `SKILL.md` has YAML front matter with `name` and `description`, and a body of imperative instructions the agent follows when the skill triggers. Discovery is directory scanning — saving the file is the whole registration.

## Steps

1. **Pick the scope.** Unless the user already said it, ask once with `builtin:ask_questions`: prompt 「装到哪里？」, options `global` → 「全局 · 所有工作区都能用（默认）」 and `workspace` → 「仅当前工作区」. No clear workspace answer (unattended run, question skipped or unresolved) → global. Workspace `.laji/skills/<name>/` is committed with the repo and shared with the team; global `~/.local/share/laji/skills/<name>/` is personal and available in every workspace.
2. **Name it.** kebab-case, one job per name (`deploy-staging`, `db-migrations`). The directory name must equal the front-matter `name`.
3. **Write the front matter.** `name` and `description` only — extra keys are ignored. The `description` decides triggering: say what it does, when to use it, and add negative triggers ("Don't use for …") when look-alike tasks exist. Keep it 1–3 sentences; descriptions are always in context.
4. **Write the body.** Imperative, step-by-step, explicit inputs and outputs. Use progressive disclosure: `scripts/` for deterministic commands the agent runs instead of reading, `references/` for material it should read only when needed. One skill does one job — split broad workflows into separate skills.
5. **Verify.** Re-read the file: name matches the folder, front matter parses, steps are actionable without extra context. Tell the user how to try it: ask for the task in a new chat, or find the skill in the 技能 page.

## Notes

- Editing an existing skill means editing its `SKILL.md` in place. `~/.local/share/laji/builtin-skills/` cannot be created or edited by users.
- Prefer instructions over scripts unless a step needs deterministic behavior or external tooling.
