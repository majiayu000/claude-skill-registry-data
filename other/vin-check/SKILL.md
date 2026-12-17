---
name: vin-check
description: Checks VINs in a CSV, text file or typed list for 17 characters without I, O or Q, the North American check digit, a valid model-year code and repeats. Use when someone asks "are these VINs valid", "check the VINs in our stock list", "is this vehicle number typed right", or before a dealer, fleet or auction file goes out. Not for parts fitment tables (use parts-fitment-check) or general rules on any CSV column (use data-check).
license: MIT
metadata:
  pack: auto
  version: 0.7.0
  needs: python3
---

# VIN check

Produces, for a list of vehicle identification numbers, every VIN with the wrong length, a forbidden or unknown character, a wrong check digit where one is required, an invalid or mismatched model-year code, and every VIN that appears more than once.

## Done when

- `scripts/vin_check.py` ran on every VIN the user gave, and its RESULT line is reported as it printed it.
- Each failure is named with its row (or line) and the VIN, and says what is wrong at which position.
- VINs the script could not check (masked characters, a model year before 1981, an unreadable year) are listed as not verified, not counted as fine.
- Check-digit warnings on VINs from outside North America are reported as warnings, with the market question put to the user.
- The reply says the rule data is from 49 CFR Part 565 and ISO 3779, marked unverified in `references/vin-rules.json`, and that this is a format check only.

End in exactly one state: **pass** (every VIN has a valid structure, check digit where required, year code, and no duplicates), **fail** (a wrong length, an I, O, Q or other bad character, a wrong check digit where it applies, a bad or mismatched year code, an empty VIN, a duplicate), **not verified** (name the VINs and why), or **blocked** (no input, no VIN column the script can find, an `--out` file that already exists).

The rule set is the US VIN rule (49 CFR Part 565) and ISO 3779, as written in the references file on 2026-12-10 and not re-read from the primary text. A VIN that passes may still belong to no vehicle or to a different one: the check says nothing about identity, title, theft or recalls. It is not legal advice; a qualified person signs off where a VIN matters for registration or sale.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The VINs | a .csv or .tsv with a VIN column, a .txt with one VIN per line, or VINs typed in the request | ask for the export; end as blocked |
| The market | where the vehicles are sold, if any VIN does not start 1-5 | without it, non-North-American check digits are warnings only |

A spreadsheet (.xlsx) is not read directly: export the sheet to CSV first.

## Steps

The script is `scripts/vin_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/vin_check.py"`.

1. **Check needs.** Find the file. Read its header row only; do not check VINs by eye.
2. **Run the check.**
   ```
   python3 scripts/vin_check.py <stock.csv | vins.txt> [--market auto|na|other] [--allow-duplicates]
   python3 scripts/vin_check.py --vin <VIN> [--vin <VIN> ...]
   ```
   - `--market na` when the vehicles are US or Canadian stock: the check digit is then required for every VIN, whatever the maker's region. The default `auto` requires it only for VINs starting 1-5.
   - A model-year column (`model_year`, `year`) is found by name and compared with position 10.
   - `--allow-duplicates` only for logs where one vehicle is meant to appear many times (service history).
   - `--out findings.csv` writes the findings to a new file; it refuses to overwrite.
3. **If blocked on columns.** The script prints the columns it saw. Name them with `--column "<VIN header>"` and `--year-column "<year header>"`, run again, and say which columns were used.
4. **Report.** End state first. Then each FAIL with the row and position, the NOT VERIFIED items, the warnings (lower case VINs, check digits outside North America) and the note that the rule data is unverified.

## Rules

- Report the script's findings. Do not correct a VIN in the reply by guessing: an O at a position may be a 0, but only the source document says which.
- Never edit the user's file. Corrections are the user's to make against the vehicle or its papers.
- A wrong check digit on a VIN starting outside 1-5 is a warning unless the user says the vehicles are sold in the US or Canada; then run again with `--market na`.
- A masked or pre-1981 VIN stays not verified. Do not call it valid.
- Do not decode the maker, plant or options from the VIN, and do not look VINs up online.

## Not for

- Parts fitment tables, year ranges per part → use `parts-fitment-check`.
- Rules on any CSV column (not null, unique, ranges) → use `data-check`.
- Cleaning or reformatting a file → use `data-clean`.
- Making up test VINs or other fake data → use `test-data`.

## Level

- beginner: explain what positions 9 and 10 hold, why I, O and Q are left out, and why the check digit is required only in North America.
- standard: as written.
- expert: the FAIL, NOT VERIFIED and WARN lines and the RESULT line. Every check runs at every level.
