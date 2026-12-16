---
name: show-me-your-work
description: "Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). Local by default; commit it when a reviewer needs the trail to trust the result. Use for /show-me-your-work, autonomous or multi-phase runs, or work a human reviews after stepping away."
disable-model-invocation: true
---
# Show me your work

Keep one canonical TSV decision log (`references/decision-log-template.tsv`), one single-line row per decision, with evidence as pointers rather than prose.

## Format & Logging
Columns: `ts` (ISO8601), `phase`, `decision` (1 line), `why` (plain words, no jargon tags), `evidence` (SHA, PR #, `file:line`, artifact/trace/screenshot path), `result` (`tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`).
Example:
```
ts	phase	decision	why	evidence	result
2026-05-24T09:02:00Z	frame	counted the work first, about 100 components	size before starting a long run	commit 3a9f1c2	found 5 blockers
```
Use plain words (**unslop** applies). Append with `scripts/log.sh <logfile> <phase> <decision> <why> <evidence> <result>` (stamps `ts`, creates header, strips tabs/newlines, prefixes `=+-@` with `'`; raw `printf` must guard those bytes too). Log decision points, completed units + checks, pivots/reverts, blockers, gate fixes, and one row per loop iteration.
When a run (new chat, pickup, replacement) appends to an existing log or after another run's `start` row, first read tail rows and write a `start` row naming the prior foreign `ts` range and this run's id as evidence (use `start` for nothing else).

## Storage, Audit, & Cross-model review
- **Where it lives:** keep untracked at `decisions.tsv` or `.audit/<task-slug>.tsv`; commit only when a reviewer needs the trail to trust the result. Append-only (supersede mistakes with new rows; never edit/delete). Prefer committed-script evidence (**encode-lessons-in-structure**). View with `column -s$'\t' -t decisions.tsv`.
- **Transcript audit:** before handing back, read this run's active-workspace transcript (never glob other workspaces) and verify every stretch of this run's rows (`start` to next foreign `start`): every row maps to a real action, evidence resolves, and shaping pivots/abandons aren't omitted; append superseding rows for any wrong/fabricated claim.
- **Cross-model review:** get a separate run on another coding tool (started by goal session) to audit trail + transcript for weak evidence, unproven claims, risky choices, or missed gaps. End the reply with an `Attention` section starting with `reviewed by <tool>` on its own line, then flagged rows/moments (or `No flags`).
- **Composing:** other skills reference this skill by name instead of restating columns.
