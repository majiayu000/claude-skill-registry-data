---
type: Skill
name: hermes-bmad-context
description: "Run GSD x BMAD on the Hermes host: pick a role, run its phase (0-9), load the matching .bmad/.context files."
license: GPL-3.0-or-later
metadata:
  type: Skill
---

# Hermes — BMAD / MAD Context & Roles

The NV oOS repo runs a **GSD × BMAD** methodology. The role definitions live in
`.bmad/agents/*.yaml`, the team in `.bmad/teams/feature-development.yaml`,
and the shared context in `.context/*.md`. This skill tells the Hermes agent
how to *be* a BMAD role and walk its phase using those files.

> Repo is the **source of truth**; the host holds a synced copy under
> `~/.hermes/skills/hermes-bmad-context/reference/` (see §5). Read the synced
> copy on the host; edit the repo files, not the synced copy.

## 1. Roles (phases)

| Agent file | BMAD role | Phase(s) |
|---|---|---|
| `nv-oos-analyst.yaml` | Analyst (Mary) | 1 |
| `nv-oos-product-manager.yaml` | Product Manager (John) | 2 |
| `nv-oos-architect.yaml` | Architect (Winston) | 3 |
| `nv-oos-scrum-master.yaml` | Scrum Master (Bob) / orchestrator | 0, 4, 7, 9 |
| `nv-oos-developer.yaml` | Developer (Amelia) | 5 |
| `nv-oos-qa-engineer.yaml` | QA Engineer (Quinn) | 6, 8 |

Full detail: [`reference/bmad-agents.md`](reference/bmad-agents.md) · team:
[`reference/bmad-teams.md`](reference/bmad-teams.md).

## 2. Run a role / phase

1. **Pick the role** for the phase (table above) and read its
   `reference/bmad-agents.md` entry — persona, responsibilities, critical
   rules, tools, **context files**, handoff criteria.
2. **Load the context files** the role lists from
   `reference/context/<file>.md` (progressive disclosure — load only the
   files the role cites, not all 15).
3. **Follow the role's critical rules** and stay in-persona for the phase.
4. **Produce the phase artefact** (e.g. Analyst → Project Brief; PM → PRD;
   Architect → design; Developer → code; QA → test/security).
5. **Check handoff criteria** — the phase is done only when they hold; then
   hand to the next role/phase.

The orchestrator (Scrum Master, phases 0/4/7/9) delegates to the specialist
agents and enforces the phase-completion gates — see
`reference/bmad-teams.md`.

## 3. Phase map (GSD × BMAD, 0–9)

0 setup → 1 discovery (Analyst) → 2 planning (PM) → 3 architecture
(Architect) → 4 breakdown (Scrum Master) → 5 implement (Developer) →
6 test (QA) → 7 release (Scrum Master) → 8 post-release (QA) →
9 archive + learnings (Scrum Master).

## 4. Context files

The 15 `.context/` files (conventions, security-checklist, rest-api,
tool-registry, testing, oos-engine, pro-vs-base, polyglot-boundary,
media-worker[-py], chat-ui, image-identification, settings-storage,
cross-platform-extraction, README) are synced to
`reference/context/`. Load only what the role's YAML cites.

## 5. Sync contract

`bin/sync-skills-to-hermes.js` syncs `.agents/skills/**` → `~/.hermes/skills/`
(flat, `SKILL.md`), but the WebUI save API cannot carry `reference/` files.
The `.bmad/`, `.context/` and this skill's `reference/` files reach the host via
the **shell copy** step (`bin/hermes-222-sync-bmad-context.sh`, run over SSH).
Repo wins; re-run the sync after editing `.bmad/` or `.context/`.

## 6. Rules

- **Repo = source of truth** — never edit the host's synced copy.
- **Load minimal context** — the role's cited files only.
- **Respect the phase gate** — don't advance until handoff criteria hold.
- **Unix Theory P0–P7** apply to all role output (canonical return envelope,
  two-gate sanitisation — see `reference/context/conventions.md`).
