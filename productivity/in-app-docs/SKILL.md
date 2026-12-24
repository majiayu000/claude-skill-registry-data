---
name: in-app-docs
description: >-
  Update and wire in-app documentation guides (services/api/src/ge_api/docs_seed/*.json),
  contextual targets (web/src/lib/docs-targets.ts), and data-docs-target anchors.
  Use whenever adding or updating in-app guides, section bindings, or UI documentation targets.
---

# In-App Documentation Maintenance

Use this workflow whenever updating starter guides in `services/api/src/ge_api/docs_seed/` or contextual bindings in `web/src/lib/docs-targets.ts`.

## 1. Ground Every Fact in Code Before Writing Prose

Never write limits, CLI commands, file paths, or UI labels from memory. Verify each claim against its source of truth:

- **OKF backing notes**: the guide's current `"source_refs"` entries and any relevant notes under `okf/` (`okf/architectures/*.md`, `okf/datasets/*.md`, `okf/runbooks/*.md`, `okf/adrs/*.md`, `okf/research/*.md`, `okf/schemas/*.md`; keep `"source_refs"` updated with the backing `okf/` paths)
- **Task & Harness contracts / limits**: `packages/ge-cli-core/src/ge_cli_core/harness_package.py`, `packages/ge-core/src/ge_core/repo_tasks.py`
- **API & Settings limits**: `services/api/src/ge_api/services/api_keys.py`, `services/api/src/ge_api/routers/settings.py`, `services/api/src/ge_api/routers/orgs.py`, `packages/ge-core/src/ge_core/credentials/usage.py`
- **CLI subcommands & scaffold outputs**: `cli/src/ge_cli/`
- **UI labels, tabs & lazy-loaded sections**: `web/src/app/(app)/`

Write concise technical documentation: the least a reader needs to use each section of the page, and no more:
- Explain **what each UI surface does** and **how to use or build for it** in execution order, including rendered table columns, action buttons, and prerequisites (e.g., creating an API key in `/settings?section=api-keys` or connecting GitHub in `/settings?section=repositories`).
- Include concrete `codeBlock` examples (directory layouts, `task.toml`, `se.toml`, `se` CLI commands) and external citations where relevant (e.g., `https://harborframework.com/docs` for Harbor task/adapter structure).
- Focus on user-facing behavior and technical contracts; omit internal turn-by-turn state-machine trivia.

## 2. Single Source of Truth in `DOCS_TARGETS`

1. Register every target key in `web/src/lib/docs-targets.ts` (`DOCS_TARGETS`).
2. Put capability gates (`audience: "admin" | "write"`) and route boundaries (`hostExactPaths` for exact routes, `hostPaths` for prefix matches, `excludedPaths` for literal prefix exclusions, and `excludedPathPatterns` for regex exclusions on dynamic segments) directly on the `DOCS_TARGETS` row so `docsTargetAccessible` and `docsTargetHostsPath` enforce them from one registry -- never in ad-hoc sets in `web/src/components/docs/docs-reader.tsx`.
3. If a `data-docs-target` element is conditionally unmounted on a sub-route, exclude its literal prefix via `excludedPaths` (e.g., `"/harnesses/versions"` for `/harnesses/versions/[id]`) or match dynamic segments via `excludedPathPatterns` on the `DOCS_TARGETS` entry so `docsTargetHostsPath` navigates back to a host route on reveal.
4. Ensure any section container with `data-docs-target` that can be revealed programmatically has `tabIndex={-1}` so `DocsProvider` (`web/src/lib/docs-context.tsx`) can focus it.

## 3. Seed Format & Migration Invariants

1. `services/api/src/ge_api/docs_seed.json` is a list of relative file paths (`docs_seed/<slug>.json`).
2. Format `"blocks"` in `services/api/src/ge_api/docs_seed/<slug>.json` with **one compact JSON line per block** so comprehensive guides stay well under the 1,000-line file limit, and always populate `"source_refs"` with the backing `okf/` file paths.
3. Every `targets` entry in `services/api/src/ge_api/docs_seed/<slug>.json` must reference a registered `DOCS_TARGETS` key and a `block_id` that exists in that file's `blocks` array (or `null` for a page-level fallback).
4. Use ` -- ` instead of em dashes (`—`) in seeded guide prose, lead each section with what the surface does and how the reader uses it, order procedural steps in execution order, and name exact UI labels, CLI flags, and limits.
5. `POST /docs/seed` creates missing drafts and changes an existing one only to retire legacy split targets, so to move edited files onto existing pages an operator uses **Update from repo** in the reader sidebar (`POST /docs/seed/update`), or **Update and publish** to publish them in one step.
6. When splitting or renaming a seeded guide slug or moving target keys between guides, update `services/api/src/ge_api/services/docs_pages.py` and `services/api/src/ge_api/services/docs_seed.py` so existing databases with the legacy slug (in draft or published revisions) transfer or retire the moved target keys cleanly:
   - Check `page.published_revision_id` in `_retire_legacy_split_targets` even when the legacy draft already dropped the split keys.
   - Subtract `ever_owned` (all target keys ever recorded in `DocRevision.targets` for `page_id`) from `claimable` in `_claim_retired_targets` so operator-removed targets are never re-added on subsequent `/docs/seed` reimports.
   - Use a fresh `block_id` when adding a migrated section to an existing guide slug so existing installations do not accidentally bind the migrated target to an older section that shared the same `block_id`.

## 4. Verification & Review Batching

Run only the checks that exercise the surfaces changed in your diff (from the repository root):

- When `web/` target definitions or documentation components change, run the affected test file(s) and `tsc`:
  ```bash
  python3 scripts/suite_lock.py -- bash -c 'cd web && npm exec -- vitest run src/lib/docs-context.test.tsx src/components/docs/docs-reader.test.tsx && npm exec -- tsc --noEmit'
  ```
- When `services/api/src/ge_api/docs_seed*` or API docs services change (plus the cross-surface `DOCS_TARGETS` registry test when seed `targets` bindings change; `tsc` is not needed for JSON-only edits):
  ```bash
  python3 scripts/suite_lock.py -- uv run pytest services/api/tests/test_docs_seed_content.py services/api/tests/test_call_models_guide.py services/api/tests/test_owner_keys_copy.py
  python3 scripts/suite_lock.py -- bash -c 'cd web && npm exec -- vitest run src/lib/docs-context.test.tsx -t "connects seeded guide targets to registered DOCS_TARGETS"'
  ```

For PRs that touch code or seed/target files, keep the PR out of draft (`isDraft: false`) so the GitHub Actions `Code review` workflow (`.github/workflows/code-review.yml`, gated on `github.event.pull_request.draft == false`) and PR review bots run on every push (whereas local test verification runs through `.githooks/pre-push`, and prompt, skill, brief-text, docs, and rules-only changes retain the `CLAUDE.md` Git rule 10 review exemption). When addressing automated PR reviews, wait for all active review checks on the current HEAD (`Code review/review`, `chatgpt-codex-connector`, and `Greptile Review`) to complete before pushing a combined fix commit so `cancel-in-progress` workflows do not restart mid-run, validate every finding against the codebase, reply inline on each thread with the fix commit SHA or evidence, and resolve the thread.
