---
name: okr-check
description: Checks goals and key results (OKRs) in a CSV or JSON file for a number and unit in every target, an owner and a due date, recomputes each progress % from start, current and target, and ties current values to a metrics file. Use when someone asks "are our OKRs measurable", "is the progress on these key results right", "who owns this goal", or before OKRs go to a board or all-hands. Not for numbers in a weekly report (use weekly-report), action items from meeting notes (use meeting-actions) or rules on any CSV (use data-check).
license: MIT
metadata:
  pack: company
  version: 0.7.0
  needs: python3
---

# OKR check

Produces, for a set of key results, every target that is not measurable, every missing owner and due date, every stated progress % that does not recompute, and every current value that differs from its source metrics file.

## Done when

- `scripts/okr_check.py` ran on the user's OKR file, with `--metrics` when a source exists, and its RESULT line is reported as printed.
- Each failure is named with its key result and the expected value (the recomputed % or the source value).
- Key results the script could not check (no start or current value, a metric missing from the source) are listed as not verified, not counted as fine.
- If no metrics file was given, the reply says the current values were not tied to a source.

End in exactly one state: **pass** (every key result measurable, owned, dated, with progress that recomputes and current values that match the source), **fail** (a target without a number or unit, no owner, no due date, a target equal to its start, a progress % or current value that is wrong), **not verified** (name the key results and what could not be checked), or **blocked** (no OKR file, an unreadable file, or no column the script can map to a key result).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The OKRs | a CSV with one row per key result, or a JSON file of objectives with key_results | ask for an export; end as blocked |
| A source metrics file | a CSV with metric, value and optionally date, or a JSON of metric: value | run without it; the result is not verified for the source tie |

A slide or a doc of OKRs is not read directly: copy the key results into a CSV first (objective, key_result, owner, due_date, start, target, current, unit, progress, metric).

## Steps

The script is `scripts/okr_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/okr_check.py"`.

1. **Check needs.** Find the OKR file and any metrics file. Read the header rows only.
2. **Run the check.**
   ```
   python3 scripts/okr_check.py <okrs.csv | okrs.json> [--metrics metrics.csv] [--as-of YYYY-MM-DD]
   ```
   - `--as-of` picks the latest metric value on or before that date and lists key results past their due date.
   - `--tolerance` sets the allowed gap in percentage points; the default comes from `references/okr-rules.json` and is an mstack default, not a standard.
   - Progress works for targets that go down (churn from 5% to 2%): the formula is (current - start) / (target - start) x 100.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--map key_result="KR" --map current="Now"`, and run again. Say which mapping was used.
4. **Report.** End state first. Then each FAIL with the key result and the expected value, the NOT VERIFIED items, and the INFO lines (past due, owner taken from the objective).

## Rules

- Report the script's numbers. Do not recompute a % by eye or round a figure to make it fit.
- Never edit the OKR file or the metrics file. Corrections are the owner's to make.
- A target such as "launch the new onboarding" has no number: it is a finding, not something to rewrite in the reply. The user may turn it into a measurable target.
- A missing start value stays not verified. Do not assume it was zero.
- Past due key results are information, not a failure of the check. Whether a goal was ambitious enough is a judgement the user makes, not this skill.

## Not for

- Numbers in a weekly company report and their sources → use `weekly-report`.
- Action items, owners and due dates from meeting notes → use `meeting-actions`.
- Rules on any CSV (not null, unique, ranges) → use `data-check`.
- Figures in an investor update → use `investor-update-check`.
- Writing or choosing the goals themselves.

## Level

- beginner: explain the difference between an objective and a key result, and why a key result needs a start, a target and a unit.
- standard: as written.
- expert: the FAIL, NOT VERIFIED and RESULT lines only. Every check runs at every level.
