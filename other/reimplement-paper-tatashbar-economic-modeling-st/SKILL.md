---
name: reimplement-paper
description: "Writes new code from the paper's text alone, without reading the authors' code, and lists every ambiguity with the choice made."
argument-hint: "[paper] [data]"
user-invocable: true
allowed-tools: Read, Glob, Grep, Write, Edit, Bash, AskUserQuestion, Task
---

# /reimplement-paper — Reimplement Paper

**Category:** Paper Replication · **Primary agent:** `independent-reimplementation-specialist`

Writes new code from the paper's text alone, without reading the authors' code, and lists every ambiguity with the choice made.

Arguments: `$ARGUMENTS`

## Purpose
Test whether the paper's description suffices to obtain its results, independently of the authors' code.

**Use it when** there is no code, or an independent check is wanted.

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The paper
   - Data (the authors' or reconstructed)
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `independent-reimplementation-specialist` — Writes new code from the paper's text alone, without reading the authors' code, and records which steps the text left ambiguous and which choice was made (primary agent; coordinates the work)
- `data-reconstruction-specialist` — Rebuilds a paper's data set from public sources when the authors' data are missing
- `theory-and-model-results-checker` — Checks the theoretical and model-based results of a paper

Run these agents as subagents (the `Task` tool), in parallel where the steps are independent. Subagents only write to the paths named in your instructions.

## Workflow
1. Rebuild or load the data; compare descriptive statistics with the paper
2. Write the code from the text in a separate folder; do not read the authors' code
3. Add `reimplementation` attempts
4. Hand the list of ambiguities to `/reanalyze-robustness`

## Checkpoints with the user
- Review the ambiguity list

## Common pitfalls
- Choosing the option that matches without saying so

## Output
`replication/<short>/reimplementation/`

Code, data scripts, the ambiguity list and the attempts in the ledger.

## Gate / verdict
- Independence stated and true
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/reanalyze-robustness`
- `/assess-replication`
