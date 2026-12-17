---
name: bom-check
description: Checks a bill of materials CSV against the item master for loops, parts missing from the item master, quantities of zero or below and units of measure that differ, then flattens it into a total quantity per component. Use when someone asks "check this BOM before release", "is there a circular reference in our structure", "how many screws for 200 units" or exports a multi-level BOM from an ERP. Not for process data against control limits (use spc-check), machine OEE (use oee-report) or plain rules on any CSV (use data-check).
license: MIT
metadata:
  pack: mfg
  version: 0.7.0
  needs: python3
---

# BOM check

Produces, for a bill of materials and its item master, every loop, every part the item master does not know, every quantity of zero or below, every unit that differs from the item master, and the flattened total of each component for a given build quantity.

## Done when

- `scripts/bom_check.py` ran on the BOM and item master the user gave, and its RESULT line is reported as printed.
- Each loop is shown as its path (A -> B -> A); each missing part, bad quantity and unit mismatch is named with its parent, component and row.
- Flattened totals are quoted from the script's output for the build quantity the user asked about, or the reply says why a top item was not flattened.
- Lines the script could not check (an unreadable quantity, a unit missing on the line or in the item master) are listed as not verified, not counted as fine.

End in exactly one state: **pass** (no loops, every item known, quantities above zero, units match), **fail** (a loop, a missing item, a quantity of zero or below, a unit mismatch), **not verified** (name the lines and what could not be checked), or **blocked** (a file is missing or empty, or the columns cannot be mapped).

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The BOM | a CSV with one row per parent-component line (all levels in one file) | ask for an export; end as blocked |
| The item master | a CSV with one row per item and its stock unit | without it nothing can be checked; ask for it and end as blocked |

A spreadsheet (.xlsx) or an indented BOM report is not read directly: export it as a single-level parent-component CSV first.

## Steps

The script is `scripts/bom_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/bom_check.py"`.

1. **Check needs.** Find the BOM and the item master. Read their header rows; do not trace the structure by hand.
2. **Run the check.**
   ```
   python3 scripts/bom_check.py bom.csv --items items.csv [--top FG-100] [--build 200] [--out flat.csv]
   ```
   - Without `--top`, every parent that is never a component is treated as a top item and flattened.
   - `--build` is how many top items to flatten for; the default is one.
   - `--out` writes the flattened totals to a new CSV and refuses an existing file.
   - Unit spellings such as PCS and EA are merged by `references/uom-aliases.json`, a small example set. Pass `--uom-aliases` with the company's own list when it differs. No conversion factor is applied: a line in FT against an item in M stays a mismatch.
3. **If blocked on columns.** The script prints the columns it saw. Map them, for example `--map parent="Assembly" --map qty="Qty Per"` or `--item-map item="Part No"`, and run again. Say which mapping was used.
4. **Report.** End state first. Then each FAIL line, the NOT VERIFIED lines, the warnings (the same pair on two lines) and the flattened totals the user asked about.

## Rules

- Report the script's numbers. Do not multiply quantities by eye or fix a figure in the reply.
- Never edit the BOM or the item master. Corrections are made in the user's ERP or PLM.
- A loop blocks flattening of every top item above it; say so rather than giving partial totals.
- A unit mismatch is a finding even when a conversion looks obvious; the user decides which side is wrong.
- Scrap, yield and phantom handling are not applied; say so if the user's totals need them.

## Not for

- Process measurements against control limits or run rules → use `spc-check`.
- Availability, performance and quality from machine logs → use `oee-report`.
- Generic CSV rules (not null, unique, ranges) → use `data-check`.
- What changed between two BOM revisions → use `data-diff`.

## Level

- beginner: explain what a BOM loop does to MRP and why units must match the item master.
- standard: as written.
- expert: the FAIL and NOT VERIFIED lines, the totals asked for and the RESULT line. Every check runs at every level.
