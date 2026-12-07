---
name: equip-inspect
description: >-
  Inspect a Software Projects repo (or ask what is being built), pick a thin
  Agent Dev Ops profile plus optional extra skills, then run install-into-repo.ps1.
  Use for /equip-inspect, equip inspect, smart equip, or tailored harness install.
---

# Equip inspect (smart thin install)

Do **not** dump the full Agent Dev Ops library. Propose a profile + a short extra list, confirm, then install.

## When to use

User says `/equip-inspect`, `equip inspect`, smart equip, or wants rules/skills matched to the project instead of a blind `/equip`.

Plain `/equip` still means: run `install-into-repo.ps1 -Profile standard` (or a named profile) without inspection.

## Target

1. Named path if given; else current workspace.
2. Refuse if target is the Agent Dev Ops harness itself.

## Inspect (filesystem)

Scan the target root (and one level of common subfolders). Record hits only; do not invent stack.

| Signal | Suggest |
|---|---|
| `package.json` + Next/Vite/React/Expo | `frontend` or `fullstack` |
| `supabase/`, Prisma, FastAPI, Express, Nest | lean `fullstack` |
| Unity (`Assets/`, `*.unity`, `ProjectSettings`) | `gamedev` + extras: `unity-csharp-scripting`, `unity-input-system`, `game-feel` |
| Godot (`project.godot`, `*.gd`) | `gamedev` + extras: `godot-gdscript`, `godot-2d-movement` or `godot-3d-essentials` |
| Unreal / Roblox / Phaser / Three.js | `gamedev` + matching engine skill names |
| GDD / design-only (no engine yet) | `gamedev` + extras: `gdd-author`, `game-design`, `systems-design` (only if those folders exist in ADO) |
| AWS CDK / `template.yaml` / Bedrock / heavy `aws-sdk` | `aws` |
| SolidCraft / SolidWorks / Fusion jobs or CAD rules | `cad` |
| Tauri / desktop + web UI | `fullstack` or `frontend` + note desktop |
| Empty / unclear repo | ask questions (below) |

Also note: deploy target (Vercel/Netlify), auth, mobile vs web, tests present.

Cap **ExtraSkills** at about **8** names. Prefer existing install profile coverage over duplicates.

## Ask when ambiguous

Ask only what you still need (batch, not one-by-one):

1. Web app, game, AWS/infra, CAD, or mixed?
2. Primary framework or engine?
3. Backend? (none / Supabase / custom API)
4. Deploy target?
5. Must-have domains (UI polish, security hard, TDD, gamedev design)?

## Propose, then confirm

Show a short proposal:

```text
Profile: <name>
ExtraSkills: <comma list or (none)>
Agents/rules: <what the profile already adds>
Why: <1-3 bullets from signals>
```

Wait for user confirmation (or an edit to profile/extras). Do not install until they accept.

## Install

From Agent Dev Ops (absolute path OK):

```powershell
powershell -ExecutionPolicy Bypass -File "C:\Users\User\Desktop\Software Projects\Agent Dev Ops\scripts\install-into-repo.ps1" -RepoPath "<Target>" -Profile <profile> -ExtraSkills "skill-a,skill-b"
```

Omit `-RepoPath` when cwd is already the target. Omit `-ExtraSkills` when none.

## After

1. Summarize copied vs skipped.
2. Suggest Cursor window reload if the target is open.
3. Remind: full catalogs stay in Agent Dev Ops (`packs/domains/*/ENGAGE.md`, `.cursor/skills/<category>/`).

## Do not

- Copy `packs/harvested` or whole domain `vendor/` trees.
- Install every gamedev/AWS skill; stay thin.
- Add MCP servers as part of equip.
- Skip confirmation when the stack is unclear.
