---
name: acr-check
description: Checks that an Accessibility Conformance Report (VPAT, .md or .csv) lists each WCAG 2.1 or 2.2 criterion for its level once, with an allowed status and a remark where not Supports. Use when someone asks "is our VPAT complete", "check this ACR before it goes to procurement", or which success criteria are missing or listed twice. Not for testing the site itself (use a11y-audit), plain-language reading level (use reading-level) or records retention (use retention-check).
license: MIT
metadata:
  pack: public
  version: 0.7.0
  needs: python3
---

# ACR check

Produces, for one Accessibility Conformance Report, the WCAG success criteria that are missing or listed twice, the statuses that are not allowed terms, and the rows whose status needs a remark and has none.

## Done when

- `scripts/acr_check.py` ran on the report the user gave, and its RESULT line is reported as it printed it.
- Each failure is named with its criterion number (and the missing criterion's name and level).
- The WCAG version and level checked are stated, and where they came from (the report's text or the user).
- Criteria marked Not Evaluated inside the stated level are listed as not verified, not counted as fine.
- The reply says the report was checked, not the product.

End in exactly one state: **pass** (every in-scope criterion listed once, statuses allowed, remarks given), **fail** (a missing or duplicate criterion, an empty or unknown status, a remark missing, Not Evaluated below Level AAA), **not verified** (Not Evaluated on an in-scope AAA criterion: name them), or **blocked** (no file, no table the script can map, version or level unknown).

Rule set: the success criteria of W3C WCAG 2.1 and 2.2 (`references/wcag-criteria.json`) and the conformance terms of the ITI VPAT 2.x template (`references/acr-statuses.json`). Both were written from memory on 2026-12-10 and are marked verified false; the script says so on every run. This checks the form and completeness of the report. It is not legal advice and does not show that the product conforms; a qualified accessibility reviewer signs off.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The report | a .md file with pipe tables (VPAT layout) or a .csv with one row per criterion | ask for an export; a .docx or PDF VPAT is saved as .md or .csv first; end as blocked |
| Version and level | "WCAG 2.2 Level AA" or "Conformance level: AA" in the file, or the user says | ask; end as blocked |

## Steps

The script is `scripts/acr_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/acr_check.py"`.

1. **Check needs.** Find the report. Read its first lines and one table header; do not read every row by hand.
2. **Run the check.**
   ```
   python3 scripts/acr_check.py <acr.md | acr.csv> [--wcag 2.1|2.2] [--level A|AA|AAA]
   ```
   - Without `--wcag` and `--level` the script reads them from the report's text. If the report names several versions (a VPAT covering 2.0, 2.1 and 2.2), ask which one is claimed and pass it.
   - A team or agency that uses other status words passes its own terms file with `--statuses`, in the format of `references/acr-statuses.json`.
   - `--criteria` replaces the criteria list, for example with one the user has checked against w3.org.
3. **If blocked on columns.** The script prints the headers it saw. Map them, for example `--map criterion="WCAG SC" --map status="Outcome"`, and run again. Say which mapping was used.
4. **Report.** End state first, then the version and level checked. Then each FAIL with its criterion, the NOT VERIFIED items, the warnings (a criterion not in that WCAG version, a level column that disagrees) and the count of skipped rows (Section 508 or EN 301 549 rows have no WCAG number and are skipped).

## Rules

- Report the script's findings. Do not mark a criterion as present because a remark on another row mentions it.
- Never edit the report. Missing rows and remarks are the author's to write, in their own template.
- A missing criterion is a finding even if the user says it does not apply: the report then needs a row with Not Applicable and a reason.
- 4.1.1 Parsing in a WCAG 2.2 report is a warning, not a failure: say that WCAG 2.2 removed it.
- The status words are the report's claims. Whether "Supports" is true is a test of the product, which this skill does not run.

## Not for

- Testing a page or app for accessibility failures → use `a11y-audit` (or `ios-a11y-check` for SwiftUI).
- Reading level of public-facing text → use `reading-level`.
- Records kept past the retention schedule → use `retention-check`.
- Writing the VPAT or deciding a status for the author.

## Level

- beginner: explain what Levels A, AA and AAA mean, what each status term means, and why a procurement reviewer rejects a report with gaps.
- standard: as written.
- expert: the FAIL and NOT VERIFIED lines and the RESULT line. Every check runs at every level.
