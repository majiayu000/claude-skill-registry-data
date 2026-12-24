---
name: writing-skills
description: Use when authoring, pruning, or testing an agent SKILL.md — trigger descriptions, progressive disclosure, skill TDD, and cross-harness portability across Claude Code, Codex, Antigravity, OpenCode, omp, Grok. Not automate (which automation to add), ux-writing (UI copy) or lean (code).
metadata:
  author: Matt Butler
---

# Writing Skills

Author, prune, and verify agent skills (`SKILL.md`) that trigger reliably,
stay compact under compaction, and work across all six supported harnesses
(**Claude Code**, **Codex**, **Antigravity**, **OpenCode**, **omp**, and
**Grok**).

A skill is a prompt asset with two scarce budgets: **context load** (what
stays in the model's window) and **cognitive load** (what the reader or
agent must keep straight). Every sentence that fails to change agent
behavior spends both budgets for nothing.

## Process

### 1. Check triggers, overlap, and invocation mode

Before drafting a line, confirm the skill deserves its own slot in the
router's namespace:

- Inventory existing skills (in this repo: `tools/protocol.py`
  `UTILITY_SKILLS` and stage lists; elsewhere: installed `SKILL.md`
  files). Read the nearest neighbors' descriptions.
- Name the exact collision risk — if an existing skill already owns the
  same trigger, sharpen or extend that skill instead of adding a competing
  entry.
- Decide whether the skill is **user-invoked** (explicit command/ask,
  owns a clear verb) or **model-invoked** (dispatched from natural-language
  context). That choice sets how tightly the description must define
  triggers and `Not X` boundaries.

Read [`references/description-tuning.md`](references/description-tuning.md)
before drafting the frontmatter `description:`.

### 2. Run a RED baseline scenario first

Read [`references/skill-tdd.md`](references/skill-tdd.md) now. Do not draft
instructions from imagination:

- Write 1–3 realistic pressure scenarios (including one shortcut or edge
  case where an agent normally cuts corners).
- Run them *without* the new skill loaded and record the exact failures,
  omissions, or rationalizations.
- Those observed failures are the specification. Everything else is
  speculation to cut.

### 3. Draft a lean, harness-neutral `SKILL.md`

Use **progressive disclosure** in three layers:

1. **Metadata** (`name`, `description`) — always loaded for routing;
   trigger-only, bare YAML scalar, `< 300` chars and `<= 1,024` UTF-8 bytes
   with explicit `Not X` disambiguation against nearest neighbors.
2. **`SKILL.md` body** — loaded on activation; keep well under `20,000`
   bytes so late sections (such as Rules) are not clipped after context
   compaction. Put only the core decision path and rules here.
3. **`references/`** (and optional scripts/assets) — loaded conditionally
   at the step that needs them, every file linked from `SKILL.md` so no
   reference ships dead.

Authoring standards:

- **Explain the *why*, not brittle ALL-CAPS bans.** A model generalizes a
  reasoned rule to novel cases; it routes around a bare prohibition.
- **Delete no-ops and sediment by default.** Drop restatements of obvious
  competence, duplicate checklists, and stale notes from earlier drafts.
- **Keep instructions portable across all six CLIs:**
  - Use neutral invocation wording (`/<skill>` on Claude Code,
    Antigravity, OpenCode, Grok; `$<skill>` on Codex; `/skill:<skill>` on
    `omp`).
  - Never emit non-portable `omp`-only URI schemes or bare Claude-only
    context-reset commands outside fenced examples.
  - Keep every markdown link inside the skill directory (self-contained);
    reference repo-root docs or tools in code spans, and invoke shipped
    scripts relative to `<this skill's directory>/../../tools/`.

### 4. Validate deterministically

Never duplicate linter or eval logic inside a skill. Run the deterministic
tools that already exist:

In this repo:

    python3 <this skill's directory>/../../tools/lint.py
    python3 <this skill's directory>/../../tools/trigger_eval.py --offline
    python3 <this skill's directory>/../../tools/kb.py drift
    python3 <this skill's directory>/../../tools/run_tests.py

Outside this repo, run portable equivalents before finishing:

- Parse YAML frontmatter strictly (bare scalar `description`, matching
  `name`, zero duplicate keys).
- Check `description` length (`<= 300` chars and `<= 1,024` UTF-8 bytes)
  and `SKILL.md` byte size (`< 20,000` bytes).
- Verify every local file referenced from `SKILL.md` exists (case-exact)
  and every file under `references/` is referenced.
- Check lexical overlap against neighboring skill descriptions.

Offline lexical diagnostics are free tripwires, never maturity evidence.

### 5. GREEN–REFACTOR iteration and registration

- Re-run the step-2 baseline scenarios with the draft skill loaded
  (**GREEN**). Confirm the recorded failure modes actually disappear.
- Tighten only the gaps that still fail, then do a ruthless pruning pass
  (**REFACTOR**): cut any paragraph whose removal does not re-introduce a
  failure.
- When adding a new skill to a plugin repo, update every required
  taxonomy surface (`tools/protocol.py` `UTILITY_SKILLS`, `README.md`,
  `docs/assets/skill-map.svg`, `LEDGER.md` starting at `draft`, all three
  plugin manifests with **no version bump**, and `evals/routing.json`
  with `direct`, `situational`, and `near-miss` cases).

## Credits

Concepts are restated in this repo's voice — no upstream text copied
verbatim:

- **mattpocock/skills** (MIT) — `write-a-skill` / `writing-for-agents`:
  context vs cognitive load budgets, delete-by-default pruning of no-ops
  and sediment, conditional reference pointers, user-invoked vs
  model-invoked trigger distinction.
- **obra/superpowers** (MIT) — `writing-skills`: RED-GREEN-REFACTOR TDD
  for skills using baseline pressure scenarios, trigger-only descriptions
  over workflow summaries.
- **anthropics/skills** (Apache-2.0, also noted in `NOTICE`) —
  `skill-creator`: three-layer progressive disclosure, explain-the-why
  over brittle bans, and eval-driven iteration.

## Rules

- Do not write a skill description as a step-by-step workflow summary;
  keep it trigger-focused and disambiguated with `Not X` boundaries.
- Do not skip the RED baseline scenario — prose written before observing a
  failure mostly guards against problems the model does not have.
- Never duplicate `tools/lint.py` or `tools/trigger_eval.py` logic inside
  a skill body.
- Never bump plugin manifest versions when authoring a skill on a feature
  branch, and never graduate a skill past `draft` in `LEDGER.md` without
  real run evidence.
- Keep `SKILL.md` under `20,000` bytes and portable across Claude Code,
  Codex, Antigravity, OpenCode, `omp`, and Grok.
