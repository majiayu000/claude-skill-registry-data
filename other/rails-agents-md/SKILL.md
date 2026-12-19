---
name: rails-agents-md
description: Use when a Rails project needs AGENTS.md established or maintained as the single normative agent entry, with per-tool files (CLAUDE.md, .cursorrules) referencing it instead of forking it, conventions backed by repository evidence, and verification commands an agent can run.
license: MIT
---

# Rails AGENTS.md

## Purpose

Establish and maintain the consuming repository's `AGENTS.md` as the single
normative entry that tells any coding agent how this Rails project is built,
verified, and extended — so a fresh session stops re-deriving conventions
from scratch and stops guessing verification commands. Per-tool files
reference `AGENTS.md`; they never fork it.

This skill governs the **consuming project's** `AGENTS.md`. The skill pack's
own root `AGENTS.md` (the pack repository's internal engineering contract)
is a different artifact with the same file name; do not merge their
contents or treat one as the template of the other beyond the structure
rules below.

## Activate when

- a Rails repository has agent-assisted work planned but no `AGENTS.md`
- `CLAUDE.md`, `.cursorrules`, `.codex`, or other per-tool files already
  exist and duplicate or drift from each other
- agent sessions repeatedly rediscover conventions, run the wrong test
  command, or miss the project's guardrails
- the project's conventions, CI, or verification commands changed and the
  agent entry must be brought back in sync

## Repository inspection

- inventory the existing agent-entry files: `AGENTS.md`, `CLAUDE.md`,
  `.cursorrules`, `.cursor/rules`, `.codex`, `.github/copilot-instructions.md`
- read `bin/`, `Rakefile`, and `lib/tasks` to find the real test and lint
  commands the project runs (its stack pack's command data first, e.g.
  `agentic-rails-pack#commands`; then `bin/rails test:system` and custom
  rake tasks)
- read CI workflows (`.github/workflows/`) for the commands that actually
  gate a merge, and prefer those over local conveniences
- read `config/` for Rails mode facts that shape agent work: API-only vs
  full app, test adapter defaults, load defaults, queue adapters
- find where decisions and conventions are recorded: `docs/adr/`,
  `docs/architecture/`, `README`, engine directories, established patterns
  in `app/` (service objects, concerns, validators — whatever this project
  actually uses)
- note the Ruby/Rails versions from `Gemfile.lock`, `.ruby-version`, and CI
  matrix — the entry must not encode APIs newer than the resolved runtime

## Decision rules

1. **One normative file.** `AGENTS.md` at the repository root is the single
   source of agent-facing truth. Every per-tool file becomes a pointer that
   references it (an import directive or an explicit "read AGENTS.md first"
   instruction) and adds nothing but tool-specific wiring it truly needs.
2. **Conventions need evidence.** Each stated convention names where it is
   enforced or visible: the test that fails, the RuboCop cop, the CI job,
   the directory where the pattern lives. A convention with no evidence is
   a proposal — confirm it with the user or delete it.
3. **Verification commands are copied from reality.** The commands in the
   entry are the ones CI runs. Never invent `bin/test`, `bin/check`, or a
   plausible-looking task; resolve the actual command from the repository
   and note what it requires (database, Redis, fixtures) before listing it.
4. **Keep it bounded.** Target under 150 lines of prose. The entry holds
   the operating sequence, verification commands, the architecture-decision
   index, and the small set of high-frequency conventions. Domain detail
   lives in owning documents the entry points to, not in the entry itself.
5. **Decision index, not decision dump.** Architecture decisions get one
   line each ("money is integer cents — see docs/adr/0007") linking to the
   durable record; the reasoning stays in the ADR, not the entry.
6. **Reference, never fork.** If a tool cannot import another file, its
   per-tool file says "AGENTS.md is the contract; read it first" and keeps
   only tool wiring (MCP registration, slash commands). Forked prose drifts
   and will eventually disagree with the normative file.

## Implementation procedure

1. Inspect the repository as above; list what the entry must state.
2. Write `AGENTS.md` with this skeleton, trimmed to what the repository
   actually justifies:

```markdown
# AGENTS.md — <project>

## What this is
One paragraph: what the app does, Rails mode, who it serves.

## Operating sequence for agents
1. Read this file, then the decision index below.
2. Inspect before changing: routes, schema, owning tests for what you touch.
3. Prefer existing conventions over invented ones.
4. Make the smallest coherent change; add or update tests for behavior.
5. Run the verification commands below before reporting.

## Verification commands
Resolved from the stack pack (`agentic-rails-pack#commands`):
- pack test command on <path>          # focused
- bin/rails test:system <path>    # system, needs JS driver
- pack lint command               # lint gate (CI runs it)
- bin/rails db:migrate:status     # migrations clean?

## Conventions (with evidence)
- Service objects under app/services (see app/services/ for the pattern).
- Money as integer cents (docs/adr/0007).
- No new top-level dependencies without a decision record.

## Architecture decision index
- 0007 integer cents — docs/adr/0007
- 0012 Sidekiq over Solid Queue — docs/adr/0012

## Where things live
- Routes, controllers, models, services, tests, ADRs — one line each.
```

3. Convert every existing per-tool file to a reference:

```markdown
@import ./AGENTS.md
```

   or, for tools without import support, a two-line pointer file that names
   `AGENTS.md` as the contract and defers to it.
4. Verify (below), then commit the entry with the per-tool pointer changes
   in one commit so reviewers see the before/after of the whole surface.

## Agent review checklist

- [ ] one normative file: every per-tool file references `AGENTS.md`, none forks prose
- [ ] every verification command resolves in this repository and exits 0 clean
- [ ] every convention names its evidence (test, cop, CI job, or directory)
- [ ] decision index entries are one line each and resolve to real records
- [ ] entry bounded; no ADR reasoning, tutorial prose, or secret-shaped values

## Anti-patterns / failure modes

- forking `AGENTS.md` content into `CLAUDE.md` and letting the two drift
- writing a tutorial or a novel: the entry is an operating contract
- listing conventions that no test, cop, CI job, or directory enforces
- inventing verification commands that do not exist in this repository
- encoding APIs from a newer Rails than `Gemfile.lock` resolves
- putting credentials, tokens, or anything secret-shaped in the entry
- duplicating ADR reasoning into the entry instead of indexing it
- per-directory `AGENTS.md` files when the repository has no such convention

## Verification

```bash
grep -l "AGENTS.md" CLAUDE.md .cursorrules 2>/dev/null  # pointers exist
<pack test command> && <pack lint command>              # listed commands run
```

- every command listed in the entry executes in this repository and exits 0
  on a clean tree
- every per-tool file references `AGENTS.md` and contains no forked prose
- a fresh agent session, given only the entry, picks the owning test file
  for a change and runs the correct verification command
- every entry in the decision index resolves to a real document

## Source foundation

Established for this pack's RFC 0001 (`docs/rfc/0001-agentic-rails-pack.md`)
from the Rails AI operating disciplines published at
https://rubyonrails.org/ai (project-level `AGENTS.md` as the normative entry;
per-tool files reference it). The reference-not-fork pattern is the one this
skill pack itself uses between its root `AGENTS.md` and its `CLAUDE.md`
pointer file.
