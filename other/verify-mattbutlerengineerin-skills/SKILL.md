---
name: verify
description: Use when implementation is complete and it's time to demonstrate the work meets the PRD's success criteria — running tests and collecting evidence — or when the user asks to verify the work. Produces verification.md.
metadata:
  author: Matt Butler
---

# Verify

Demonstrate — don't assert — that the built thing meets the PRD's success
criteria. Draft-first: run the checks, collect the evidence, present the
verdict.

## Process

1. Read only these sections of `../../docs/pipeline-protocol.md`:
   "Runs and run directories", "Soft gating", "Artifact frontmatter",
   and "Fail-closed roll-up" (do not load the whole file).

2. **Soft gate.** Predecessor: the run's breakdown with all items checked
   (`breakdown.md`, or every unfenced checkbox in `defect.md` with
   `re-entry: implement`). Run
   `python3 <this skill's directory>/../../tools/pipeline.py gate <run-dir> verify`.
   If items are open, say which and offer to route back to Implement (or
   verify the completed subset, noting the gap).

3. **Build the criteria list.** Run
   `python3 <this skill's directory>/../../tools/pipeline.py criteria <run-dir>`
   to extract every success criterion from `prd.md` (or `defect.md`), every
   `Accept:` line from the breakdown, and `ux_required`. Every success criterion from `prd.md`, plus
   every acceptance criterion from `breakdown.md` not already covered by a
   PRD criterion. Whenever `prd.md` says `ux: required`, also add the
   accessibility floor and named blockers from `../polish/SKILL.md` (step 5)
   as explicit criteria — each verified with quoted evidence (when a
   browser is available, include an axe pass with tags `wcag2a`, `wcag2aa`,
   `wcag21aa`, `wcag22aa`, quoting `violations` and `incomplete`, noting
   that automated WCAG 2.2 coverage is partial) or recorded as a labelled
   `NOT RUN` with the reason. A maintenance run has no `prd.md`: its
   criteria are the defect no longer reproducing (`defect.md`'s
   `## Reproduction / Evidence`) plus every work item's acceptance
   criterion.

4. **Verify each criterion.** Map criteria to checks before running them.
   Run shared checks once on the final code and cite the relevant result
   for each criterion. Keep required gates; use a walkthrough where a test
   can't show the outcome. A skipped test, empty selection or setup failure
   leaves that behavior `NOT RUN`, not green. Record for each: the
   criterion, the check performed, the evidence (actual output, not a
   summary of it), and PASS, FAIL or NOT RUN. The artifact's `## Summary` counts or
   names every NOT RUN / unknown criterion and never reads as an
   unqualified pass over them (the fail-closed roll-up; claim kinds in
   `../../CONTEXT.md`). A zero count ("0 NOT RUN") names nothing (ADR-0108)
   — re-count after any criterion changes.

5. **Report honestly.** Failures and gaps go in the artifact as failures and
   gaps — never soften them. A criterion that can't be verified is a finding
   in itself (and a lesson for the next PRD).

6. **Write the artifact.** Fill `TEMPLATE.md` (in this skill's directory)
   into the run directory as `verification.md` with protocol frontmatter.
   Run
   `python3 <this skill's directory>/../../tools/pipeline.py check-artifact <run-dir>/verification.md`
   to verify frontmatter, placeholders, and the fail-closed NOT RUN roll-up.

7. **Hand off.** Failures route back to Implement. Otherwise next stage is
   Review. Commit the artifact on the run's branch — the protocol's
   "Commit at the stage boundary" section owns the rule and the commit
   subject.

## Rules

- Test external behavior against the criteria — never implementation
  details.
- Evidence is quoted output, command results, or observed behavior — a
  checkbox with no evidence is an assertion, not a verification.
- Note what was NOT verified and why; silent coverage gaps read as "covered".
- **Maintenance runs**: Verify never scales away (the protocol's Run
  scale section) — the regression test, from the defect brief's
  reproduction evidence, is the centerpiece. Depth may scale; the
  regression never.
