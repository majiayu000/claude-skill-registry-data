---
name: rails-host-adapters
description: Wire host-specific agent hooks (Claude Code PreToolUse/PostToolUse/Stop, Cursor hooks.json, OpenCode plugins, Codex hooks + Starlark rules, Antigravity hooks) as thin adapters that delegate to the same portable quality gate — never duplicating lint logic. Use when setting up agent hooks for a specific host, connecting hooks to the quality gate, or resolving host-specific hook configuration differences.
license: MIT
---

# Rails Host Adapters

## Purpose

Wire each agent host's native hook mechanism to the project's portable
quality gate (`bin/rails-quality-gate`) so that **every host enforces the
same rules through the same script**. Host hooks are thin adapters — they
normalize event payloads, invoke the gate, and translate exit codes into
the host's native feedback format. They never embed lint flags, regex
policies, or domain logic.

## Activate when

- a consuming project needs agent hooks wired for a specific host
- hooks differ between hosts and drift from each other
- an agent needs PostToolUse feedback that blocks on quality violations

## The thin-adapter principle

```text
host event payload
  -> normalize to (file_path | shell_command)
  -> invoke bin/rails-quality-gate --mode=edit --files=<path>
  -> translate exit code:
       0 = proceed
       2 = block with the gate's stderr as feedback
       1 = environment error, do not treat as code offense
```

## Host-specific mechanisms

| Host | Hook location | Mechanism | Key caveats |
|---|---|---|---|
| **Claude Code** | `.claude/settings.json` | PreToolUse/PostToolUse/Stop with regex tool matchers | Exit 2 + stderr blocks on PreToolUse, forces continuation on Stop; check `stop_hook_active` to prevent infinite loops; use `onFailure: block` (v2.1.295+) for fail-closed behavior |
| **Cursor** | `.cursor/hooks.json` | beforeShellExecution, afterFileEdit with version 1 schema | Default is fail-open — set `failClosed: true` explicitly; use Cursor >= 3.0.0 (CVE-2026-48124 cross-tool fix); hooks do not run on Tab completion |
| **OpenCode** | `.opencode/plugins/*.ts` | In-process Bun/TypeScript plugin subscribing to `tool.execute.before/after` | v1 and v2 have different callback signatures — verify against your pinned version; no native OS sandbox |
| **Codex CLI** | `.codex/hooks.json` + `.codex/rules/*.rules` | Hash-trusted hooks + Starlark execpolicy | Hooks remain disabled until approved in `/hooks`; unattended `codex exec` skips untrusted hooks; use Starlark `prefix_rule` for declarative command policies |
| **Antigravity** | `.agents/hooks.json` | Workspace hooks reviewed via `/hooks` | Event and denial schemas evolve rapidly — validate against installed CLI documentation |

## Exit-code blocking semantics

The quality gate uses exit code 2 for policy violations. Each host
translates this differently:

- **Claude Code**: exit 2 on PreToolUse blocks the tool call; exit 2 on
  Stop forces the agent to continue working (with the gate's stderr as
  feedback).
- **Cursor**: the hook emits `{"permission": "deny"}` JSON on stdout and
  exits 2. Without `failClosed: true`, Cursor ignores failures.
- **OpenCode**: the plugin throws an Error with the gate's stderr, which
  the host surfaces as a tool failure.
- **Codex**: the hook script exits 2, and the agent receives the stderr
  output as its next input.

## A reference adapter

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "FILE=$(jq -r '.tool_input.file_path // empty'); [[ -n \"$FILE\" ]] && ./bin/rails-quality-gate --mode=edit --files=\"$FILE\" || exit 0"
          }
        ]
      }
    ]
  }
}
```

This is the Claude Code pattern. Every other host uses the same gate
invocation with a different event-binding syntax.

## Repository inspection

Before wiring adapters:
- which hosts do this project's developers actually use?
- does `bin/rails-quality-gate` exist? (If not, establish it first — see
  the `rails-quality-gate` skill.)
- are there existing hook files that need consolidation?
- is CODEOWNERS covering all hook/config paths? (See the
  `rails-agent-config-security` skill.)

## Agent review checklist

- [ ] Every host adapter invokes the same gate script (no duplicated lint logic)
- [ ] Exit code 2 blocks in every host that supports blocking
- [ ] Fail-open hosts (Cursor) have `failClosed: true` explicitly
- [ ] Stop hooks check `stop_hook_active` to prevent infinite loops
- [ ] CODEOWNERS covers all hook and plugin paths

## Verification

- `ruby scripts/validate_skills.rb` passes
- Each host's adapter invokes `bin/rails-quality-gate --mode=edit` on file
  changes

## Source foundation

- Claude Code hooks documentation (33 PascalCase events, exit-code
  semantics, stop_hook_active guard).
- Cursor hooks schema (21 camelCase events, failClosed default, version
  caveats).
- OpenCode plugin API (typed TypeScript events, v1/v2 signature change).
- Codex CLI (hash-trusted hooks, Starlark execpolicy, unattended skip).

## Failure modes and avoidance

- **Adapter logic creep**: a host adapter starts embedding its own lint
  flags. Avoided by the thin-adapter principle — adapters only normalize
  and delegate.
- **Fail-open trap**: a host ignores hook failures by default. Avoided by
  setting `failClosed: true` (Cursor) or `onFailure: block` (Claude Code).
- **Infinite Stop loop**: a Stop hook that always fails creates a loop.
  Avoided by the `stop_hook_active` guard.

## References

- [Host adapter templates](references/host-adapter-templates.md) —
  adapter configurations for each host, all delegating to the same gate.
