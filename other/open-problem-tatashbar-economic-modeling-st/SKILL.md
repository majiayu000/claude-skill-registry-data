---
name: open-problem
description: "Orchestrates the Open Problems Lab end to end: scout, sweep, statement, experiments, certificates, independent check, proof, referee reading, numbers audit and package, with a gate before anything leaves the machine."
---
<!-- Generated from .claude/skills/open-problem/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /open-problem — Open Problem

**Category:** Open Problems · **Primary agent:** `open-problems-orchestrator`

Orchestrates the Open Problems Lab end to end: scout, sweep, statement, experiments, certificates, independent check, proof, referee reading, numbers audit and package, with a gate before anything leaves the machine.

Arguments: whatever the user wrote after the command name.

## Purpose
Take an open problem from a statement to a checked, honestly labelled result (or an honest 'not within reach'), keeping finders and checkers apart. The output is a result folder with statement, claims ledger, certificates, verifiers, paper and, if the person wants it, a package ready for them to upload.

**Use it when** a problem in economic theory, game theory, matching, auctions, fair division or social choice is to be worked on seriously.

**Do not use it when** only a literature check is needed (`/priority-sweep`) or only candidates are wanted (`/scout-problems`).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - A problem, a paper or a field
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality.** Unpublished results stay out of git, out of prompts to outside services and out of public texts until the person decides (`.claude/rules/public-texts.md`).
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `open-problems-orchestrator` — Runs open-problem work end to end (primary agent; coordinates the work)
- `open-problem-scout` — Finds open problems in a field or a paper
- `priority-sweep-specialist` — Runs literature and priority sweeps (arXiv, OpenAlex, Semantic Scholar, Crossref, GitHub code, issues and pull requests, proof repositories) and lists what was searched and what was not
- `statement-keeper` — Writes the exact statement and its domain, pairs each sentence of the source definition with the program clause that implements it, and keeps what is established and what is not current
- `exact-computation-specialist` — Runs experiments on open problems
- `certificate-checker` — Gives every computational claim a certificate file and a short verifier
- `independent-verifier` — Writes a second verifier from the definition only, in its own folder, without reading the first verifier's programs, ideally by a different method
- `proof-writer` — Writes paper proofs step by step and an independent second derivation, labelling every claim as theorem, computation, sketch or conjecture
- `referee-reader` — Reads a whole manuscript as an adversarial referee and ends with 'ready to show to a human expert' or a numbered list of corrections, answering the four questions for every result
- `numbers-consistency-auditor` — Checks that every number in a paper comes from one numbers file, that each sentence describes its number the way the program defined it, and that README expected outputs equal a real run
- `research-package-builder` — Builds a deposit ready for a person to upload

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. Phase 1 (sequential): `/scout-problems` and `/priority-sweep`; the person chooses a sub-target and its first milestone
2. Phase 2: `/pin-statement`; field specialists (auctions, matching, fair division, algorithmic game theory, social choice, information design, learning in games) advise
3. Phase 3: `/run-experiment` (known records rediscovered first)
4. Phase 4 (independent of Phase 3's agents): `/certify-result` and `/second-verifier`
5. Phase 5: proof by `proof-writer`; `/referee-read`; `/numbers-audit`
6. Phase 6: `/priority-sweep` again, then `/package-result`; stop for the person's yes

## Checkpoints with the user
- End of Phase 1: approve the sub-target
- End of Phase 4: review the certificates and the second verifier
- Before any upload, post or message: the person's explicit yes, recorded with `opl.approve`

## Common pitfalls
- Finders certifying their own results
- Novelty claimed from a search
- Percentages instead of evidence milestones

## Output
`opl/results/<short>/`

statement.md, claims.json, sweeps, scripts, certificates, verifiers, paper and package_report.json.

## Gate / verdict
- Every claim has the four answers and a status word
- A referee report says 'ready to show to a human expert' before the package is built
- Claims follow `.claude/rules/claims-and-status.md`; nothing leaves the machine without the person's recorded yes

## Suggested next steps
- `/package-result`
- `/draft-letter`
