---
name: igc-seo
description: "Igotchu: Evidence-gated SEO audit (public vs private boundaries, crawlability, indexability, metadata, canonicals, rendering, schema, i18n, media, runtime probes). Audit-only."
argument-hint: "[path] [--base-url URL] [--online]"
disable-model-invocation: true
---

This command is a thin entry point into the Igotchu skill. All logic, rules and
knowledge live in the core skill so every command shares one context, catalog and evidence model.

SKILL_DIR for this run: `${CLAUDE_PLUGIN_ROOT}/skills/igotchu` (in hosts that do not expand `${CLAUDE_PLUGIN_ROOT}`, resolve the sibling `../igotchu` skill directory in the installed skills root or `skills/igotchu` in the repository).

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/SKILL.md

Now follow this workflow and SEO domain guide together:

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/workflows/audit.md
@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/domains/content-seo.md

Audit variant for this command: **focus=seo, depth=standard** (`--focus seo`).

## One-Command Autonomous Execution

When invoked, execute the full SEO audit automatically without skipping research, queue closure, or blind verification:
1. Run `igc.py init <repo>` if `.igotchu/` is missing, then run `igc.py kb-retrieve <repo> --focus seo` and `igc.py research-plan <repo> --focus seo --init-audit-dir <out_dir>`.
2. Run targeted `search_web` queries from `research-plan.md` and `kb-context.md` plus cross-layer probes; record findings via `igc.py research` and pass `igc.py research-verify <out_dir> <repo>` BEFORE running `audit`.
3. Run `igc.py audit <repo> --focus seo --online --out <out_dir>`, optional `probe seo` / `probe browser` when `--base-url` is provided (keeping missing runtime tools `BLOCKED`), record all non-optional checks, run `verify`, dispatch a blind `TypeName="self"` `igc-verifier` sub-agent on `challenge.md`, and re-run `verify`, `coverage`, `report`, and `export --format sarif`.

Request: $ARGUMENTS
