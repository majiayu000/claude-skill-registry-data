---
type: Skill
name: astro-triage
description: "Triage an Astro bug report: reproduce, diagnose, verify intent, and attempt a fix. Use when asked to triage an Astro issue."
license: MIT
metadata:
  type: Skill
  author: withastro
  source: "https://github.com/withastro/astro/tree/main/.agents/skills/triage"
  source-license: MIT
  synced: "2026-11-28"
  upstream-commit: "d5af08b"
---

# Triage

Triage a bug report end-to-end: reproduce the bug, diagnose the root cause, verify whether the behavior is intentional, and attempt a fix.

## General Rules

**Do not get stuck on infrastructure problems.** If a server won't start, a port is blocked, or a tool is unavailable in the CI environment — bail out after 2 attempts and write your report with the data you already have. Looping on server restarts or missing CLI tools wastes your entire time budget. A partial report with solid findings is infinitely more valuable than no report because you ran out of time fighting a stale process.

## Input

You need either:

- `issueTitle` and `issueBody` provided in args (preferred — use these directly as the bug report), OR
- A GitHub issue number or URL mentioned in the conversation (use `gh issue view` to fetch details)

If a `triageDir` is provided in args, use that as the working directory for the triage. Otherwise, default to `triage/gh-<issue_number>` (if you have an issue number) or `triage/current`.

## Step 1: Reproduce

Read and follow [reproduce.md](reproduce.md). Use a subagent for this step to isolate context.

After completing reproduction, check the result:

- If the issue was **skipped** (host-specific, unsupported version, etc.) — skip to Output.
- If the issue was **not reproducible** — skip to Output.
- If the issue was **reproduced** — continue to Step 2.

## Step 2: Diagnose

Read and follow [diagnose.md](diagnose.md). Use a subagent for this step to isolate context.

After completing diagnosis, check your confidence:

- If confidence is **low** — skip to Output.
- If confidence is **medium** or **high** — continue to Step 3.

## Step 3: Verify

Read and follow [verify.md](verify.md). Use a subagent for this step to isolate context.

After completing verification, check the verdict:

- If the verdict is **intended-behavior** — skip to Output. The issue is not a bug; do not attempt a fix.
- If the verdict is **bug** or **unclear** — continue to Step 4.

## Step 4: Fix

Read and follow [fix.md](fix.md). Use a subagent for this step to isolate context.

Whether the fix succeeds or fails, continue to Output.

## Output

After completing the triage (or exiting early), return your structured results so the orchestrator can post a comment and manage labels.

## In this repo

**Scope:** this is Astro's issue-triage pipeline, not a general bug-triage skill. It expects Astro's orchestrator args (`issueTitle`, `issueBody`, `triageDir`), an Astro checkout with `pnpm`, and the unit-test conventions it links to; run it against `withastro/astro`, not this repository. For NV oOS bugs use `mcp-ai-wpoos-test-suite` (PHPUnit and CI triage) or `mcp-ai-wpoos-git-ops` (PR and issue workflow) instead.

The four step docs stay in the skill root (`reproduce.md`, `diagnose.md`, `verify.md`, `fix.md`) so the links above resolve.

Source: [withastro/astro `.agents/skills/triage`](https://github.com/withastro/astro/tree/main/.agents/skills/triage) @ `d5af08b` — MIT, see `LICENSE`.
