---
name: replicate-paper
description: "Replicates a paper or working paper end to end and reports how far its results hold and by how much: claims, package search, reproduction, reimplementation, robustness, assessment and report."
---
<!-- Generated from .claude/skills/replicate-paper/SKILL.md by tools/sync_agents.py. Edit the source, then run the script. -->

# /replicate-paper — Replicate Paper

**Category:** Paper Replication · **Primary agent:** `paper-replication-orchestrator`

Replicates a paper or working paper end to end and reports how far its results hold and by how much: claims, package search, reproduction, reimplementation, robustness, assessment and report.

Arguments: whatever the user wrote after the command name.

## Purpose
Feed the studio a paper (a PDF, a link or a folder with the paper and any code and data) and get back a replication ledger, the code and logs of every attempt, and a report that answers: to what extent do the results hold, and by how much do the replicated numbers differ?

**Use it when** a paper's results are to be used, questioned or taught, or a replication is the research task itself.

**Do not use it when** the results are the studio's own model outputs (`/replicate`).

## Before you start
1. **Check required inputs.** For each input below record `FOUND` or `ABSENT` (never 'assumed'):
   - The paper (PDF, link or text)
   - The authors' replication package, if the person already has it (optional)
   If a required input is `ABSENT`, that part is **`NOT ASSESSED — NO DATA`**: do not estimate or invent it; name what is missing and which skill produces it. If all required inputs are absent, stop and say so.
2. **Check confidentiality and licenses.** Respect the data's license and classification (`.claude/docs/confidentiality-and-ai-use.md`); restricted data never go into prompts or outside services.
3. **Collaboration.** Follow `.claude/docs/collaboration-protocol.md`: ask questions first, present options, get approval before writing files, and update `production/session-state/active.md` after each approved section.

## Agents
- `paper-replication-orchestrator` — Runs the replication of a paper or working paper end to end (primary agent; coordinates the work)
- `paper-claims-extractor` — Reads a paper and lists every result to be checked (table cells, coefficients, standard errors, statistics, headline sentences) with location, reported value and precision, in the replication ledger
- `replication-package-locator` — Finds the authors' code and data (journal archives, openICPSR, Dataverse, Zenodo, GitHub, authors' pages), checks licenses and access, and lists what was searched and what was not
- `data-reconstruction-specialist` — Rebuilds a paper's data set from public sources when the authors' data are missing
- `computational-reproduction-specialist` — Reruns the authors' code on their data in a clean environment (Stata, R, MATLAB, Dynare, Python, Julia, EViews) and records each reproduced number, the environment and every manual step
- `independent-reimplementation-specialist` — Writes new code from the paper's text alone, without reading the authors' code, and records which steps the text left ambiguous and which choice was made
- `robustness-reanalysis-specialist` — Tests how far results survive other reasonable choices and new data
- `theory-and-model-results-checker` — Checks the theoretical and model-based results of a paper
- `replication-assessment-specialist` — Judges how far and by how much results hold
- `replication-report-writer` — Writes the replication report and, if wanted, a neutral draft letter to the authors

Each agent is defined in `.claude/agents/<name>.md`. If your tool runs subagents, run these agents as subagents, in parallel where the steps are independent; otherwise read each agent's file and apply its instructions in turn. Subagents only write to the paths named in your instructions.

## Workflow
1. `/extract-claims`: the ledger with every claim, headline claims marked; the person confirms scope, tolerance and levels
2. `/find-replication-package`: code and data, licenses, what was searched and not searched
3. `/reproduce-results` if a package exists; `/reimplement-paper` (independent of the reproduction) if not, or as a second check
4. `/reanalyze-robustness`: variants fixed in advance, then run
5. `/assess-replication`: status words, extent and size, from the ledger alone
6. `/replication-report`; stop for the person's review

## Checkpoints with the user
- After the claims: approve scope, tolerance and levels
- Before downloading anything: the person's yes
- After the assessment: review gaps and causes
- Before any message to authors or publication: the person's explicit yes

## Common pitfalls
- Replicating the easy tables instead of the headline results
- Reporting changes in significance as failures
- Leaving out what was not tested

## Output
`replication/<short>/`

replication.json, code and logs for each level, assessment.json and report.md.

## Gate / verdict
- The ledger check passes and every headline claim has an attempt or a reason
- Every number in the report comes from the assessment
- Follows `.claude/rules/replication.md`; nothing is sent or published without the person's explicit yes

## Suggested next steps
- `/replication-report`
- `/robustness-check`
