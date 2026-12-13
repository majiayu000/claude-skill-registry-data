---
name: mega-skills-bridge
description: "Resolve GlacierEQ mega-skills atomic, compound, and mega capabilities from the canonical registry, including readiness and one-level pyramid expansion, before inventing a new skill"
---

# Mega Skills Bridge

Query the canonical [GlacierEQ/mega-skills](https://github.com/GlacierEQ/mega-skills) hierarchy from APEX. The executable ranks atomic skills, compound workflows, and mega missions, then expands a mega id into its compound members. It does not install skills, deploy, or claim host activation.

## The Prime Directive

```
RESOLVE THE CANONICAL MEGA-SKILLS GRAPH BEFORE CREATING A NEW SKILL
```

No exceptions. No workarounds. No shortcuts.

## When to Use

**Required:**
- A task may already be owned by an atomic skill, compound workflow, or mega mission in GlacierEQ/mega-skills.
- You need the readiness state (`behavior_verified`, `instruction_ready`, `implementation_unverified`) before routing work to a skill id.
- You need the required and conditional compounds under a mega id, and the members of those compounds.

**Skip:**
- The capability is one of the 19 portable engines already in this pack (`apex-runtime`, `apex-memory`, `polyglot-rosetta`, and the domain routers).
- You already hold a fresh mega-skills registry id from this same turn and only need to edit that repository.
- The question is which public GitHub project to adopt (`github-gem-seeker`).

## The Protocol

1. **Prefer a live checkout.** If `MEGA_SKILLS_ROOT` points at a GlacierEQ/mega-skills clone, pass `--root "$MEGA_SKILLS_ROOT"`. Otherwise the pinned catalog in `data/catalog.json` is used. The pin is a projection, not a claim that main is unchanged.
2. **Resolve.** Run `scripts/run.py resolve --query "<task>" --limit 5`. Add `--verified-only` when unverified or contract-incomplete records must not win.
3. **Expand.** When the top hit is a mega or you already know the mission id, run `scripts/run.py expand --id <mega-id>` and read required compounds plus their members.
4. **Show one record.** Preserve both `id` and `layer` from a resolve hit. Run `scripts/run.py show --id <id> --layer <atomic|compound|mega>` to retrieve that typed identity. Untyped unique identities and identical repeated records remain readable; distinct ambiguous matches return `ambiguous_id` (exit 2) rather than choosing a record by catalog order. Package paths are not copied.
5. **Doctor before trusting a pin.** `scripts/run.py doctor` recomputes the catalog integrity hash and rejects private-identifier leaks. A doctor failure means do not route from that catalog.

## Cognitive Traps

- Treating `instruction_ready` as behavior-verified. Instruction-ready means the contract text exists. Only `behavior_verified` (and compound `composition_ready` / mega `mission_contract_ready`) is a stronger readiness class. `--verified-only` still includes instruction-ready skills because the registry marks them ready; it drops `implementation_unverified` and `contract_incomplete`.
- Reading the pinned catalog as a live host install. Nothing here copies skills into `~/.agents` or runs mega-skills pipelines.
- Expanding a mega and assuming every member executable was executed. Expansion is a graph read.

## Guardrails

- Zero third-party Python dependencies. Stdlib only.
- Do not copy registry `path` or `entrypoint` fields into the projection. Some of those strings contain machine-local paths.
- If a purpose or selection sentence matches the public opsec denylist, the field is omitted and `purpose_omitted` is set. The omitted count is part of the catalog.
- This skill does not merge, deploy, send mail, or mutate the mega-skills registry.
- Rebuild the pin only from a fetched registry commit, then re-run doctor and the bridge tests. Do not hand-edit `data/catalog.json`.

## Connections

- `github-gem-seeker`: search public upstream tools before writing new code.
- `apex-orchestration-continuity`: seal a receipt after a routed change is actually verified.
- `godmode-unified`: evidence-gated loop once a skill id has been selected.
- `sequential-thinking`: use when the query itself is still ambiguous.
- Upstream contract: `GlacierEQ/mega-skills` `registry/skills.json`, `combo-skills.json`, `mega-skills.json`, `skill-readiness.json`.

## Executable

```bash
python3 skills/mega-skills-bridge/scripts/run.py doctor
python3 skills/mega-skills-bridge/scripts/run.py resolve --query "2D sprites tilemaps physics" --limit 3
python3 skills/mega-skills-bridge/scripts/run.py expand --id apex-accelerated-compute-mesh
python3 skills/mega-skills-bridge/scripts/run.py resolve --query "agent self-rates its output" --verified-only
```

Exit 0 and a JSON document on success. Exit 2 when the id is absent or ambiguous, or the query is empty.
