---
name: skill-installer
description: Install an Agent Skill into Laji's skills directories from a local folder, a GitHub repo/URL, or a zip. Use when the user asks to install/add/import a skill, drags a skill folder into the chat, or wants a skill written for another tool (Claude Code, Codex, Antigravity).
---

# Skill Installer

Laji discovers skills by scanning directories — "installing" means putting a folder with a valid `SKILL.md` in the right place. There is no registry write or separate install command to run.

## Targets

- **Global (default)**: `~/.local/share/laji/skills/<skill-name>/SKILL.md` — available in every workspace. `$LAJI_CONFIG_DIR` / `$LAJI_DATA_DIR` override this root when set.
- **Workspace**: `<workspace>/.laji/skills/<skill-name>/SKILL.md` — visible only in that workspace, and it overrides a same-named global skill. Only when the user picks it in the scope question or already said it should stay with the current project (e.g. committed to the repo).

Never write into `~/.local/share/laji/builtin-skills/` (read-only built-ins) or anywhere outside the skills directories above.

## Steps

1. **Locate the source.** Accept a local directory (often one the user dragged into the chat), a GitHub repo or subdirectory URL, or a zip/tarball. Market skills by name belong to the desktop app's skill market — do not duplicate that flow here.
2. **Validate before copying.** The source must contain `SKILL.md` with YAML front matter holding `name` and `description`, and the folder name should equal the front-matter `name` (kebab-case). If validation fails, report exactly what is missing; do not invent a name.
3. **Ask the scope once.** Unless the user already stated it ("全局" / "所有工作区" → global; "只装当前项目/工作区" → workspace), ask with `builtin:ask_questions`: prompt 「装到哪里？」, options `global` → 「全局 · 所有工作区都能用（默认）」 and `workspace` → 「仅当前工作区」. **No clear workspace answer means global** — if the question cannot be asked (unattended run, tool absent) or comes back empty / unresolved, install to global instead of stalling or guessing workspace.
4. **Check for collisions.** If the same skill name already exists in the target scope, ask the user before overwriting. A workspace copy may legitimately shadow a global one with the same name; say so if it comes up.
5. **Copy.** Copy the whole folder — `SKILL.md` plus any `scripts/`, `references/`, `assets/`. For GitHub sources: shallow-clone into a `mktemp -d` directory, copy out only the skill folder, then delete the temp directory. Never pull unrelated files from the repo root.
6. **Report.** One line: installed `<name>` to `<path>`. The skill shows up in the 技能 page after the next skills refresh; workspace binding (生效空间) is managed there, and newly discovered unbound skills are auto-enabled across agent spaces by the app.

## Notes

- The global skills directory is pre-approved for writes in the run sandbox and the file tools — install directly there; no approval detour needed.
- Skills written for other Agent Skills implementations (Claude Code, Codex, Antigravity) install as-is; ignore their tool-specific front-matter keys — Laji only requires `name` and `description`.
- Installing is copying: do not rewrite or "improve" the skill content unless the user asks.
