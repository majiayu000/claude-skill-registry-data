---
name: recall
tier: "1"
description: "Searches the project's log of past tool calls and commands (BM25 over observations.jsonl, with the ci_recall tool or /recall) and returns the closest, with redacted snippets, scores and timestamps. Use when you want to find a fix or command from days or weeks ago, when an error or task looks familiar, before a risky operation to learn how the last try went, or before re-reading large files an earlier session covered. Not a semantic search: it matches words in the log, and knows only what the hooks recorded. An optional hook, hooks/recall-briefing.mjs, runs one search on a session's first prompt when CLAUDE_RECALL_BRIEFING=1. Guidance for Law 1 (Research Before Executing)."
origin: continuous-improvement
user-invocable: true
---

# Recall — Episodic Search Over Past Sessions

Law 1 says research before executing. The cheapest research is your own history: the exact error you are staring at may have been solved three sessions ago. `observations.jsonl` already records every tool call, but an append-only log is not searchable. Recall turns that log into a ranked, queryable memory.

## When to Activate

- Before tackling a problem that feels familiar ("haven't I seen this error before?").
- Before a risky or destructive operation — check whether a past attempt failed.
- Before reading large files from scratch — a past session may already summarize the relevant facts.
- When onboarding into an unfamiliar area of the codebase that you have touched before.

## Core Concept

Recall builds an in-memory BM25 index over the observation rows and answers a query with the most relevant past activity, newest-first on ties:

```
ci_recall query="permission denied push"
ci_recall query="jq command not found" k=3
ci_recall query="auth login" since=7d
```

Each result is a past tool call with a redacted snippet, a relevance score, and a timestamp.

## Privacy

Snippets are passed through a secret redactor before they are surfaced. AWS access keys, JWT-shaped triplets, bearer tokens, `KEY`/`SECRET`/`TOKEN`/`PASSWORD` assignments, and long hex strings are masked. The observation log already caps output at 200 characters; redaction is the second layer.

## Limitations

- **Lexical, not semantic.** A query for "login" will not surface activity that only ever said "authentication". Search with the vocabulary that actually appeared in the tool calls, or try several phrasings.
- **Scoped to the captured history.** Recall only knows what the hooks recorded. Thin-schema rows (no input/output, emitted when the Node observer is not wired) contribute little signal.
- **In-memory rebuild per query.** Dependency-free and fast at current volumes; a `node:sqlite` FTS5 index is a planned follow-up if the log grows past ~100k rows.

## How to Invoke

Exposed as the `ci_recall` MCP tool (expert mode; the plugin install registers the server in that mode) and the `/recall` slash command. `query` is required; `k` (default 5) and `since` (ISO timestamp or `7d`/`24h`/`30m`) are optional.

## Pairs With

- **`gateguard`** (Law 1): after `hooks/gateguard.mjs` refuses a destructive command, recall whether a past attempt at the same thing failed, and put what you find in the message to the user. A refused command has no clearance: only the user can run it. The one thing that can be cleared is a file edit.
- **`continuous-improvement`** (core SKILL.md, Law 7 — Learn From Every Session) — recall is the retrieval side of the same observation log the instinct engine learns from.
