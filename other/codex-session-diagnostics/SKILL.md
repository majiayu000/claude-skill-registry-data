---
name: codex-session-diagnostics
description: Use when auditing a completed agent session for missed skills, plan drift, repeated work, request conflicts, or verification gaps with redacted path:line evidence.
load_priority: on-demand
version: "19.1.1"
---

## TL;DR
Audit a finished session with read-only slices. One finding per dimension that has evidence. Redact before the reply. Do not write a report file unless the user asked.

# Session Diagnostics (`$diagnose`)

## When
`$diagnose`, `$session-audit`, or a request to review a completed session for missed skills, drift, repeated work, or missing verification. Do not run this on a session that is still implementing the fix.

## Dimensions
Check each one. The checklist and redaction list are in `references/dimensions-and-safety.md`.

1. Skill misses against the 1% Rule.
2. Repeated failing commands or the same file edited without a new fact.
3. Plan drift: scope the user did not ask for, skipped required steps, or a broken `AC-###` / `SILC-###` seam.
4. Repeated work: the same large file or the same check with no code change between runs.
5. Unresolved conflict between the user, repo rules, and the active spec.
6. A completion claim with no fresh command output.
7. Tool loops you can count. If you cannot count them, say unknown. Do not estimate tokens or money.

## How to read
Search, then read a window of about 150–250 lines. Do not paste a transcript into the reply or into another tool call.

## Reply
Skip a clean dimension with the word `clear`. For each finding:

- Class: `Must-Fix`, `Should-Fix`, or `Nice-to-Have`
- Evidence: `path:line` or `commit:<sha>`
- Symptom, cause, and the smallest skill, file, or check to change

Drop any claim you cannot point at. Replace secrets, tokens, emails, hostnames, and private URLs with `[REDACTED:<type>]` before the reply is shown. Do not recommend an exploit or a bypass.
