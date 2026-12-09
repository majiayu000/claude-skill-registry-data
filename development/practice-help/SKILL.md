---
name: practice-help
description: "Advise on how to run work under Komputa Practice: risk tier, matching playbook, skills per step, and docs to read. Use when asked which skill, tier, or process fits. Advisory only; starts no work."
metadata:
  author: "Komputa"
  version: "1.1"
---

# Practice help

Advise on how to run the work. Do not start it. The published docs and project playbooks are generated from `process/playbooks.toml` and `process/skills.toml` (bundled skills only; no external or personal skills required), verified by `scripts/playbooks.py check`.

## 1. Learn the task

Take the task from the operator's words. When it is unclear, ask one question: what should a user be able to do when this is done? Read the repo's `AGENTS.md` or `CLAUDE.md` when there is one, because a repo's own rules win over this advice.

## 2. Find the guidance

Search the `komputa-docs` MCP server when it is connected. Otherwise read `https://docs.komputa.io/llms.txt` and the local practice files / pages below.

| Need | Source |
|---|---|
| The playbook for this kind of work | `/guides/playbooks` and `process/playbooks.toml` (new app, new feature, bug fix, UI change, new function, refactor, investigation, unattended, delivery, correction, resume) |
| Which bundled skill to use, for what | `/reference/playbook-skills` and `process/skills.toml` |
| A repo that already exists | `/guides/existing-codebase` |
| Judge or rescue agent-written code; defences for AI code weaknesses | `/explanation/ai-code-generation-weaknesses` |
| Large, multi-PR, or overnight work | `/guides/large-work`, `/guides/overnight` |
| Watching unattended runs and on-demand briefings | `docs/operator-inbox.md` and the `briefing` skill (local Herdr Operator Inbox `herdr/sitrep-live/`, alert webhook `scripts/alert-webhook.sh`, transcript reader `scripts/last-reply.mjs`, collector `scripts/sitrep-brief.py` — replaces the retired Sitrep Live web hub archived at `archive/sitrep-live-v0.7.6`) |
| Roles and verification boundaries | `/explanation/roles` |
| Slimmed working rules | `rules/working-rules.md` (and `rules/leadonly-rules.md` only when orchestrating external Herdr workers) |
| Machine-enforced guards and CI checks | `docs/enforcement-matrix.md` and `gates/gates.json` (7 active PreToolUse guards plus prompt nudges) |

## 3. Give the advice

Reply in this order. Keep it short.

1. **Tier and why.** Tier 1: a fix, a rename, docs, a refactor, or no new user-visible behaviour. Tier 2: new or changed user-visible behaviour. Tier 3: security, money, irrecoverable data, private content, or a shared production service. Use the lowest tier that fits.
2. **The playbook** by name, with its docs page.
3. **The skills**, in the order of the playbook's steps, one line each on why. Recommend the bundled practice skills (`house-architecture`, `house-python`, `house-typescript`, `house-dotnet`, `house-shell`, `house-delivery`, `house-otel`, `briefing`, `herdr`, `standards-feedback`) that fit the task; mention optional `pstack` workflows only when enabled in the repo (`pstack_plugin: true`) and installed in the session. Keep global skills lean, and when the task would clearly benefit from a parked or repo-scoped skill (for example in `.agents/skills/` or a local skill library), suggest reading it on demand or linking it per-repo.
4. **The process size and client tooling.**
   - **Antigravity (primary):** Tier 1 stays in-session with tests and one live run. Tier 2 follows the shaping gate — `/grill-me` when scope is vague, then a 1-page Brief/Plan Artifact (`RequestFeedback: true`) before editing code, optional Google Stitch (`stitch` MCP) screens/`DESIGN.md` for UI work, `update_steps`, one owner, and an independent verifier via `invoke_subagent` (`Workspace: "share"` or `research`). Tier 3 adds one test per High threat-model risk and an adversarial review on a different model. Use `/goal` or `/schedule` for unattended runs, and `herdr` plus the Operator Inbox (`docs/operator-inbox.md`) for watched multi-worker terminal builds.
   - **Pi and Claude Code (peers):** run the same rules and 7 active PreToolUse guards in parity (`adapters/pi/`, `~/.claude/hooks/`), using native subagents or Herdr `verifier`/`reviewer` roles for Tier 2 and Tier 3.
5. **What the operator decides**, and the first command or prompt to type.

Say `Default taken:` for any guess about the work.

## 4. Check what is already there

Before advising a new rule, guard, or skill, check `docs/enforcement-matrix.md` and `gates/gates.json` (7 active PreToolUse guards: `block-dangerous-git`, `block-secret-write`, `block-credential-read`, `block-operator-screen`, `block-foreground-wait`, `block-destructive-delete`, `block-name-kill`, plus prompt nudges). Harden the highest layer of the quality funnel (`codebase -> static analysis -> verification -> prose`). A recurring mistake or systemic gap in the rules goes to `standards-feedback`.
