---
name: skills-audit
description: >-
  Audit Mikka repository skills and living field-note logs for bloat, overlaps,
  broken symlinks, frontmatter or invocation drift, policy conflicts, and stale
  since/holds-while entries. Use when pruning skills, checking duplicate UI/UX
  or workflow entry points, auditing .claude/skills or .agents/skills, or
  reviewing living logs for retirement or escalation.
---

# Mikka Skills & Living-Log Audit

Read-only by default: inventory every skill and living operational log, verify references before proposing any removal, and enforce Mikka's Escalation Ladder (`structure > lint > rule > style`) so guidance stays sharp instead of accumulating sediment.

Before auditing, read `AGENTS.md`, `.claude/skills/README.md`, `.claude/skills/writing-for-agents/SKILL.md`, `.claude/skills/writing-for-agents/SKILL-MECHANICS.md`, and `docs/engineering/HANDBOOK.md#escalation-ladder-and-living-log-freshness`.

## 1. Inventory & Symlink Integrity

Scan every skill root present in the checkout:
- `.claude/skills/` (primary project skill catalog)
- `.agents/skills/` (Codex exposure links plus standalone skills such as `local-first`)
- When working with an official UI overlay, `.hosted-ui/.claude/skills/` (or `mikka-hosted-ui/.claude/skills/`)

Record and check:
1. **Counts**: total directories in `.claude/skills/`, real directories vs symlinks in `.agents/skills/`, and whether any directory is missing `SKILL.md`.
2. **Symlink health**: confirm every symlink in `.agents/skills/` resolves to a live `../../.claude/skills/<name>` directory (zero dangling or circular links), and confirm every Mikka-authored skill that Codex must reach has a matching `.agents/skills/<name>` link.
3. **Registry & license parity**: confirm every directory in `.claude/skills/` is documented in `.claude/skills/README.md` (with upstream commit or Mikka-authored status) and retains its license entry in `.claude/skill-licenses/` or its own directory.
4. **No-scripts rule for Mikka-authored skills (public `aspectly-labs/Mikka`)**: In public `aspectly-labs/Mikka`, Mikka-authored skills and adapters must be **pure Markdown with zero executable scripts**. Flag any script file added inside a public Mikka-authored skill directory, and note vendored upstream scripts separately. Private `mikka-hosted-ui` prototype and design-loop tooling under `mikka-design-prototype` (such as `scripts/build-runtime.{sh,mjs}`) and `.agents/design-loop/` is explicitly exempt.

*Done when*: full inventory counts, symlink checks, registry drift, and any unexpected scripts are listed with exact paths.

## 2. Overlap, Duplicate & Router Check

Group all active skills by user job and trigger domain (for example: UI provenance/craft/UX audits, iOS/Expo, browser QA/testing, PR/code review, debugging/COE, docs/ADRs, PostgreSQL, security, Git workflows).

Flag:
1. **Competing entry points**: two or more model-invoked skills claiming overlapping trigger phrases without an explicit **Canonical Entry Point vs Subordinate Reference** row in `.claude/skills/README.md`.
2. **Direct duplicates**: vendored skills whose entire job is already owned by a Mikka Tier 1 document, a Mikka-authored skill, or a pinned Alex-requested skill.
3. **Unreferenced or off-stack skills**: skills targeting stacks or tools Mikka does not use (e.g., retired frameworks, unconfigured cloud providers, or external skill installers).

### Mandatory Removal Safety Gate

**Never delete or recommend deleting any skill without running a repository-wide grep first**:

```bash
git grep -n "<skill-name>" -- scripts/ tests/ .github/ AGENTS.md docs/ .claude/skills/ .agents/
```

Classify each removal candidate:
- **Protected (do not remove)**: referenced by CI tests, `scripts/`, `AGENTS.md`, `docs/`, inbound cross-skill hand-offs, or explicit Alex decisions in `.claude/skills/README.md` or `docs/design/decisions/`. Demote to a **Subordinate Reference** instead if it overlaps a canonical entry point.
- **Safe to prune**: zero code, test, doc, or inbound cross-skill dependencies, and clearly redundant, off-stack, or contradictory to Tier 1 rules. Update `.claude/skills/README.md` and `.claude/skill-licenses/` in the same PR.

*Done when*: every overlapping cluster maps to one canonical entry point, and every prune candidate carries its exact `git grep` reference count.

## 3. Description, Invocation & Boundary Audit

Check every `SKILL.md` frontmatter and body against `writing-for-agents` and Mikka boundaries:

1. **Name parity**: compare YAML `name:` against the parent directory name. Flag mismatches (distinguish pinned vendored upstream names from Mikka-authored skills, which must match exactly).
2. **Invocation budget (`disable-model-invocation`)**:
   - Model-invoked skills (omitting `disable-model-invocation`) load their `description` into context on every turn. Flag bloated descriptions, duplicate synonym branches, or hand-only workflows that should set `disable-model-invocation: true`.
   - User-invoked skills (`disable-model-invocation: true`) carry a one-line human summary with trigger lists stripped.
3. **Policy conflicts**: flag any skill instructing behavior forbidden by `AGENTS.md` — such as interactive rebase/force-push/squash merges, unpinned `npx skills add` installs, re-theming paid blocks away from top-product references, permission/consent approval prompts, or reviving retired repo-wide browser E2E CI.
4. **Public/private split**: verify zero UI source/tokens (`scripts/no-public-ui.test.mjs`) and zero competitor source internals, bundle names, or offsets (`scripts/no-competitor-source.test.mjs`) appear in public skills.

*Done when*: every frontmatter mismatch, context-load bloat, policy conflict, and split violation is recorded with `file:line`.

## 4. Stale-Skill & Dead-Reference Check

Inspect skills for sediment and broken pointers:
- Broken relative Markdown links or missing local files referenced inside `SKILL.md`.
- References to unvendored sibling skills or absent upstream scripts (such as missing `scripts/*.py` or `docs/orchestration-policy.md`) that are not explicitly handled as optional.
- References to retired Mikka authorities, stacks, or gates (e.g., retired Next.js/Vercel runtime or retired browser E2E CI).

*Done when*: every stale pointer or dead dependency is verified against files on disk.

## 5. Living-Log Freshness & Escalation Check

Audit operational field-note logs — starting with `.agents/acceptance/common-mistakes.md` and any other living lessons/gotchas log in the repo — against `docs/engineering/HANDBOOK.md#escalation-ladder-and-living-log-freshness`:

1. **Require expiration metadata**: every active living-log entry must carry:
   - `since`: ISO date (`YYYY-MM-DD`) when first recorded.
   - `holds-while`: verifiable condition under which the note remains true.
   - `why_not_code`: why a Layer 1 (structure) or Layer 2 (lint/CI gate) guard does not enforce it yet.
2. **Test each `holds-while` condition against current `main`**:
   - **Expired** (condition no longer holds, fixed structurally, or covered by a CI gate) → **Retire** (remove from the living log; link to the owning gate or Tier 2 provenance if needed).
   - **Recurred (2nd+ occurrence)** while still at Layer 4 (`style`/field note) or Layer 3 (`rule`) → **Escalate** up at least one layer on `structure > lint > rule > style` instead of appending more prose to `AGENTS.md` or skills.
   - **Missing metadata** → **Backfill** `since`, `holds-while`, and `why_not_code` with concrete evidence.

*Done when*: every living-log entry is classified as `KEEP (valid holds-while)`, `BACKFILL`, `ESCALATE`, or `RETIRE`.

## Required Output Format

Return a concise, evidence-backed report with these sections:
1. **Inventory & Symlinks**: exact counts across `.claude/skills/` and `.agents/skills/`, dangling/missing links, registry parity, and unexpected scripts.
2. **Overlap & Canonical Routing**: competing clusters, canonical entry point vs subordinate references, and any prune candidates with exact `git grep` proof.
3. **Frontmatter, Invocation & Policy Findings**: `file:line` list of name mismatches, context-load issues, policy contradictions, and public/private split issues.
4. **Stale Skills & Dead References**: broken links, missing sibling files, and retired stack references.
5. **Living-Log Freshness & Escalation Table**: `Log / Entry | since | holds-while | Status (KEEP / BACKFILL / ESCALATE / RETIRE) | Next Layer / Action`.
6. **Recommended Next Actions**: smallest safe PRs separated into read-only findings vs safe zero-reference deletions vs escalations to code/lint gates.
