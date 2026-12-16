---
name: add-skill
visibility: public
category: meta
description: Scaffold + register (or retire + de-register) an A2MC skill so the registry steps are never half-done. Use when the user or agent wants to create a new capability — "add a skill", "create/scaffold a skill", "make this reusable as a skill", "distill X into a skill" — OR to remove one — "remove/retire/delete the X skill". Writes (or deletes) the SKILL.md, and registers (or de-registers) it across all THREE human-facing registries (the README 'Current skills' table, docs/a2mc_reference/skills_catalog.md, AND the AGENTS.md 'At a glance' table), runs the mechanical drift check, and stops for human review before commit. Human-gated.
allowed-tools: [Read, Glob, Grep, Write, Edit, Bash]
modes:
  requires_fates: false
  nutrient_pathway: any
  scope: [meta]
  summary: "Scaffold + register a new skill; meta machinery, model-agnostic."
gates:                     # the checkers that judge this skill's steps; the field runs nothing
  - tool: tools/check_skill_registry.py   # check 1: registry parity, frontmatter, cited paths, gates
    when: commit
    blocks: true
  - tool: tools/validate_agent_surface.py   # check 4: the shipped skills carry no private path or name
    when: commit
    blocks: true
  - tool: tools/check_harness_change_logged.py   # check 28: a changed harness component carries a dev log in the same commit
    when: commit
    blocks: true
    args: --staged
---

# add-skill — scaffold/retire + (de-)register an A2MC skill

A2MC has **three** human-facing registries that must stay in sync with the skills dir (the
README "Current skills" table, `docs/a2mc_reference/skills_catalog.md`, and the AGENTS.md
"At a glance" capability table), so the "create the SKILL.md and update the registries" step
is easy to half-do. `tools/check_skill_registry.py` enforces **4-way parity** (disk ↔ README
↔ catalog ↔ AGENTS.md). This skill does
all of it and verifies it mechanically. Conventions live in `.claude/skills/README.md`
("Adding a new skill", "Refining a skill", anti-patterns).

## When to fire

- The user asks to add/create/scaffold a skill, or to distill an existing procedure into one.
- The agent recognizes a **recurring** pattern (across ≥2 dev logs, under `memory/dev_logs*/`, or
  calibration logs, under `use_cases/{Model}_{Case}/memory/logs/`) worth making reusable — propose it; don't self-create silently.

## Procedure

> **Paths are relative to the repo root.** Every path below (`.claude/skills/…`, `README.md`,
> `docs/a2mc_reference/…`, `AGENTS.md`) assumes your cwd is the A2MC repo root. If unsure, anchor first —
> `A2MC_ROOT="${A2MC_ROOT:-$(git rev-parse --show-toplevel)}"; cd "$A2MC_ROOT"` (verify `a2mc_config.sh`
> is there). `A2MC_ROOT` is unset until a site config is sourced, so derive it; never write `$A2MC_ROOT/…`
> while it is empty (that expands to the filesystem root).

1. **Is it skill-worthy?** Per the README anti-patterns: not a one-off (wait for the pattern
   to repeat), not a paraphrase of `CLAUDE.md`. A skill encodes the easy-to-get-wrong
   conventions, not an essay.
2. **Name + scope.** Pick a kebab-case `<name>` (A2MC skills are **unprefixed** —
   `rebuild-rag`, not `a2mc-rebuild-rag`). The dir name becomes the `/<name>` invocation.
   **Branch-scoped:** skills are per-branch — a skill that only makes sense on a version-pinned
   manuscript branch doesn't belong on `main` (and vice-versa). Note the branch fit in
   the skill's Notes.
3. **Write `.claude/skills/<name>/SKILL.md`:**
   - `name:` matching the dir; `description:` = the trigger the harness matches (what it does
     + when to use + example phrasings — the highest-leverage line).
   - **`visibility:` + `category:` (required, enum-validated by `check_skill_registry.py`):**
     `visibility: public|private` — `private` = A2MC-dev-only (excluded from the public demo; the
     sync derives its exclude list from this field, and wrap the skill's registry rows in a
     private-comment block); default `public`. `category: phase|calibration|model-dev|meta|kb-build|authoring`
     — pick the group (schema table in `.claude/skills/README.md`).
     **Visibility is WHOLE-SKILL, and that is a decision, not a limitation (PI, 2026-08-29).** There is no
     private SECTION inside a skill: `filter_private` runs over a fixed file list that does not include
     `SKILL.md` bodies, so a `<!-- private -->` block in one would ship the text AND the markers. Do not add
     skill bodies to that list. **When one step applies only to a private clone, write a mode-aware
     CONDITIONAL instead** — `onboard-session`'s framework-log step runs only if `memory/dev_logs*/` exists,
     so both clones run the same skill and it is correct in each. Splitting the text would ship the public
     reader a skill with a hole in it and leave two versions to keep in sync.
   - **`gates:` (optional; validated by `check_skill_registry.py`, class GATES):** for each step a
     checker judges, declare that checker: `tool`, `when` (`commit` | `build` | `submit` |
     `source-read` | `turn-end` | `edit`), `blocks`, and an optional `args` (schema in
     `.claude/skills/README.md`). Declare only a moment at which something really runs the tool; the
     check refuses one that nothing runs then. A checker newly wired for the skill's step is declared
     in the same commit, or the registry check reports it as undeclared.
   - Body: short purpose → decision tree → numbered recipes (ready-to-run bash, use `$PY` for
     Python-3.10 RAG ops) → guardrails/footguns → cross-references.
   - **The body holds rules, and no case's measurements.** A skill is generic by design, including
     one written from a model's first case: state what to do and at most one clause of why, and
     leave the case's numbers (run times, counts, percentages, a bound that was used) in the case's
     logs, cited by path. The measured episode behind a rule belongs in the changelog, which does
     not ship (the `refine-skill` guardrail "Generic and concise").
   - End with a **`## Changelog`** seeded with a dated "Initial version — distilled from
     <source>." line. **It must be the LAST section — never put a section after it.** The public
     sync strips a skill's changelog (development history: dated entries naming dev logs, versions
     and the defects behind each edit), and it strips from the heading to the next `## ` heading, so
     anything below the changelog is what a strip can silently take with it. Enforced by
     `tools/check_skill_registry.py` (CHANGELOG-LAST).
   - **Public-sync aware:** skills ship to the public demo via this branch's sync leg (`sync_adapterkit_to_public.sh` here; `sync_to_public.sh` is main's and does not exist on this branch). No
     secrets; host-path tokens are advisory-OK on the demo leg (the leak scan), but prefer
     `$PY` / relative paths / `<placeholders>` over hardcoded personal paths.
4. **Register in all THREE registries (the manual step):**
   - add a row to the **"Current skills" table** in `.claude/skills/README.md`
     (`| [<name>](<name>/SKILL.md) | triggers when… |`);
   - add a **`### \`<name>\`` entry** to `docs/a2mc_reference/skills_catalog.md` (Purpose /
     Invoke when / Backing tools / Key discipline — match the existing entries; if it's part
     of a group like the KB-build pipeline, place it there);
   - add a **`| \`<name>\` | … |` row** to the **"At a glance" capability table** in
     `AGENTS.md` (the public, harness-neutral operating contract — an un-enforced skill here
     is exactly how AGENTS.md silently drifts from what ships).
5. **Verify mechanically:** run `python3 tools/check_skill_registry.py` — it must exit 0
   (confirms **4-way parity** disk ↔ README table ↔ catalog ↔ AGENTS.md, `name:`↔dir, and the
   `## Changelog`). A DRIFT failure means you missed a registry in step 4. It also
   **strict-parses each SKILL.md frontmatter** (`yaml.safe_load`), so a YAML error — most
   commonly an unquoted `: ` (colon-space) in the `description:` line — fails here as
   `FRONTMATTER-YAML` (no separate pytest run needed; the checker and
   `tests/test_offline_agent_mode.py` agree). **Avoid `: ` inside a `description:`; use ` — `.** For a
   **Tier-2 runtime** check, `python3 tools/smoke_test_skills.py` actually runs the read-only backing
   commands the skills document and asserts exit 0 + sane output — it catches a broken/renamed backing
   command that the static check (which only confirms the path *exists*) cannot; run it when the new skill
   has a runnable read-only backing command.
6. **Stop for human review.** Then, after verifying the branch (CLAUDE.md Rule #11), commit
   (`.claude/skills/<name>/` + README + catalog + AGENTS.md) with a plain no-attribution message, and
   write a brief dev_log (the `log` skill) on why it was extracted and from which logs. Do
   not commit unreviewed; do not public-sync (separate explicit action).

## Removing / retiring a skill

Symmetric to adding — de-register from the SAME registries, or the drift check fails. The
add-only asymmetry is exactly how a deleted skill leaves stale registry rows behind.

1. `git rm -r .claude/skills/<name>/`.
2. Remove its entry from all **THREE enforced registries**: the "Current skills" table row in
   `.claude/skills/README.md`, the `### \`<name>\`` entry in `docs/a2mc_reference/skills_catalog.md`,
   and the "At a glance" row in `AGENTS.md`. Also prune its row from the "A2MC Skills" table in
   `CLAUDE.md` (the private dev doc — NOT checker-enforced, so the easiest to forget).
3. **Prune cross-references:** `grep -rn "<name>" .claude/skills docs AGENTS.md CLAUDE.md` — any
   sibling skill that routes to or cites the removed one (a stale citation becomes a DEAD-REF).
4. **Verify mechanically:** `python3 tools/check_skill_registry.py` must exit 0 — a DRIFT means a
   registry still lists the removed skill; a DEAD-REF means a `SKILL.md` still cites it.
5. Human review, verify branch (CLAUDE.md Rule #11), commit, and dev_log why it was retired.

> The same symmetric-removal discipline applies to a **memory**: prune its `MEMORY.md` index line
> + any `[[link]]`. `tools/check_memory_bucket.py` now flags a dead `MEMORY.md` link as an error —
> the memory analog of the DRIFT check.

## Guardrails

- **Ask what governs the file before you edit it:** `python3 tools/harness_query.py --touches .claude/skills/<name>/SKILL.md`. It names every numbered check gated on that path, the skill (if any) describing each, and the OFF-PATH readers a gate cannot show — `visibility:` is read by both sync legs, `modes.scope` by `tools/skill_models.py`, and the registry rows live in four files. That last group is what makes a skill file unusual: most of its contract is enforced from somewhere its own path never mentions. Use `--contract '<token>'` before changing a field name or a rule, since it lists every tracked file carrying that token and a contract here is almost never in one place. `tools/generate_harness_graph.py` draws the same chain for a human; the query is the same derivation for an agent.
- **Register in all THREE or it drifts** — never finish without the README-table row, the
  catalog entry, AND the AGENTS.md "At a glance" row. `tools/check_skill_registry.py` (step 5)
  is the enforceable 4-way-parity backstop; wire it into CI / pre-commit so the invariant holds
  even when this skill isn't used.
- **Minimal procedure** — if it's one obvious step, it may not need to be a skill.
- **Branch-scoped** — don't bake one branch's specifics (a pinned API, a manuscript flow)
  into a skill meant for another. Re-evaluate before copying across branches.
- **Human-gated** — propose + review before commit, consistent with the
  `curate-knowledge` / `inject-knowledge` write-gate stance (a skill is a contract).

