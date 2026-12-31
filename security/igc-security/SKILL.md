---
name: igc-security
description: "Igotchu: Evidence-gated security & supply-chain audit (auth, authz, injection, secrets, crypto, SSRF, CI/CD, AI safety, blind verification). Audit-only."
argument-hint: "[path] [--depth standard|hard] [--online]"
disable-model-invocation: true
---

This command is a thin entry point into the Igotchu skill. All logic, rules and
knowledge live in the core skill so every command shares one context, catalog and evidence model.

SKILL_DIR for this run: `${CLAUDE_PLUGIN_ROOT}/skills/igotchu` (in hosts that do not expand `${CLAUDE_PLUGIN_ROOT}`, resolve the sibling `../igotchu` skill directory in the installed skills root or `skills/igotchu` in the repository).

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/SKILL.md

Now follow this workflow and security guide together:

@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/workflows/audit.md
@${CLAUDE_PLUGIN_ROOT}/skills/igotchu/references/topics/security.md

Audit variant for this command: **focus=security, depth=standard** (`--focus security`; include `--depth hard` if requested).

## One-Command Autonomous Execution

When invoked, execute the full security audit automatically without skipping research, queue closure, or blind verification:
1. Run `igc.py init <repo>` if `.igotchu/` is missing, then run `igc.py kb-retrieve <repo> --focus security`, `igc.py research-plan <repo> --focus security --init-audit-dir <out_dir>`, and `igc.py horizon-scan <repo>`.
2. Run targeted `search_web` queries from `research-plan.md` and `kb-context.md`; record findings via `igc.py research` and pass `igc.py research-verify <out_dir> <repo>` BEFORE running `audit`.
3. Run `igc.py audit <repo> --focus security --online --out <out_dir>`, read `<out_dir>/queues/index.md` / `queues/*.md` (avoid 46 KB truncation), record all non-optional checks, run `verify`, dispatch a blind `TypeName="self"` `igc-verifier` sub-agent on `challenge.md` (`--verify --by igc-verifier`), and re-run `verify`, `coverage`, `report`, and `export --format sarif`.

Request: $ARGUMENTS
