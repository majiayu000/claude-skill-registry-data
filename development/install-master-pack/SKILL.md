---
name: install-master-pack
description: >-
  Install a thin Agent Dev Ops rules/skills slice into another Software Projects
  repo. Use for equip, /equip, bootstrap, or sync agent harness into a project.
  For tailored installs use /equip-inspect and the equip-inspect skill.
---

# Install master pack into a target repo

## When to use

User says equip, `/equip`, bootstrap, or sync agent rules/skills into a project.

For **inspect-then-equip**, open `equip-inspect` (`/equip-inspect`) instead of blind `standard`.

## Steps

1. Target = named path, else current workspace. Refuse if target is this harness.
2. Run (omit `-RepoPath` to use cwd):

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\install-into-repo.ps1 -Profile standard
```

3. Profiles: `minimal` | `standard` | `frontend` | `fullstack` | `gamedev` | `aws` | `cad`.
4. Optional extras (from equip-inspect): `-ExtraSkills "skill-a,skill-b"`.
5. List `.cursor/rules` and `.cursor/skills` created; report skips (no overwrite unless `-Force`).
6. Suggest Cursor window reload.

## Do not

- Copy `packs/harvested` wholesale.
- Copy full domain skill trees into the app.
- Install MCP servers as part of this skill.
