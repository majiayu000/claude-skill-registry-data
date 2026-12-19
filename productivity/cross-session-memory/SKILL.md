---
name: cross-session-memory
description: Use when agent work spans multiple sessions and the next session needs bounded, secret-free state — architecture-decision index, acceptance-contract index, open questions, verification commands — carried in repository files, not chat history.
license: MIT
---

# Cross-Session Memory

## Purpose

Carry exactly what the next agent session needs across the session
boundary — and nothing else. Memory is a bounded, secret-free, git-tracked
index of pointers to durable artifacts, written at session boundaries, so
work resumes without re-deriving decisions and without importing the
previous session's conversation.

Memory is **derived state**: the repository's real artifacts (decision
records, acceptance contracts, specs, tests) are the source of truth. The
memory file indexes them. When memory and artifact disagree, the artifact
wins and the memory is corrected.

## Activate when

- an effort larger than one session is starting (`planning-wayfinder`,
  `planning-tickets` output) and state must persist between sessions
- a session is ending with work unfinished and decisions made
- a new session begins on previously-started work and must load context
  quickly instead of re-deriving it
- an architecture decision was made in-session and must survive into the
  durable record before the session ends

## Repository inspection

- find the project's agent entry (`AGENTS.md`; the `rails-agents-md` skill
  governs it) — its decision index and verification commands are the
  baseline this memory extends with effort-local state
- find where durable state lives: `docs/adr/` or the decision directory,
  `docs/planning/` or the planning tracker, `docs/acceptance/` for
  acceptance contracts
- locate the effort's existing memory file, if any, and the index format it
  already uses; continue it rather than starting a second layout
- check what must never enter memory in this project: credentials,
  `.env` values, tokens, internal URLs, customer identifiers, and anything
  the project's `SECURITY.md` or policy marks secret-shaped

## Decision rules

1. **Four sections, nothing more.** Memory holds: the architecture-decision
   index (one line per decision, pointing at the durable record), the
   acceptance-contract index (one line per feature contract and its
   status), open questions (each with its owner and how it will be
   resolved), and the verification commands actually used this effort.
   Anything else belongs in an artifact, not in memory.
2. **Point, do not copy.** A memory entry names the artifact and its
   location. Copying an ADR's reasoning into memory creates a second
   source that drifts; the index line is the whole relationship.
3. **Secret-free by construction.** No credentials, tokens, passwords, API
   keys, connection strings, or secret-shaped values, ever. If the value
   looks like a credential, it does not go in memory even when "harmless" —
   memory is git-tracked and diff-visible.
4. **No chat carryover.** Conversation transcripts, prompt dumps, model
   outputs, and reasoning traces are not memory. Write the *outcome*
   (decision, open question, command) in the file, not the exchange that
   produced it.
5. **Write at session boundaries.** At session end: update the index,
   promote in-session decisions to durable records first (`docs/adr/`),
   then point at them. At session start: read the memory and the artifacts
   it names. Memory is never updated mid-task except to correct an index
   that has gone stale.
6. **Bounded and prunable.** One page, hard cap. Entries whose artifacts
   are merged, closed, or deleted are pruned in the same commit. When the
   effort completes, the memory file is deleted or archived — memory that
   outlives its effort becomes noise.
7. **Memory is not a spec.** Requirements and design live in
   `planning-spec` output and decision records; the memory only indexes
   them. If a section starts growing reasoning, move that reasoning into
   the owning artifact.

## Memory file template

```markdown
# memory/<effort-id> — <title>

## Architecture decisions (index)
- refund_lines in integer cents — docs/adr/0007
- job queue is Solid Queue (Rails 8 default) — docs/adr/0012

## Acceptance contracts (index)
- docs/acceptance/partial-refunds.md — AC1..AC3 green, AC4 red

## Open questions
- Q: does InvoiceExport need backfill for historical partial refunds?
  owner: <who>; resolve by: spec review in docs/planning/0042

## Verification commands used this effort
- pack test command (agentic-rails-pack#commands.test) on test/models/refund_test.rb
- bin/rails test:system test/system/partial_refunds_test.rb
```

## Agent review checklist

- [ ] only the four sections present: decision index, contract index, open questions, commands
- [ ] every entry resolves to an artifact that exists in the repository
- [ ] secret scan of the memory file is clean
- [ ] no conversation, agent output, or reasoning traces pasted in
- [ ] file within its bound; entries for merged or closed work pruned

## Anti-patterns / failure modes

- pasting the conversation, agent output, or reasoning traces into the file
- storing tokens, `.env` values, or secret-shaped strings in a tracked file
- copying ADR text or contract tables instead of indexing them
- unbounded growth across sessions; entries for merged or closed work
- memory that contradicts the durable record and was never reconciled
- a second spec hidden inside "open questions" (planning-spec owns specs)
- editing memory mid-task with half-made decisions that the next session
  treats as settled

## Verification

- the memory file is under its bound; every index entry resolves to an
  artifact that exists in the repository
- no entry matches secret shapes: run the project's secret scan
  (`gitleaks`, `trufflehog`, or the repo's own scanner) against the file

```bash
git grep -iE "(token|secret|password|api[_-]key)" -- docs/memory 2>/dev/null
# no hits on the memory file
```

- a fresh session, given only `AGENTS.md` and the memory file, restates the
  effort's decisions, open questions, and next seam correctly without
  reading any prior conversation

## Source foundation

Built for this pack's RFC 0001 (`docs/rfc/0001-agentic-rails-pack.md`)
from the Rails AI operating disciplines (cross-session memory; observed
Stage-3 failure mode of agents forgetting architecture decisions across
sessions; https://rubyonrails.org/ai). The secret-free boundary is the same
discipline this pack's `scripts/agent_dispatch.rb` applies before any
payload reaches a prompt, and the index-not-copy rule mirrors this pack's
cross-pack snapshots, which record companions' state as pinned references.
