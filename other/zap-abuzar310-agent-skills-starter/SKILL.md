---
name: zap
description: Token-saving shell wrapper. Run noisy commands (git status/diff/log, ls, find, test runners, build tools, verbose scripts) through zap.py to dedupe, collapse, and truncate their output before it reaches the model. Use for any Bash command likely to print more than ~40 lines.
---

# Zap — trim command output to save tokens

`zap.py` runs a shell command and filters its output (dedupe repeated lines,
collapse blank runs, keep only failures/summaries for tests, cap directory
listings, head/tail-truncate anything huge) so large command output costs far
fewer tokens.

## When to use
Wrap a command with zap when its output is likely long/noisy:
- `git status`, `git diff`, `git log`
- `ls`, `find`, `tree`
- test runners: `pytest`, `npm test`, `cargo test`, `go test`, `jest`, `vitest`
- build/install: `npm install`, `pip install`, `cargo build`
- any verbose script

Do NOT wrap:
- commands whose full exact output you need verbatim
- interactive commands
- commands using pipes/redirects/globs (zap runs argv directly, no shell)
- tiny commands (`pwd`, `echo`, single-line output) — no benefit

Prefer the dedicated Read/Grep/Glob tools for reading files and searching —
those already cap output. Zap is for *shell command* output.

## How to run
```bash
python "C:/Users/suhai/Downloads/New folder/.claude/skills/zap/zap.py" <command> [args...]
```
Examples:
```bash
python ".../zap.py" git status
python ".../zap.py" pytest -q
python ".../zap.py" ls -la node_modules
```

Tune the cap with `ZAP_MAX` (default 80 lines):
```bash
ZAP_MAX=40 python ".../zap.py" git diff
```

Output ends with a footer like `[zap: 1240->78 lines · exit 0]` so you can see
how much was trimmed and the real exit code (zap passes it through).
