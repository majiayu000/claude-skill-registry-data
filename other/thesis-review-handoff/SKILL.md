---
name: thesis-review-handoff
description: >-
  Bounded Word<->LaTeX review handoff for thesis projects: preview a
  review-friendly LaTeX-to-Word export for advisors, ingest advisor Word
  comments into structured issues, build a prioritized review package, and
  re-check the project after revisions. Writes .docx or migration targets
  only after an explicit preview and user confirmation; never promises
  lossless round-trip or automatic school-rule compliance. Use when the user
  asks to 导师返修交接, export the thesis to Word for the advisor, convert
  Word comments back into a fix list, 交接审阅意见, or re-check after
  revisions. Not for Windows auto-formatting of Word files.
license: MIT
compatibility: Requires Python 3.10+ (standard library only). No LaTeX or network required for preview, ingest and re-check; export-apply writes a .docx.
metadata:
  author: quzhiii
  source: https://github.com/quzhiii/thesis-skills
  skill-set: thesis-skills
---

# thesis-review-handoff

Bounded Word<->LaTeX review handoff and re-check, built on the deterministic
`thesis-skills` modules (01/02 migration, 03 review diff, 04 feedback ingest).

## When to use

- Advisor works in Word with track changes; the thesis lives in LaTeX.
- "Export a review copy to Word", "把导师的批注整理成修改清单",
  "re-check after I applied the revisions".

Not for: pre-submission audits (use `thesis-audit`), deep reference audits
(use `citation-audit`), or beautifying Word files.

## Hard rules

1. Preview before anything is written outside `reports/`.
2. `export-apply` runs only with `--confirm-apply confirm-apply` after the
   user saw the preview and said yes.
3. State the boundary every time: review-friendly export only; TikZ figures,
   complex macros, some math environments, bibliography styles and
   cross-references may degrade; no lossless round-trip; no automatic
   school-rule compliance.

## Workflow by scenario

### Export a review copy for the advisor

```bash
python scripts/review_handoff.py recheck --project-root <PROJECT_ROOT>
python scripts/review_handoff.py export-preview --project-root <PROJECT_ROOT>
```

Show the degraded-constructs list from the payload/report, then only after
the user confirms:

```bash
python scripts/review_handoff.py export-apply --project-root <PROJECT_ROOT> \
  --output-file <review-copy.docx> --confirm-apply confirm-apply
```

### Turn advisor comments into a fix list

1. Structure the advisor's comments into a small JSON file
   (`items[]` with `source_ref`, `text`, optional `category`, `file`, `line`,
   `old_text`, `suggestions`) and show it to the user for correction.
2. Run:

   ```bash
   python scripts/review_handoff.py ingest-feedback --project-root <PROJECT_ROOT> --input <feedback.json>
   ```

3. Read `reports/review-ingest-artifact.json`: normalized items, ambiguous
   flags, and split actions (what is mechanical vs. needs-human).
4. `python scripts/review_handoff.py review-package --project-root <PROJECT_ROOT>`
   builds the prioritized review queue and triage from existing checker
   reports (run `recheck` first if there are none).

### Re-check after revisions

```bash
python scripts/review_handoff.py recheck --project-root <PROJECT_ROOT>
```

Read `overall_verdict` from the payload and compare against the previous run;
present remaining findings with evidence.

## Failure recovery

| Symptom | Recovery |
|---|---|
| Engine not found / Python < 3.10 / wrong path | `--engine-root`, `THESIS_SKILLS_HOME`, re-install (`python install_openclaw.py skills --host <host>`), quote paths with spaces, newer Python |
| review-package: "No reports/ directory" | Run `recheck` first |
| ingest-feedback: file not found | Create the JSON from the template printed in the error |
| export-apply refuses | Pass exactly `--confirm-apply confirm-apply` after the user confirmed |

## References

- [references/handoff-boundaries.md](references/handoff-boundaries.md) - the
  export/migration boundary matrix and the feedback JSON schema.

## Boundary

This skill coordinates a review loop; it does not guarantee the advisor's
changes round-trip losslessly, does not verify school rules automatically,
and does not sign off a thesis. The author stays the decision maker.
