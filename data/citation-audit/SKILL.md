---
name: citation-audit
description: >-
  Deep local bib/cite consistency audit for LaTeX projects: missing, duplicate
  and unused bibliography keys, field completeness, claim-citation support
  triage, hallucination-risk evidence and a reference audit ledger. External
  metadata database queries are a separate explicit opt-in; everything that
  cannot be confirmed stays UNKNOWN and is never labeled fabricated, and no
  citation is ever edited automatically. Use when the user asks to audit
  references, check 引用一致性, find missing/duplicate citations, verify
  参考文献真实性 or build a citation ledger for advisor review. Reuses the
  deterministic thesis-skills engines (integrity, risk, ledger); no full-text
  search service, no network by default.
license: MIT
compatibility: Requires Python 3.10+ (standard library only). Local checks need no network; the optional external check queries public metadata APIs.
metadata:
  author: quzhiii
  source: https://github.com/quzhiii/thesis-skills
  skill-set: thesis-skills
---

# citation-audit

Local bib/cite consistency audit for a LaTeX project, with an optional,
explicitly opt-in external metadata check. Built on the deterministic
`thesis-skills` evidence pipeline (citation integrity, hallucination risk,
claim-citation triage, reference audit ledger).

## When to use

- "Audit my references / 检查引用一致性 / 找缺失和重复的参考文献".
- The user wants to know which claims lack proper citation support.
- The advisor asked for a reference ledger before submission.

Do not use for: general pre-submission audit across format/language/structure
(use `thesis-audit`), or Word documents (use `thesis-review-handoff`).

## Non-negotiable rules

1. Default run is local-only: no network request is made.
2. `--external` (querying public metadata databases) requires the user's
   explicit request in the current conversation. Ask if unsure; never enable
   it because a report looks incomplete.
3. Any reference that cannot be confirmed - offline run, provider error, or a
   Chinese-language paper absent from queried databases - is reported as
   `UNKNOWN`. Never call an unconfirmed reference "fake" or "fabricated".
4. Never modify citations or bib entries. Suggestions are suggestions; edits
   are the author's job (or a separately confirmed fixer run in the repo).

## Workflow

1. Confirm the project root and the ruleset (default `university-generic`).
2. Run:

   ```bash
   python scripts/citation_audit.py --project-root <PROJECT_ROOT>
   ```

   Add `--external` only after the user explicitly opted in. Add
   `--ruleset <pack>` when a school pack was requested.
3. Read the JSON payload (`citation_integrity_status`, `external_check`,
   `summary_md`, `step_failures`) and
   `reports/citation-audit-summary.md`.
4. Present: blocking issues with `file:line`, the local consistency counts,
   the claim-citation triage highlights, and the manual verification queue
   (`reports/high-risk-references.csv`). Keep UNKNOWN labels verbatim.
5. If external was run, report how many entries stay UNKNOWN and point to
   `reports/external-verification-report.json` and
   `reports/missing-doi-candidates.csv` (candidate DOIs to check by hand).

## Failure recovery

| Symptom | Recovery |
|---|---|
| Engine not found / Python < 3.10 / wrong path | Same recovery table as the thesis-audit skill: `--engine-root`, `THESIS_SKILLS_HOME`, re-install, quote paths, newer Python |
| `--external` run finds nothing (offline/blocked) | Tell the user external check produced no usable report; all statuses stay UNKNOWN; offer a local-only re-run |
| A step failed but others succeeded | `step_failures` in the payload lists them; read the remaining reports and say which step is missing |

## References

- [references/report-reading.md](references/report-reading.md) - field-by-field
  guide to the integrity report, triage labels, risk CSV and external statuses.

## Boundary

Local deterministic checks do not prove a reference exists. External providers
cover mostly English scholarly metadata; absence there is UNKNOWN, not
evidence of fabrication. This skill does not edit references, does not promise
journal-specific compliance, and does not add a full-text search service.
