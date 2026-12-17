---
name: spc-check
description: Checks process measurements from a CSV against control limits, computed from the data or given, and the Western Electric run rules, listing each violation with its rule and the points involved. Use when someone asks "is this process in control", "any out-of-control points on this control chart", "check these measurements against UCL and LCL" or exports readings from a gauge or line. Not for bill of materials checks (use bom-check), machine OEE (use oee-report) or plain range rules on any CSV (use data-check).
license: MIT
metadata:
  pack: mfg
  version: 0.7.0
  needs: python3
---

# SPC check

Produces, for a series of process measurements in time order, the control limits used and every point or run of points that breaks a Western Electric rule, with the rule number, the side and the points involved.

## Done when

- `scripts/spc_check.py` ran on the data the user gave, and its RESULT line is reported as printed.
- The limits are stated with where they came from: given by the user, or computed (which points, which chart).
- Each violation is named with its rule, its side and its point numbers or labels, quoted from the script's FAIL lines.
- Values the script left out (empty, not a number) and limits computed from too few points are listed as not verified, not counted as fine.

End in exactly one state: **pass** (no rule broken), **fail** (one or more rule violations, each listed), **not verified** (name what could not be checked: unreadable values, too few points, zero-width limits), or **blocked** (no file, no value column, limits that do not make sense, subgroups of different sizes).

The rule set is the four Western Electric zone rules as commonly quoted (Statistical Quality Control Handbook, 1956), and the chart constants come from standard tables, both written from memory and marked unverified in `references/spc-rules.json`. A plant whose quality manual uses other rules (Nelson's eight, other run lengths) replaces that file. Where the data feeds a regulated record (medical devices, pharma, automotive PPAP), this check is not a validated system and a qualified quality engineer signs off.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The measurements | a CSV with one reading per row, in time order | ask for an export; end as blocked |
| Known limits (optional) | centre line and UCL/LCL, or centre and sigma, from the control plan | without them the limits are computed from the data and stated as such |

A spreadsheet (.xlsx) is not read directly: export the sheet to CSV first.

## Steps

The script is `scripts/spc_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/spc_check.py"`.

1. **Check needs.** Find the file and read its header row. Note the value column, a label column (sample, part, time) and a subgroup column if readings come in groups.
2. **Run the check.**
   ```
   python3 scripts/spc_check.py <data.csv> [--value COL] [--id COL] [--subgroup COL]
                                [--center X --ucl X --lcl X | --center X --sigma X]
                                [--baseline N] [--rules 1,2,3,4] [--out new-report.json]
   ```
   - No limits given: an individuals and moving-range chart (or X-bar and R with `--subgroup`) is computed from the data.
   - Limits from the control plan: pass `--center` with `--ucl` and `--lcl`. Use these whenever the user has them; limits computed from the same data hide a shift that was there from the start.
   - `--baseline N` computes limits from the first N points (a stable period) and checks the rest against them.
   - `--out` writes a JSON report to a new file and refuses to overwrite one.
3. **If blocked.** The script prints the columns it saw or the limit it could not use. Name the column or fix the limits with the user, and run again. Say which options were used.
4. **Report.** End state first. Then the limits and their source, each FAIL line (rule, side, points, values), the NOT VERIFIED items, and the note that the rule data is unverified.

## Rules

- Report the script's points and limits. Do not read a chart by eye or recount a run in the reply.
- Never edit the data file or drop an outlier to make the chart pass. An outlier is a finding.
- A point breaking rule 1 is often also part of a rule 2 or 3 run; list both as printed, do not merge them by hand.
- Control limits are not specification limits. A point inside the spec can still be out of control; say so if the user mixes them up.
- Limits computed from fewer than 20 points stay not verified, even when no rule broke.
- What caused a violation is for the process owner to find; the check names where, not why.

## Not for

- Loops or missing parts in a bill of materials → use `bom-check`.
- Availability, performance and quality from machine logs → use `oee-report`.
- Fixed range or not-null rules on any CSV → use `data-check`.
- Process capability (Cp, Cpk) against a specification; this check does not compute it.

## Level

- beginner: explain the zones (1, 2 and 3 sigma bands), why a run of 8 on one side matters, and the difference between control and specification limits.
- standard: as written.
- expert: the limits line, the FAIL and NOT VERIFIED lines and the RESULT line. Every rule runs at every level.
