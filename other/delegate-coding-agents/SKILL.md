---
name: delegate-coding-agents
description: "Delegate coding tasks to an external autonomous coding-agent CLI — Claude Code, OpenAI Codex, or OpenCode — chosen by what's installed and authenticated. Shared workflow: verify install/auth first, run bounded tasks one-shot (claude -p / codex exec / opencode run), use interactive background PTY/tmux sessions only for multi-turn work, isolate parallel runs in separate git worktrees, monitor with the process tool, then verify the diff and tests yourself before reporting. Per-vendor modes preserve each CLI's specifics: Claude Code print-mode JSON/streaming output, tmux dialog handling, settings/hooks/MCP/subagents; Codex sandbox modes and gateway bubblewrap caveats; OpenCode --auto, session management, TUI traps, and base-context token costs. Use when the user names a vendor CLI or asks for an external agent to implement, refactor, or review code."
license: MIT
---

# Delegate Coding Agents

One workflow, three vendor CLIs. Pick the vendor that is installed and
authenticated, run the bounded task, then verify the result yourself — the
delegate's output is a claim, not evidence. Each vendor's flags, recipes and
pitfalls live complete in its reference file; read the matching one before
driving that CLI.

| Vendor | Read first | One-shot form |
| --- | --- | --- |
| Claude Code | [claude-code.md](references/claude-code.md) | `claude -p "<task>" --output-format json` |
| OpenAI Codex | [codex.md](references/codex.md) | `codex exec "<task>"` |
| OpenCode | [opencode.md](references/opencode.md) | `opencode run "<task>"` |

## Shared workflow

1. **Verify install and auth before delegating.** Check the binary resolves
   (`which -a <cli>` — a stale PATH entry is a common failure) and that the
   vendor is authenticated, per the reference. Fix auth first; never start a
   long run on a broken login.
2. **Bound the task.** One-shot print/exec/run mode for anything describable
   in a single prompt. Interactive PTY/tmux sessions only for genuinely
   multi-turn work — permission and trust dialogs need a human-speed reader:
   read the screen before pressing Enter, every time.
3. **Isolate parallel runs.** One git worktree per concurrent delegate;
   scratch experiments in a throwaway repo (`mktemp -d && git init` —
   Codex requires a git repository). Never two agents editing one tree.
4. **Respect the sandbox offered.** Use the narrowest mode that lets the
   task complete (workspace-write over danger-full-access; Claude Code
   permission modes; OpenCode `--auto` deliberately, knowing it can hang on
   permission synthesis — see its reference).
5. **Monitor, don't poll blindly.** Track background sessions with the
   process tool; a quiet delegate is usually waiting on a dialog, not working.
6. **Verify the diff yourself.** Read what changed, run the project's tests
   and linters, and check the result against the request. Re-run or fix
   locally rather than trusting the delegate's summary; for code review,
   verify each claim against the current head before acting on it.
7. **Report outcomes.** What was delegated, what changed, what you verified,
   and what remains — including anything the delegate claimed but you could
   not confirm.

## Vendor specifics worth knowing up front

- **Claude Code**: print mode returns structured JSON (`--output-format
  json`, `--json-schema`); settings, hooks, MCP and subagents are configured
  in its reference. Watch context health on long sessions (compact at
  ~70–85%).
- **Codex**: sandbox modes (`workspace-write` vs `danger-full-access`) and
  the gateway/bubblewrap caveat — process boundaries are the safety layer
  where bubblewrap user-mapping fails.
- **OpenCode**: capture the session id from `--format json` output for
  follow-ups (`session export`/`stats`); the TUI's `/exit` opens an agent
  selector — a known trap. Base context overhead is ~12k tokens before your
  prompt (v2); permission-deny levers can cut it by half.
