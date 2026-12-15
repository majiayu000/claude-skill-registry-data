---
name: okf-update
description: >
  Incrementally update an OKF knowledge base or agent memory with dedup-first
  upsert, episodic journal logging, and journal-to-concept consolidation (GC).
  Use after fixing a tricky bug, learning a user preference, 记一下踩坑, 更新知识库,
  沉淀规范, 整理记忆, or when the user invokes /okf-update.
argument-hint: "[--journal | --consolidate] <topic or finding>"
license: MIT
compatibility: >
  Works with Claude Code, Codex, Antigravity, WorkBuddy, CodeBuddy, and ZCode.
metadata:
  version: "0.4.0"
  author: "okf-ecosystem"
---

# OKF Update — Dedup-First Upsert & Consolidation

Keep the OKF repository clean and accurate during ongoing work without creating duplicate or noisy fragments.

## 0. Signal Filter (Write vs Skip)

- **Write**: User corrections, non-obvious gotchas (env/permissions/dependencies/invariants), changed build/test/deploy commands, architecture decisions, durable user preferences.
- **Skip**: Routine feature CRUD, obvious typos, one-off temporary edits — do **not** pollute the OKF repo with noise.

## 1. Classify the Write

- **Tier A — Episodic / Temporary (`--journal` or unverified trail)**:
  - Append a dated bullet entry to `journals/YYYY-MM.md`. Do not modify curated concept directories yet.
- **Tier B — Durable SSOT Concept (default for confirmed rules, schemas, preferences, gotchas, ADRs)**:
  - Proceed to Step 2 (Dedup-First Upsert).
  - **Procedural workflows (Playbooks)**: When a multi-step debugging, build, or deployment workflow succeeds repeatedly, distill it into `playbooks/<slug>.md` (`type: playbook`) using `assets/templates/playbook.md.tpl` (Trigger, Prerequisites, Steps, Pitfalls, Verification) rather than burying it in prose.
  - **Superseding obsolete concepts**: Instead of silently deleting an outdated concept that other docs link to, mark it `status: deprecated` with `superseded_by: <new_concept_id>` so search automatically demotes it and guides agents to the replacement.
  - **Personal profile compactness**: Keep `profile/preferences.md` concise and high-signal (recommended `<= 60` lines); merge or prune superseded lines instead of appending indefinitely.
- **Tier C — Memory Consolidation (`--consolidate`)**:
  - Read `journals/YYYY-MM.md`, extract durable patterns/rules confirmed as permanent, upsert them into formal concept files (Step 2), and mark consolidated journal lines with `[consolidated → [[target_path]]]`.

## 2. Dedup-First Upsert Procedure (Read-Before-Write)

1. **Search and read before writing** (use `okf search` or `"<abs-skills-root>/okf/scripts/okf_check.py" search <root> "<topic>" --outline`):
   - If a matching concept exists → **always read the full existing file first** and check write protection:
     - If `protected: true` or `trust: verified` in frontmatter, **do not silently overwrite or delete**; record the proposed change in `journals/YYYY-MM.md` and ask the user before forcing an update (`--force`).
     - Otherwise **update in place** (merge new facts, remove contradicted stale lines).
   - Only create a new file if no existing concept covers the topic.
2. **Enforce frontmatter, security & size**:
   - Ensure `type` is present and update `updated_at` to today (`YYYY-MM-DD`).
   - Add `aliases` for common bilingual abbreviations/synonyms (e.g. `aliases: [WAU, 周活]`) and `code_refs` when the rule governs specific source files or globs (e.g. `code_refs: ["src/auth/*.py"]`).
   - Add `citations` pointing to source files, PRs, or `[[sources/...]]`.
   - Never write raw secrets, API keys, or private keys into OKF files (use env var names like `$OPENAI_API_KEY`).
   - Keep the file under **200 lines**; split and link via `[[wiki-links]]` or `[label](relative/path.md)` if longer.
3. **Maintain graph & index**:
   - Add explicit `[[root-relative-path]]` (or standard relative Markdown) links to related concepts.
   - Register any new file in its nearest ancestor `index.md`.

## 3. Validate & Report Diff

Run `okf lint <root>` (or `python3 "<abs-skills-root>/okf/scripts/okf_check.py" lint <root> --security`, resolving `<abs-skills-root>` from this `SKILL.md`'s parent directory). Report files updated/created, new links, and lint/security status.
