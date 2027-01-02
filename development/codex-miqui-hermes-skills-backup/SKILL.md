---
name: codex
description: "Delegate coding to OpenAI Codex CLI (features, PRs)."
version: 1.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Coding-Agent, Codex, OpenAI, Code-Review, Refactoring]
    related_skills: [claude-code, opencode, hermes-agent]
---

# Codex CLI

Delegate coding tasks to [Codex](https://github.com/openai/codex) via the Hermes terminal. Codex is OpenAI's autonomous coding agent CLI.

## When to use

- Building features
- Refactoring
- PR reviews
- Batch issue fixing

Requires the codex CLI and a git repository.

## Prerequisites

- Codex installed: `npm install -g @openai/codex`
- OpenAI auth configured: a stored login from `codex login` (ChatGPT or API key), or `CODEX_API_KEY` set for a single `codex exec` / `codex review` call. An exported `OPENAI_API_KEY` alone does not authenticate `codex exec`
- Check with `codex login status`; `codex doctor` checks the install, config and auth
- **Must run inside a git repository** — `codex exec` refuses to run outside one unless you pass `--skip-git-repo-check`
- Use `pty=true` in terminal calls — the TUI needs it, and `codex exec` waits for end of input when stdin is an open pipe

For Hermes itself, `model.provider: openai-codex` uses Hermes-managed Codex
OAuth from `~/.hermes/auth.json` after `hermes auth add openai-codex`. For the
standalone Codex CLI, a valid CLI OAuth or API-key login may live under
`~/.codex/`; do not treat a missing `OPENAI_API_KEY` alone as proof that Codex
auth is missing.

If `OPENAI_API_KEY` is present and valid but `codex exec ...` still returns
401s that mention missing bearer authentication, that is expected: `codex exec`
reads its stored login or `CODEX_API_KEY`, not `OPENAI_API_KEY`. Register the
key with `codex login --with-api-key` (below), or set `CODEX_API_KEY` for the
one call. Check `codex login status` before concluding the key itself is bad.

## Manual API-Key Setup

Register the key with Codex. This stores it in `~/.codex/auth.json` in plain
text, or in the OS credential store if `cli_auth_credentials_store` is set to
`keyring`:

```bash
read -rs OPENAI_API_KEY      # paste the key; it stays out of shell history
printf '%s\n' "$OPENAI_API_KEY" | codex login --with-api-key
unset OPENAI_API_KEY
codex login status
```

If the key already lives in a dotenv file, load it in a subshell so the other
secrets in that file do not reach Codex or the commands it runs:

```bash
( set -a; . ~/.hermes/.env; set +a; printenv OPENAI_API_KEY ) | codex login --with-api-key
codex login status
```

Minimal smoke test after login:

```bash
TMP=$(mktemp -d)
cd "$TMP"
git init
codex exec 'Reply with exactly READY and nothing else.'
```

## Troubleshooting

- `401 Unauthorized` with `Missing bearer or basic authentication in header`
  after `codex exec` does not automatically mean the API key is invalid.
  It usually means Codex has no stored login and `CODEX_API_KEY` is not set.
  To see whether a variable is exported without printing it:
  `printenv OPENAI_API_KEY >/dev/null && echo set || echo missing`.
- Check `codex login status` before concluding setup is broken. It can confirm
  whether Codex has a stored login and which kind.
- If the key is valid but Codex still emits the same 401, try `codex login
  --with-api-key` (reads the key from stdin) unless the user explicitly wants
  to avoid Codex's local credential store.
- For a minimal smoke test, use a temp git repo and ask for a fixed literal
  response: `TMP=$(mktemp -d) && cd "$TMP" && git init && codex exec 'Reply
  with exactly READY and nothing else.'`
- `source ~/.hermes/.env` without `export` can fool manual verification: the
  shell sees the variable, but child processes such as `printenv` do not.
- If the user asks for a manual setup recipe, prefer the exact commands above
  instead of describing the flow abstractly.

Reference: `references/auth-debugging.md`

## One-Shot Tasks

```
terminal(command="codex exec --sandbox workspace-write 'Add dark mode toggle to settings'", workdir="~/project", pty=true)
```

`codex exec` runs in a read-only sandbox by default, so a task that edits files
needs `--sandbox workspace-write`. Leave it out for reviews and questions.

For scratch work (Codex needs a git repo):
```
terminal(command="cd $(mktemp -d) && git init && codex exec --sandbox workspace-write 'Build a snake game in Python'", pty=true)
```

## Background Mode (Long Tasks)

```
# Start in background with PTY
terminal(command="codex exec --sandbox workspace-write 'Refactor the auth module'", workdir="~/project", background=true, pty=true)
# Returns session_id

# Monitor progress
process(action="poll", session_id="<id>")
process(action="log", session_id="<id>")

# Send input if Codex asks a question
process(action="submit", session_id="<id>", data="yes")

# Kill if needed
process(action="kill", session_id="<id>")
```

## Key Flags

| Flag | Effect |
|------|--------|
| `exec "prompt"` | One-shot execution, exits when done |
| `--sandbox read-only` (`-s`) | Default for `exec`: reads files, changes nothing |
| `--sandbox workspace-write` | Edits files in the workspace; network off; `.git` stays read-only |
| `--approve-for-me` | `workspace-write`, with approval requests sent to an automatic reviewer |
| `--sandbox danger-full-access` | **Turns the sandbox off**: full disk and network access. Container or VM only |
| `--dangerously-bypass-approvals-and-sandbox` (alias `--yolo`) | **Turns off the sandbox and every approval prompt**. Container or VM only, and only when the user asks for it |
| `--worktree` | Run in a new managed Git worktree |
| `--json`, `--output-schema <file>` | Machine-readable events; final answer that follows a JSON schema |

`--full-auto` is no longer supported. Use `--sandbox workspace-write`.

### What `workspace-write` blocks

- **Commits.** `.git` is read-only, including the real Git directory behind a worktree, so "commit when done" fails. Let Codex edit, review the diff, then commit from Hermes.
- **Network.** Dependency installs and API calls fail. Install dependencies first, or set `sandbox_workspace_write.network_access = true` for a task that needs it.

### When the sandbox itself fails

From a Hermes gateway or service on Linux, the sandbox can fail with errors such
as `setting up uid map: Permission denied` or `loopback: Failed RTM_NEWADDR`.
Enable unprivileged user namespaces for the service, or run Codex inside a
container and use `--sandbox danger-full-access` there. Do not switch the
sandbox off on the host: with it off, a wrong or injected command has your
user's access to every file, credential and network the service can reach. Git
review and narrow prompts do not limit that.

## PR Reviews

Clone to a temp directory for safe review:

```
terminal(command="REVIEW=$(mktemp -d) && git clone https://github.com/user/repo.git \"$REVIEW\" && cd \"$REVIEW\" && gh pr checkout 42 && codex review --base origin/main", pty=true)
```

## Parallel Issue Fixing with Worktrees

```
# Create worktrees
terminal(command="git worktree add -b fix/issue-78 ~/.hermes/cache/scratch/issue-78 main", workdir="~/project")
terminal(command="git worktree add -b fix/issue-99 ~/.hermes/cache/scratch/issue-99 main", workdir="~/project")

# Launch Codex in each
terminal(command="codex exec --sandbox workspace-write 'Fix issue #78: <description>. Do not commit.'", workdir="~/.hermes/cache/scratch/issue-78", background=true, pty=true)
terminal(command="codex exec --sandbox workspace-write 'Fix issue #99: <description>. Do not commit.'", workdir="~/.hermes/cache/scratch/issue-99", background=true, pty=true)

# Monitor
process(action="list")

# After completion: review the diff, run the tests, then commit
terminal(command="git status --short && git diff", workdir="~/.hermes/cache/scratch/issue-78")
terminal(command="git add <reviewed files> && git commit -m 'fix: ...'", workdir="~/.hermes/cache/scratch/issue-78")

# Push and create PRs (once the user has approved)
terminal(command="git push -u origin fix/issue-78", workdir="~/.hermes/cache/scratch/issue-78")
terminal(command="gh pr create --repo user/repo --head fix/issue-78 --title 'fix: ...' --body '...'")

# Cleanup
terminal(command="git worktree remove ~/.hermes/cache/scratch/issue-78", workdir="~/project")
```

## Batch PR Reviews

```
# Fetch all PR refs
terminal(command="git fetch origin '+refs/pull/*/head:refs/remotes/origin/pr/*'", workdir="~/project")

# Review multiple PRs in parallel
terminal(command="codex exec 'Review PR #86. First run git diff --stat origin/main...origin/pr/86 and git diff --name-only origin/main...origin/pr/86. Then inspect selected file diffs; do not load an unbounded PR diff unless the scoped review requires it.'", workdir="~/project", background=true, pty=true)
terminal(command="codex exec 'Review PR #87. First run git diff --stat origin/main...origin/pr/87 and git diff --name-only origin/main...origin/pr/87. Then inspect selected file diffs; do not load an unbounded PR diff unless the scoped review requires it.'", workdir="~/project", background=true, pty=true)

# Post results (public; once the user has approved the text)
terminal(command="gh pr comment 86 --body '<review>'", workdir="~/project")
```

## Rules

1. **Use `pty=true`** — the TUI needs it, and `codex exec` can sit waiting on an open stdin pipe without it
2. **Git repo required** — Codex won't run outside a git directory. For scratch use `cd "$(mktemp -d)" && git init`
3. **Use `exec` for one-shots** — `codex exec "prompt"` runs and exits cleanly
4. **`--sandbox workspace-write` for building** — edits without prompts, inside the sandbox; Hermes makes the commits
5. **Background for long tasks** — use `background=true` and monitor with `process` tool
6. **Don't interfere** — monitor with `poll`/`log`, be patient with long-running tasks
7. **Parallel is fine** — run multiple Codex processes at once for batch work, each in its own worktree
8. **Never add `--yolo` or `danger-full-access` on your own** — they need the user's request and an isolated environment
