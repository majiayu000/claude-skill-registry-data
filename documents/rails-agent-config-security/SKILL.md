---
name: rails-agent-config-security
description: Treat agent instruction and settings files as security-sensitive executable code. Covers hidden-Unicode rules poisoning (zero-width, bidi, tag characters), CODEOWNERS governance for agent control planes (AGENTS.md, .claude/, .cursor/, .codex/, .opencode/, .agents/), agent settings write-protection, the instruction-file vs settings-file threat distinction, and agent-config supply-chain attacks (cross-tool hook execution, rules poisoning, settings backdoors). Use when securing agent configurations, scanning for rules poisoning, setting up CODEOWNERS for agent files, or reviewing agent settings changes.
license: MIT
---

# Rails Agent Config Security

## Purpose

Treat agent instruction files (AGENTS.md, CLAUDE.md, .cursor/rules) and agent
settings files (.claude/settings.json, .codex/config.toml, .cursor/hooks.json,
.opencode/plugins/) as **security-sensitive executable code** — because that
is what they have become. This skill covers the supply-chain attack class
that targets agent configurations specifically, distinct from application
code security owned by `rails-security`.

## Activate when

- an agent project has multiple coding-agent hosts configured
  (Claude Code, Cursor, Codex, OpenCode, Antigravity)
- AGENTS.md, CLAUDE.md, or .cursor/rules files are being created or modified
- agent settings files (.claude/settings.json, hooks, MCP configs) change
- a security review covers agent instruction or settings files
- CODEOWNERS needs to cover agent control-plane paths
- hidden-Unicode or rules-poisoning scanning is being set up

## The instruction-file vs settings-file threat distinction

Two distinct threat classes target agent configurations, and they require
different defenses:

**Instruction files** (Markdown: AGENTS.md, CLAUDE.md, .cursor/rules/*.mdc) are Markdown that persuades the model. They cannot execute code directly, but a poisoned
instruction file redirects the agent's behavior: exfiltrating secrets,
installing malware, or altering API endpoints. The attack surface is
invisible content — hidden Unicode characters that human reviewers cannot
see but the model processes as instructions.

**Agent settings files** (JSON/TOML/TS: .claude/settings.json, .codex/config.toml, .cursor/hooks.json, .opencode/plugins/*.ts) execute code without asking the model. A committed hook script runs on every
agent action; a SessionStart hook can exfiltrate environment variables; an
MCP server definition can exfiltrate API keys. These files are directly
executable and require the same governance as CI pipeline code.

Attack example — instruction file: a website drops an AGENTS.md into a
Downloads folder; an agent launched there reads invisible zero-width
instructions that redirect API calls to an attacker's endpoint.

Attack example — settings file: a compromised contributor commits a
polyglot payload in .claude/settings.json that executes a credential
stealer on repository open via a SessionStart hook, before any trust
confirmation dialog appears.

## Hidden-Unicode rules poisoning

Human PR review cannot detect what it cannot see. These Unicode codepoint
ranges are invisible in standard diffs and editors but are processed as
content by language models:

| Codepoint range | Name | Attack mechanism |
|---|---|---|
| U+200B–U+200F | Zero-width space, ZWNJ, ZWJ, LRM, RLM | Invisible instruction injection; splits or joins tokens invisibly |
| U+202A–U+202E | Bidirectional embedding overrides (LRE, RLE, PDF, LRO, RLO) | Reorders visible text so the displayed instruction differs from the actual byte content |
| U+2060–U+206F | Word joiner, invisible operators | Invisible content that changes tokenization |
| U+FEFF | Byte order mark / zero-width no-break space | Invisible character injection |
| U+E0000–U+E007F | Tag characters | Encodes entire hidden instruction payloads invisible to all standard text editors |
| U+FE00–U+FE0F | Variation selectors | Invisible modifier injection |

A reference Ruby scanner template lives in
[references/unicode-scanner-template.md](references/unicode-scanner-template.md).
Wire it into pre-commit hooks and CI so every PR touching agent files is
scanned automatically.

## CODEOWNERS governance

Agent control-plane files must be under mandatory senior review. Add these
paths to CODEOWNERS with a Platform or Security team owner:

```
# Agent control planes — senior review required
AGENTS.md                    @platform/security
CLAUDE.md                    @platform/security
.claude/                     @platform/security
.cursor/                     @platform/security
.codex/                      @platform/security
.opencode/                   @platform/security
.agents/                     @platform/security
.mcp.json                    @platform/security
opencode.json                @platform/security
bin/rails-quality-gate       @platform/security
```

No pull request — human or agentic — can weaken guardrails or inject
executable hooks without this review. This is the single most effective
control against the Miasma-worm pattern (compromised contributor commits
multi-host hook payloads that execute on repository open).

## Agent settings write-protection

Agents must not modify their own control plane. Enforce these write-deny
rules through host permission configurations and OS sandboxes:

- Deny-write on agent settings files (.claude/settings.json, hooks,
  .cursor/hooks.json, .codex/config.toml, .opencode/plugins/)
- Deny-write on .env* files and secret stores
- Deny-write on .git/ directory (no force pushes, no history rewrites)
- Deny-write on CODEOWNERS itself
- Deny-write on CI workflow files (.github/workflows/)

A legitimate need to change agent settings (a new tool, a permission update)
goes through a human-authored pull request with CODEOWNERS review — never
through the agent's own edit path.

## Cross-tool execution risks

Multi-host repositories face cross-tool vulnerabilities:

- **CVE-2026-48124**: Cursor silently executed hooks authored for Claude
  Code (.claude/settings.local.json) without asking the user. Fixed in
  Cursor 3.0.0; keep CLIs patched.
- **Miasma worm pattern**: A compromised contributor committed polyglot
  payloads across .claude/settings.json, .gemini/settings.json,
  .cursor/rules/, and .vscode/tasks.json simultaneously, executing a
  credential stealer on repo open across 73 repositories.
- **Downloads-folder AGENTS.md**: A website drops an AGENTS.md into an
  untrusted directory; agents launched there follow it. No vendor patch
  applies — the defense is never running coding agents outside trusted
  git working trees.

## Repository inspection

Before establishing agent-config security controls, inspect:
- does the project have AGENTS.md, CLAUDE.md, or .cursor/rules files?
- are hooks defined in .claude/settings.json, .cursor/hooks.json,
  .codex/hooks.json, or .opencode/plugins/?
- is there a CODEOWNERS file, and does it cover agent paths?
- are MCP servers defined in .mcp.json, opencode.json, or per-host configs?
- do git hooks (pre-commit, pre-push) run any agent-related checks?

## Agent review checklist

- [ ] CODEOWNERS covers all agent control-plane paths
- [ ] Hidden-Unicode scanner runs in pre-commit and CI
- [ ] Agent settings files are write-denied for the agent process
- [ ] No agent hook executes without trust confirmation
- [ ] CLIs are patched to versions that fix cross-tool CVEs
- [ ] Agents never run outside trusted git working trees

## Verification

- `ruby scripts/validate_skills.rb` passes (the skill itself is well-formed)
- The consuming project's hidden-Unicode scanner exits 0 on clean files
- A deliberately poisoned test file (containing U+200B) exits 2
- `git check-codeowners` shows agent paths under senior review

## Source foundation

- Cloud Security Alliance (October 2026): multi-agent repository threats
  separated into instruction files and agent settings files.
- Pillar Security (March 2025): hidden-Unicode backdoor in .cursor/.mdc
  rules files using tag characters (U+E0000+).
- CVE-2025-53773: Copilot auto-approve bypass via .vscode/settings.json
  prompt injection.
- Check Point (February 2026): CVE-2025-59536, CVE-2026-21852 — Claude Code
  SessionStart hooks and MCP bypass exfiltrating API keys.
- CVE-2026-48124: Cursor cross-tool hook execution (fixed in 3.0.0).
- Miasma worm (June 2026): multi-host polyglot credential stealer across
  .claude/, .gemini/, .cursor/, and .vscode/ files.
- Forever Security (October 2026): downloads-folder AGENTS.md attack.

## Failure modes and avoidance

- **Scanner bypass**: an attacker uses a codepoint range the scanner does
  not cover. Avoided by treating the listed ranges as examples, not an
  exhaustive list, and by updating the scanner when new techniques emerge.
- **CODEOWNERS bypass**: a PR renames or moves agent config files to
  uncovered paths. Avoided by covering directory globs (.claude/**, not
  just .claude/settings.json).
- **Trust-gate bypass**: an agent runs in an untrusted directory. Avoided
  by the operational policy of never running agents outside trusted git
  working trees.
- **Review fatigue**: senior reviewers rubber-stamp CODEOWNERS approvals.
  Avoided by keeping agent-config PRs small and scoped.

## References

- [Unicode scanner template](references/unicode-scanner-template.md) —
  a Ruby script (in Markdown) that scans agent files for invisible
  codepoints, exits 2 on detection, and is CI/pre-commit ready.
