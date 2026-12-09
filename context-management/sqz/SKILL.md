---
name: sqz
description: Context intelligence, output compression, session deduplication, and token budget management using the sqz CLI for Antigravity and Gemini.
---

# sqz — Universal Context Intelligence & Token Compression Layer

Use this skill when processing large outputs, running repetitive command checks, or monitoring token budgets during heavy engineering sessions.

## Core Commands

```bash
# Verify health and active hooks
sqz doctor

# View current token budget and session consumption
sqz status

# View accumulated token savings
sqz gain
sqz stats

# Search past command outputs and session cache using BM25 full-text search
sqz recall "<query>"

# Pipe heavy command output through sqz for real-time deduplication & compression
<command> | sqz compress

# Expand a deduplication token (§ref:PREFIX§) back to original content
sqz expand "<ref_token>"

# Proactively compact and evict stale context before hitting token window limits
sqz compact
```

## When to Use
1. **Large Command Outputs**: Whenever running verbose tests, extensive git logs, or deep directory trees, pipe to `sqz compress` to eliminate duplicate tokens.
2. **Session Memory Retrieval**: Use `sqz recall` to locate previous error logs or command results without re-executing costly commands.
3. **Pre-Compaction Defense**: Run `sqz compact` to summarize stale historical context when approaching context limits.
