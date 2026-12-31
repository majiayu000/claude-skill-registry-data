---
name: igc-audit
description: "Igotchu: Full multi-domain evidence-gated production-readiness audit (auto-init, RAG + online research, independent verification, interactive report). Audit-only."
argument-hint: "[path] [--depth standard|hard] [--focus all|<domain>] [--run-tests] [--online]"
disable-model-invocation: true
---

This command is a thin entry point into the Igotchu skill. All logic, rules and
knowledge live in the core skill so every command shares one context, catalog and evidence model.

SKILL_DIR for this run: `${CLAUDE_PLUGIN_ROOT}/skills/igotchu` (in hosts that do not expand `${CLAUDE_PLUGIN_ROOT}`, resolve the sibling `../igotchu` skill directory in the installed skills root or `skills/igotchu` in the repository).

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/SKILL.md

Now follow this workflow exactly:

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/workflows/audit.md

Audit variant for this command: **focus=all, depth=standard** (override with `--depth hard` or `--focus <domain>` if specified in `$ARGUMENTS`).

## One-Command Autonomous Execution

When invoked, execute the full pipeline automatically in one pass without asking the user for manual setup:
1. Run `igc.py init <repo>` if `.igotchu/` is missing, then `igc.py kb-retrieve <repo> --focus all`, `igc.py research-plan <repo> --focus all --init-audit-dir <out_dir>`, and `igc.py horizon-scan <repo>`. Run live `search_web` queries across every applicable pillar (Security/CVE, SEO/Content, Data/Payments, Frontend/Ops), log via `igc.py research`, and pass `igc.py research-verify <out_dir> <repo>` BEFORE running `audit`.
2. Run `igc.py audit <repo> --focus all --depth standard --online --out <out_dir>` (or `--depth hard` / `--focus <D>` if requested), then read `<out_dir>/queues/index.md` (`queues/*.md` shards stay under 36 KB each so nothing truncates).
3. When sub-agents are supported, dispatch parallel domain auditors (`TypeName="self"`) across every non-empty shard in `queues/` (`security`, `seo-frontend`, `data-payments`, `backend-ops`) to evaluate and record 100% of non-optional checks via locked `igc.py record` (if single-agent, work every shard sequentially).
4. Run `igc.py verify <ledger.json>` (confirm 0 remaining queue checks). If `challenge.md` has open claims, read it and dispatch a blind `TypeName="self"` `igc-verifier` sub-agent to record `--verify --by igc-verifier`, then re-run `verify`, `coverage`, `report`, and `export --format sarif`.

Request: $ARGUMENTS
