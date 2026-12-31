---
name: antigravity-cli
description: "Operate the Antigravity CLI (agy v1.5.21+) as a ToS-compliant coding/analysis subagent: explicit --model, --effort, --mode, --output-format json, auth, plugins, sandbox."
version: 1.5.21
author: Tony Simons (asimons81), Hermes Agent, Amirulhazym
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Coding-Agent, Antigravity, CLI, Auth, Plugins, Sandbox, Subagent]
    related_skills: [codex, claude-code, hermes-agent]
---

# Antigravity CLI (`agy` v1.5.21+)

Operator guide for invoking the official Antigravity CLI (`agy`) through the Hermes `terminal` tool. Credentials stay inside `agy`'s own native store (`~/.gemini/antigravity-cli/` / `~/.config/antigravity/`). Never extract or proxy `agy` OAuth tokens into third-party `/model` providers.

## When to Use

- Delegating code audits, multi-file refactors, test authoring, or deep technical analysis to Google AI Pro quota via `agy -p`
- Checking live available Pro model slugs with `agy models`
- Debugging Antigravity auth, sandbox, permissions, or plugin state

## Mental Model (Two Distinct Layers)

1. **Shell / CLI wrapper commands** (use via Hermes `terminal` tool):
   - `agy --version`, `agy models`, `agy -p "<prompt>"`, `agy help`, `agy plugin list`, `agy mcp list`, `agy update`
2. **Interactive TUI slash commands** (only inside an interactive `agy` session via PTY/`tmux`, never in `-p`):
   - `/model`, `/usage`, `/permissions`, `/resume`, `/agents`, `/logout`

## Mandatory Model-Selection & Reporting Contract

Whenever the user asks to run `agy` (or requests a specific model/effort):

1. **Always pass `--model <slug>` explicitly** using an exact slug from `agy models` (never leave model selection implicit when the user names a tier/model).
2. **Always pass `--mode`** explicitly:
   - `plan` for read-only audits, reviews, and explanations (default safe mode).
   - `accept-edits` for file edits inside the target repo.
   - `auto` only when explicitly authorized and sandbox-supported.
3. **Prefer `--output-format json`** for structured one-shot parsing and auditability.
4. **Always report the exact executed model** in the reply to the user using the line:
   `Model executed: <slug> (effort: <level>, mode: <mode>)`

## Live Pro Model Slugs (`agy models`, verified 2026-12-06)

Run `agy models` if the catalog may have changed. Verified slugs on owner's Google AI Pro account:

- **Gemini 4 Neon:** `gemini-4-neon-low`, `gemini-4-neon-medium`, `gemini-4-neon-high`, `gemini-4-neon-xhigh`
- **Gemini 4 Carbon:** `gemini-4-carbon-low`, `gemini-4-carbon-medium`, `gemini-4-carbon-high`
- **Gemini 4 Hydrogen:** `gemini-4-hydrogen-low`, `gemini-4-hydrogen-medium`, `gemini-4-hydrogen-high`, `gemini-4-hydrogen-xhigh`
- **Orchestrators:** `gemini-pro-orchestrator-neon`, `gemini-pro-orchestrator`, `gemini-pro-orchestrator-argon`
- **Claude 5.5:** `claude-sonnet-5-5-low`, `claude-sonnet-5-5-medium`, `claude-sonnet-5-5-high`, `claude-opus-5-5-low`, `claude-opus-5-5-medium`, `claude-opus-5-5-high`

## Delegation Patterns

### One-shot read-only audit (preferred default)

```bash
agy -p "Audit plugins/search-cascade/provider.py for edge cases" \
  --model gemini-4-neon-medium \
  --effort medium \
  --mode plan \
  --output-format json \
  --print-timeout 5m
```

### Fast / low-quota check

```bash
agy -p "Summarize git diff --stat in 3 bullets" \
  --model gemini-4-hydrogen-low \
  --effort low \
  --mode plan \
  --output-format json \
  --print-timeout 2m
```

### Code edits + test run

```bash
agy -p "Add unit tests for search-cascade and run pytest" \
  --model gemini-4-neon-high \
  --effort high \
  --mode accept-edits \
  --output-format json \
  --print-timeout 15m
```

### Useful Flags (`agy --help` v1.5.21)

- `-p` / `--print`: non-interactive one-shot mode (runs prompt, prints output, exits).
- `--model <slug>`: exact model slug for this run.
- `--effort <low|medium|high|xhigh|max>`: reasoning depth.
- `--mode <plan|accept-edits|auto>`: execution safety boundary.
- `--output-format <text|json|stream-json>`: structured output mode.
- `--print-timeout <duration>`: wall-clock cap (e.g. `5m`, `15m`; default `0s` waits until completion).
- `--add-dir <path>`: add extra workspace directories (repeatable).
- `-c` / `--continue` or `--conversation <id>`: resume a prior CLI conversation.
- `--sandbox`: enable terminal sandbox restrictions.

## Core Paths & Diagnostics

- Binary: `/home/ubuntu/.local/bin/agy` (on `hermes-gateway.service` `PATH`)
- App data & logs: `~/.gemini/antigravity-cli/` (`cli.log`, `log/cli-*.log`, `settings.json`, `conversations/`)
- Auth store (SSH/headless): file-based under `~/.config/antigravity/` (never copy or expose)
- Wiki runbook: `~/wiki/runbooks/operate-antigravity-cli.md`

## Verification

1. `command -v agy && agy --version`
2. `agy models` (must exit `0` and list Pro models)
3. `agy -p "Reply with OK only." --model gemini-4-neon-low --mode plan --output-format json --print-timeout 60s`
