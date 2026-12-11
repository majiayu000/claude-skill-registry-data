---
name: brain-lint
description: "Audit the brain and report what is broken: run the deterministic checks of scripts/lint.py (frontmatter, descriptions, dead and ambiguous links, skill folders, em-dash, ground, timelines, banned formulas, the catalog), then the judgment checks no script runs yet (contradictions, stale pages, orphans, index drift, missing provenance, verbosity), labelled manual. Detect only: every finding carries a proposed fix, the ones that need a human decision become typed rows in 08-inbox/, and nothing is repaired. Use after a session that created or moved several files, on the scheduled sweep, before a milestone, or when a reference feels off. Not for: writing pages (ingest), reading the brain (query), compacting a doc (fold), applying the fixes it proposes (a separate approved edit), reviewing product code (code-review)."
when_to_use: "'fai il lint del brain', 'controlla il brain', 'cosa c'e' di rotto qui dentro', 'controlla solo 02-wiki', 'ci sono pagine orfane?', 'brain lint', 'audit the brain', 'health check', 'check consistency', '/brain-lint'. Also on the scheduled sweep of the desk rhythm file, after a restructuring session, and before a milestone such as a board meeting or handing the repo to a new operator. Not a trigger: 'compatta questo file' (fold), 'cosa sappiamo di X?' (query)."
goal: "Report every machine-checkable and judgment-level defect in the repo, with a proposed fix and zero repair."
outcome: "the run report in chat, grouped by severity; each finding that needs a human decision as a typed [PROPOSED] row in 08-inbox/structural/{YYYY-MM-DD}-brain-lint.md (a finding about a rule in 08-inbox/policy/, one about a skill in 08-inbox/skills/), opened as a pull request by .claude/hooks/inbox-pr.sh. Or a STOP record in chat and in .claude/skills/brain-lint/memory.md"
inputs:
  required: []
  recommended: [scope-path, focus-check]
tier: infrastructure
validation: verifiable
status: active
mcps_used: []
feeds_into: [slack]
version: 2
last_updated: 2026-11-22
model: sonnet
---

# brain-lint, the single auditor

One auditor for the whole repo: it walks the rules in `.claude/rules/` and reports where the files and the contracts disagree. Detect only. An auditor that repairs its own findings has no auditor, so a repair mode is earned one check at a time, after that check's proposed fixes have been accepted without correction across several runs, and no check has earned it.

## How it works

Cheap gates first. The script costs milliseconds and the judgment pass costs tokens, so the order never inverts.

### Stop 0, memory and scope

- Read [[.claude/skills/brain-lint/memory.md]] first: its learnings patch the stops below.
- The scope is the whole repo unless the operator names a folder, which reaches the script as `--path`, never as a filter applied after a whole-repo run.
- A folder named in words that matches several paths: `STOP: ambiguous scope`, naming the candidates.
- A request to fix what the run finds gets the report and the proposals, never an edit: say so in one line, then run the audit.

### Stop 1, run the script

    python3 .claude/skills/brain-lint/scripts/lint.py [--path <folder>]

Exit 0 is clean, 1 means findings, 2 means the scope does not exist: `STOP: scope missing`, naming the path. The script prints one section per check, and what each check catches is table A of [[.claude/skills/brain-lint/schemas/checks.md]]. Never re-verify by eye what a check owns: when the script missed a case, the fix is the script, proposed in `08-inbox/skills/`.

A finding of a reference check that looks wrong is tested before it is trusted or dismissed: `python3 .claude/skills/brain-lint/scripts/lint.py --selftest` proves those checks on the fixtures that must fire and the ones that must stay silent.

### Stop 2, open the contract the scope needs

One file, the one the scope needs, never all four by default. Pages in the numbered tree open [[.claude/rules/knowledge-format.md]]. Layout and door files open [[.claude/rules/naming-and-paths.md]]. Anything under `.claude/skills/` opens [[.claude/rules/skill-format.md]]. Generated copy opens [[.claude/rules/banned-formulas.md]].

### Stop 3, compact into a findings brief

The run holds the script output, a rule file and the pages, so the report is written from a brief and never from the pile: one row per candidate finding, `check · path:line · evidence · contract clause · severity · proposed action`. Check the brief before writing the report, because a wrong compaction degrades silently and the report still looks tidy.

### Stop 4, the judgment pass

Work table B of [[.claude/skills/brain-lint/schemas/checks.md]] by reading, the checks the scope or the operator's focus needs. Label every finding of it `[manual]`, so the report never claims a machine verified it. A table B check that cannot run in this scope is named with its reason: `STOP: check not runnable` when it was the one the operator asked for.

### Stop 5, severity and the proposal

- `critical`: a contract is broken and something downstream will read the wrong thing, a dead link on a live path, a canonical page with no frontmatter, two live claims that contradict.
- `warning`: a contract is broken with no immediate reader, a description over its cap, a stale `last-reviewed`.
- `info`: an observation, no rule broken.

Every finding carries its proposed action in one sentence. A finding whose fix changes a rule, a template under `_TEMPLATE/`, [[taxonomy.yaml]], a door file or the folder shape needs a human decision: it becomes a typed row in the inbox, per Output, and the file it names is left as it is. A finding that is already an open `[PROPOSED]` row in `08-inbox/` is reported with that file and filed no second time: `STOP: already proposed` for that row.

### Stop 6, hand off

On the scheduled run, the report also goes to [[.claude/skills/slack/SKILL.md]], variant `update`, which owns the health shape. A clean run is handed too, as one line: a check that speaks only when something is wrong cannot be told apart from one that stopped running.

## Output

The report, in chat, in this order:

1. Scope, file count, script exit code.
2. Findings by severity, each `severity · check · path:line · what · proposed action`, the script's findings and the `[manual]` ones kept apart.
3. The checks that did not run, by name, with the reason. Never omitted, even when the list is long.
4. Counts: files scanned, findings per check, table B checks run by reading and skipped.

The findings that need a human decision go to `08-inbox/structural/{YYYY-MM-DD}-brain-lint.md`, a finding about a rule to `08-inbox/policy/` and one about a skill to `08-inbox/skills/` under the same name. One `[PROPOSED]` row each, `target · what · why · suggested action · source · gaps`, per [[08-inbox/CLAUDE.md]]. Then `.claude/hooks/inbox-pr.sh {the file}` opens the pull request carrying that file alone. No page, rule or template is written.

**STOP record**, in chat and as a dated row `YYYY-MM-DD | scope | reason` under `## STOP records` of [[.claude/skills/brain-lint/memory.md]]:

- `clean run`: the script exited 0 and the judgment pass found nothing. A clean run is a result, not silence.
- `scope missing`: the path does not exist or holds no markdown file, and the script exited 2.
- `ambiguous scope`: a folder named in words matches several paths, all of them named.
- `already proposed`: the finding is an open row in `08-inbox/`, its file named.
- `check not runnable`: the check asked for is in table B and cannot run in this scope.

## References

- Memory, learnings and STOP records: [[.claude/skills/brain-lint/memory.md]]
- The deterministic half of this skill: [[.claude/skills/brain-lint/scripts/lint.py]]
- What each check catches, and the checks run by reading: [[.claude/skills/brain-lint/schemas/checks.md]]
- The reference predicate behind `backtick-should-be-link`: [[.claude/skills/brain-lint/scripts/fileref.py]]
- The catalog generator behind `catalog`: [[.claude/skills/brain-lint/scripts/reindex.py]]
- Page contract, frontmatter, ground, links, lifecycle: [[.claude/rules/knowledge-format.md]]
- Layout contract, tree, numbering, door files: [[.claude/rules/naming-and-paths.md]]
- Skill contract, frontmatter, folder anatomy: [[.claude/rules/skill-format.md]]
- The anti-slop payload: [[.claude/rules/banned-formulas.md]]
- The proposal gate and the typed row: [[08-inbox/CLAUDE.md]]
- The caps the `verbosity` check reads: [[07-memory/CLAUDE.md]]
- The scheduled hand-off: [[.claude/skills/slack/SKILL.md]]
