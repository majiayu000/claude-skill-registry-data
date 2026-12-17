---
name: oee-report
description: Works out availability, performance, quality and OEE per machine and shift from shift and downtime logs, and lists impossible values and log gaps. Use when someone asks "what was our OEE last week", "why is line 2's OEE so low", "check these machine logs", sees performance over 100%, or exports shift counts and downtime from an MES. Not for process measurements against control limits (use spc-check), bill of materials checks (use bom-check) or plain rules on any CSV (use data-check).
license: MIT
metadata:
  pack: mfg
  version: 0.7.0
  needs: python3
---

# OEE report

Produces availability, performance, quality and OEE for each machine and shift, summed per machine and per shift name, with every impossible or inconsistent log value and every gap in the logs named.

## Done when

- `scripts/oee_report.py` ran on the user's shift log (and downtime log, if there is one), and its RESULT line is reported as it printed it.
- Each FAIL is named with its machine, shift and row, and what the numbers should have allowed.
- Every GAP line is listed, with what it means for the OEE of that machine.
- Figures the script could not work out (a missing ideal cycle, an unreadable count) are listed as not verified, not counted as fine.

End in exactly one state: **pass** (every shift has its figures and none is impossible; gaps may still be listed), **fail** (an impossible or inconsistent value: good above total, performance above 100%, downtime longer than the planned time, overlapping records or stops, an end before its start), **not verified** (name the shifts and the figure that could not be worked out), or **blocked** (no rows, columns the script cannot map, a file it cannot read).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| A shift log | CSV, one row per machine per shift: machine, start, end, counts | ask for an MES or spreadsheet export as CSV; end as blocked |
| Downtime | a CSV of stops, or a downtime-minutes column, or the user's word that there were none | without it availability is not verified; ask for the stop log |
| Ideal cycle times | a column, or a per-machine JSON file | without them performance and OEE are not verified; ask for the nameplate or validated cycle times |

A spreadsheet (.xlsx) is not read directly: export each sheet to CSV first.

## Steps

The script is `scripts/oee_report.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/oee_report.py"`.

1. **Check needs.** Find the shift log and any downtime log. Read their header rows; do not read every row by hand.
2. **Run the report.**
   ```
   python3 scripts/oee_report.py shifts.csv --downtime downtime.csv [--ideal ideal.json] [--out oee.csv]
   ```
   - No stop log and the user says there were no stops: `--no-downtime`. Never add it on a guess.
   - Ideal cycle times per machine: `--ideal` with a JSON file; `references/ideal-cycles.json` shows the format, and its machines and times are made up.
   - In the downtime log, a `planned` column of yes/no (or a category of planned/unplanned) splits planned stops, which shorten planned time, from unplanned ones, which lower availability. Without it every stop counts as unplanned; say so.
   - `--perf-tolerance` sets how far above 100% performance is accepted; the default is in `references/oee-limits.json` and is a choice, not a standard.
   - `--out` writes the table to a new CSV and refuses an existing file.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--map machine="Asset" --map total_count="Parts"` (or `--map-downtime` for the stop log), and run again. Say which mapping was used.
4. **Report.** End state first. Then the per-machine OEE with its A, P and Q, each FAIL with machine, shift and row, the NOT VERIFIED items, and the GAP lines.

## Rules

- Report the script's figures. Do not recompute OEE by eye or round it differently in the reply.
- Never edit the logs. A wrong count or a missing record is for the user to correct at the source.
- Performance above 100% means the count or the ideal cycle time is wrong. Do not report that shift's OEE as good news.
- A GAP is not a failure of the check, but the machine's OEE covers only its logged time. Ask whether the machine was meant to run then.
- The world-class figure in `references/oee-limits.json` is an unverified, often-quoted benchmark. Show it as a comparison only, never as a pass mark.
- Where the planned/unplanned split was assumed, say so next to the availability figure.

## Not for

- Process measurements against control limits or run rules → use `spc-check`.
- Loops, missing parts or quantities in a bill of materials → use `bom-check`.
- Rules on any CSV (not null, unique, ranges) → use `data-check`.
- Why a machine stopped, or what to change on the line. This skill gives the numbers, not a root cause.

## Level

- beginner: explain what availability, performance and quality each measure, and why planned stops are left out of planned time.
- standard: as written.
- expert: the per-machine lines, the FAIL, NOT VERIFIED and GAP lines and the RESULT line. Every check runs at every level.
