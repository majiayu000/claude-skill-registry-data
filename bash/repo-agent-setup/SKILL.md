---
name: repo-agent-setup
description: >
  Sets up or audits a repository for AI coding agents, with Claude Code as
  the engine and AGENTS.md shared with Codex, Copilot, Gemini CLI, and
  Cursor. Writes a short CLAUDE.md that imports AGENTS.md, path-scoped
  rules, skills, subagents, .mcp.json, and .claude/settings.json permissions
  and hooks that fail closed. Picks the right file for each instruction,
  fixes causes in code or lint before adding rules, and enforces hard rules
  with hooks, deny rules, or the sandbox instead of prose. Use when someone
  asks to set up Claude Code or AGENTS.md in a repo, write, trim, or audit a
  CLAUDE.md, says Claude ignores their CLAUDE.md or AGENTS.md is not
  loading, wants one instruction file for several agents, asks which hooks
  or permissions to add, wants to block Claude from editing or reading
  files, or runs Claude Code in scripts and CI. Not for rewriting a single
  task prompt (see prompt-rewrite).
---

# Repo setup for coding agents

Start small. A plain first prompt in a fresh session usually does the right thing with no setup at all. Add each piece below only when a real need shows up, and remove it when the need goes away.

Sources: [SOURCES.md](SOURCES.md)

## Decide where it goes

| You want to | Use | Detail |
| --- | --- | --- |
| Give project context and conventions | `CLAUDE.md` | [claude-md.md](./resources/claude-md.md) |
| Share instructions with other coding agents | `AGENTS.md`, imported by `CLAUDE.md` with `@AGENTS.md` | [multi-tool.md](./resources/multi-tool.md) |
| Keep personal preferences out of git | `CLAUDE.local.md`, `.claude/settings.local.json` | [layout.md](./resources/layout.md) |
| Load an instruction only for part of the code | `.claude/rules/*.md` with `paths:` | [enforcement.md](./resources/enforcement.md#rules) |
| Add a team procedure or a reusable `/name` prompt | `.claude/skills/<name>/SKILL.md` | [enforcement.md](./resources/enforcement.md#skills) |
| Allow or block tool calls | `settings.json` permissions | [enforcement.md](./resources/enforcement.md#permissions) |
| Run a script before or after tool calls | `settings.json` hooks | [enforcement.md](./resources/enforcement.md#hooks) |
| Stop shell commands reading or writing files | The sandbox (`/sandbox`) | [enforcement.md](./resources/enforcement.md#what-deny-rules-do-not-stop) |
| Define a specialized subagent | `.claude/agents/*.md` | [subagents-and-automation.md](./resources/subagents-and-automation.md) |
| Connect external tools over MCP | `.mcp.json` | [layout.md](./resources/layout.md#mcp-servers) |
| Copy small gitignored files into worktrees | `.worktreeinclude` | [subagents-and-automation.md](./resources/subagents-and-automation.md#worktrees) |
| Run Claude in scripts or CI | `claude -p` with `--tools` and safe settings | [subagents-and-automation.md](./resources/subagents-and-automation.md#scripts-and-ci) |

## Before writing any rule

```text
1. fix the cause       lint rule, type, test, clearer code
2. no exceptions?      hook or deny rule (enforced)
3. otherwise           rule with paths:, skill, or CLAUDE.md line (guidance)
```

- "Prefer named exports" has plenty of exceptions, so it stays guidance.
- "Never edit `migrations/`" has none, so it becomes a deny rule plus a `PreToolUse` hook with `"onFailure": "block"`.
- Keep the enforced set small. Each hook or deny rule will occasionally fire wrongly.
- For enforcement, use `command`, `http`, or `mcp_tool` hooks. `prompt` and `agent` hooks ask another model, so they are not deterministic.
- Deny rules stop Claude's file tools and the shell commands Claude Code can parse, not a script that opens the file. For that, use the sandbox.

## Procedure

**New repo:**

1. Read what is there: `package.json` scripts, the lockfile, the README, `docs/`, and any `AGENTS.md`, `.cursor/rules/`, or `.github/copilot-instructions.md`.
2. Write `CLAUDE.md`. With no docs and no other agent files, run `/init` and cut most of it. Otherwise start near empty: exact commands plus what the code does not show. If other agents are in use, put the shared lines in `AGENTS.md` and start `CLAUDE.md` with `@AGENTS.md`.
3. Add `CLAUDE.local.md` and `.claude/settings.local.json` to `.gitignore`.
4. Add `.claude/settings.json` only for permissions or hooks the whole team needs. Start from the example in [enforcement.md](./resources/enforcement.md#hook-examples), and test each hook with a block case and a pass case.
5. Run `/context all` in a new session and confirm the files loaded.
6. Add rules, skills, subagents, and MCP servers one at a time, when a task shows the need.

**Audit an existing setup:**

1. Run `/doctor prompt-audit` and `/context all`. Note what loads and what the audit flags.
2. Read `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.mcp.json`, and `.gitignore`.
3. Flag each line or file against the review checklist below. Report every finding, then sort them.
4. Report what to cut, what to move, what to fix in code instead, and what to enforce. Cutting is the usual fix.

**Measure a change.** When it matters, run the same real task before and after the change in fresh sessions, and compare the result and the tokens used. A file that costs more and changes nothing should shrink.

**Keep it current.** When Claude gets the same thing wrong twice, add one line. When the cause is fixed in code, remove the line. Review instruction changes in pull requests like code.

## Review checklist

- [ ] `CLAUDE.md` is under 200 lines, and every line is something Claude cannot work out from the code
- [ ] No architecture or folder tour; a few "where to look" pointers at most
- [ ] No ALL CAPS or "IMPORTANT"; each "never" says what to do instead
- [ ] Exact test, typecheck, and lint commands are listed, plus how to run a single test file
- [ ] Nothing a linter, type, or test could catch is written as an instruction
- [ ] If `AGENTS.md` exists, `CLAUDE.md` imports it with `@AGENTS.md` (not a sentence, not a symlink)
- [ ] Instructions for one area live in a rule with a `paths:` filter
- [ ] Procedures (releases, runbooks, doc conventions) live in skills; ones with side effects set `disable-model-invocation: true`
- [ ] Rules with zero exceptions are hooks or deny rules, and that set is small
- [ ] Enforcement hooks set `"onFailure": "block"`, run with `node` in exec form, and match `Edit|Write|NotebookEdit` for file edits
- [ ] Each hook was tested with a case that must block and one that must pass
- [ ] Secrets have `Read` deny rules, plus the sandbox where it runs (macOS, Linux, WSL2)
- [ ] `.mcp.json` holds no secrets; it uses `${VAR}`
- [ ] `CLAUDE.local.md` and `settings.local.json` are gitignored
- [ ] Each custom subagent has a reason: parallel work, long output, independent review, or fewer tools
- [ ] Read-only reviewers limit `tools:` instead of relying on the prompt
- [ ] Scripted runs use `--tools` to restrict tools (not `--allowedTools`), and runs on untrusted repos use `--setting-sources user`, `--bare`, or `disableAllHooks`
