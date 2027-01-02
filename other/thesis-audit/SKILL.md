---
name: thesis-audit
description: >-
  Read-only pre-submission audit for LaTeX theses and papers: checks citation
  integrity, missing/duplicate bibliography keys, broken references, format,
  language and structure findings, then produces a prioritized, evidence-linked
  issue list and an openable HTML report bundle. Use when the user asks to
  check a thesis or paper before submission, find remaining problems, audit
  references/format/structure, run 提交前检查 / 论文体检 / 查漏, or asks
  "what issues are left before I submit, don't change anything yet". Runs
  deterministic local Python checkers; never edits the thesis; no LaTeX or
  network required.
license: MIT
compatibility: Requires Python 3.10+ (standard library only). No LaTeX, no network access, no API keys.
metadata:
  author: quzhiii
  source: https://github.com/quzhiii/thesis-skills
  skill-set: thesis-skills
---

# thesis-audit

Read-only pre-submission audit for a LaTeX thesis project. It runs the
deterministic `thesis-skills` checkers and turns their reports into one
prioritized list. It never modifies the thesis.

## When to use

- "Check my paper/thesis for remaining problems before submission" (先不要修改).
- Audit requests covering citations, references, broken `\ref`, format,
  language and structure findings in one pass.
- The user wants evidence (file:line) for every finding, not opinions.

Do not use for: Word documents (use `thesis-review-handoff`), deep
bibliography audits with external databases (use `citation-audit`), or
applying fixes (this skill is read-only; fixes are a separate, confirmed step).

## Workflow

1. Confirm the project root (the folder with `main.tex` and chapters) and the
   school/rule pack. If the user has not named a school, say you will use the
   default `university-generic` rule pack. Never silently assume another
   school's rules.
2. Run the audit script from the skill directory:

   ```bash
   python scripts/thesis_audit.py --project-root <PROJECT_ROOT>
   ```

   Useful options: `--ruleset <pack>` (choices: `university-generic`,
   `tsinghua-thesis`, `tsinghua-thesis-experimental`, `demo-university-thesis`,
   `journal-generic`), `--quick` (six core checkers only), `--engine-root`
   (only if engine auto-detection fails).
3. Read the JSON payload on stdout: `overall_verdict`, `priority_items`,
   `sources_modified`, `summary_md`, `report_index_html`.
4. Open or point the user to `reports/thesis-audit-summary.md` (prioritized
   list) and `reports/index.html` (full bundle: final audit, reference ledger,
   claim-citation triage).
5. Present the findings in the user's language, keeping every `P0`/`P1`/`UNKNOWN`
   label, file:line location and code intact. Explain that `UNKNOWN` means
   "could not be verified here" (e.g. compile/export evidence not produced in
   this audit), not a failure and not a pass.
6. Offer next steps; do not execute destructive ones without the user asking:
   mechanical fix preview via the `thesis-skills` repo (`run_fix_cycle.py
   --apply false`), deep citation audit via `citation-audit`, review handoff
   via `thesis-review-handoff`.

## Guarantees and evidence

- Read-only: `*.tex`/`*.bib` files are SHA-256 hashed before and after the
  run; the payload's `sources_modified` field proves the audit changed nothing.
  Reports are written only under `<project>/reports/`.
- Local-only: no network access, no external database queries, no API keys.
  Compile check is skipped (no LaTeX needed); its absence is reported as
  `UNKNOWN` evidence, honestly labeled.
- Exit codes: `0` = audit ran (the business verdict PASS/WARN/BLOCK is inside
  the payload and summary, not the exit code); `2` = environment/input error
  with a recovery message.

## Failure recovery

| Symptom | Meaning | Recovery |
|---|---|---|
| "Could not locate a thesis-skills engine" | Engine repo/install not found | Pass `--engine-root <repo>`, set `THESIS_SKILLS_HOME`, or re-run the installer (`python install_openclaw.py skills --host <host>`), or `pip install` the package into the running Python |
| "Project directory not found" | Wrong path | Quote paths with spaces; check the folder really contains `main.tex` |
| "No .tex files found" | Not a LaTeX project | Point at the LaTeX project folder; Word-only theses belong in `thesis-review-handoff` |
| "Found .tex files but no obvious main file" | Unusual layout | Rename the main file to `main.tex` or pick a matching ruleset |
| Python version error | Python < 3.10 | Re-run with `py -3` / a newer interpreter |
| `reports/` files locked (Windows) | Report open in a viewer | Close the viewer and re-run |

## References

- [references/engine.md](references/engine.md) - what the audit runs, engine
  resolution details, full report map.
- [references/report-reading.md](references/report-reading.md) - how to
  interpret verdicts, findings and evidence so you can explain them.

## Boundary

Deterministic local checks only. This is not a school-compliance certificate,
not a language-polish service, and not an acceptance review. Absence of
findings is not a guarantee. All conclusions should be presented as findings
for the author to decide on.
