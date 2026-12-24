---
name: stackx
description: Audit AI coding configs (CLAUDE.md, .cursorrules, AGENTS.md, SKILL.md, mcp.json) for startup token bloat, stale paths or scripts, cross-editor conflicts, and leaked secrets using the local stackx CLI.
---

# StackX Config Auditor

Use this skill when the user wants to inspect, clean up, or reduce token overhead in their local AI coding setup (Cursor, Claude Code, Codex, MCP servers, or agent skills).

## Workflow

1. **Run a read-only local audit first:**
   ```bash
   npx -y stackx@latest doctor --json
   ```
   Use `--project-only` if the user only wants the current repository audited (skipping user-level home configs).

2. **Summarize the findings clearly:**
   - **Startup context overhead:** Always-on rules, skill metadata, active MCP schema estimates, and on-demand pool.
   - **Rule drift:** Missing file paths, dead package scripts, or uninstalled packages with exact `file:line` locations.
   - **Conflicts & duplicates:** Conflicting package managers or repeated rule blocks across editors.
   - **Security:** Hardcoded keys/tokens (always keep values redacted), unpinned MCP packages, or suspicious skill instructions.

3. **Recommend targeted fixes (never modify files without explicit user confirmation):**
   - Preview safe secret extraction and deduplication: `npx stackx doctor --fix --dry-run`
   - Cut always-on MCP token bloat (reversible with `use full`): `npx stackx use minimal`
   - Preview cross-editor rule sync: `npx stackx sync --dry-run`

## Guardrails

- `stackx` runs 100% locally with zero telemetry and zero network calls during scanning.
- Always show the audit summary and ask for confirmation before running `--fix`, `use`, or `sync` without `--dry-run`.
- Never print raw secret values found in config files.
