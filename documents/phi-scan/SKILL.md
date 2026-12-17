---
name: phi-scan
description: Finds names, birth dates, record numbers, phones, emails, addresses and other HIPAA Safe Harbor identifiers in CSV, JSON and log files, by file, column or line, without printing values. Use when someone asks "is there any PHI in this export", "can I share these logs with the vendor", "check this dataset is de-identified" or before patient data leaves the team. Not for checking FHIR resources (use fhir-validate) or secrets in code (use secure).
license: MIT
metadata:
  pack: health
  version: 0.7.0
  needs: python3
---

# PHI scan

Produces, for a set of data files and logs, every place a Safe Harbor identifier appears (file, column or key, row or line, and the value's shape only), the files it could not read, and what it cannot find by pattern.

## Done when

- `scripts/phi_scan.py` ran on every file or folder the user means to share, and its RESULT line is reported as it printed it.
- Each finding is named with its file, column or line, the identifier type and the Safe Harbor item.
- Files the script could not read (.xlsx, .pdf, images, broken JSON, other encodings) are listed as not verified, not counted as clean.
- The reply says what the scan does not find: names inside free text, and item (R) other unique numbers.
- No full identifier value appears in the reply.

End in exactly one state: **pass** (no identifier found by these rules in every file read), **fail** (at least one finding), **not verified** (name the files that were not read; nothing found in the rest), or **blocked** (no path, nothing to scan, unreadable rules, or a report file name that already exists).

The rules are a copy of the HIPAA Privacy Rule Safe Harbor list, 45 CFR 164.514(b)(2), kept in `references/identifiers.json` and not yet checked against the primary source (each entry says `verified: false`). A pass means no identifier matched these patterns. It is not a de-identification certificate and not legal advice; a privacy officer or other qualified person signs off before data is shared.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The files | paths to .csv, .tsv, .json, .jsonl, .log or .txt files, or a folder of them | ask which files are being shared; end as blocked |

A spreadsheet or PDF is not read: export the sheet to CSV first, or run `sheet-audit` first if it is installed for formula problems. The scan reports such files as not verified.

## Steps

The script is `scripts/phi_scan.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/phi_scan.py"`.

1. **Check needs.** Find the files or folder the user plans to share. Do not open the data and read rows into the reply.
2. **Run the scan.**
   ```
   python3 scripts/phi_scan.py <file or folder> [more paths] [--as-of YYYY-MM-DD] [--report findings.json]
   ```
   - `--as-of` sets the date for the age-over-89 check on birth years.
   - `--report` writes the findings (shapes only) to a new JSON file; it refuses an existing name.
   - `--rules` takes the user's own copy of the rules file, for example with more column names from their system.
3. **If a column is a false hit.** Ask the user. Only when they confirm (for example `run_date` is not a date of a person), run again with `--allow-column run_date`. Say which columns were allowed; the script lists them.
4. **Report.** End state first. Then each FAIL with file, column or line and identifier type, the NOT VERIFIED files, the WARN lines for free-text columns, and the limits line the script prints.

## Rules

- Report what the script printed. Do not quote identifier values from the files, even to explain a finding; the shape (`9999-99-99`) is enough.
- Never edit, mask or delete the user's files. Removing or generalising identifiers is the user's job, in their own tool, and the scan is run again after.
- A column is allowed only on the user's word, never on a guess that it "looks synthetic".
- A free-text column with a WARN line is not clean: tell the user that names inside it were not checked.
- Dates: a year alone passes; a full date does not, whatever the column. Log timestamps pass unless labelled as a birth, admission, discharge or death date.

## Not for

- FHIR resources, required fields and references → use `fhir-validate`.
- HL7 v2 message structure → use `hl7-check`.
- Whether ICD-10, SNOMED CT or LOINC codes exist → use `code-set-check`.
- API keys and passwords in code → use `secure`; unset environment variables → use `env-check`.
- Rules such as not null or unique on any CSV → use `data-check`.
- Expert Determination, consent or legal review of a data-sharing agreement.

## Level

- beginner: explain the 18 Safe Harbor items in one line each, and why a full date or a 5-digit ZIP counts.
- standard: as written.
- expert: the FAIL, NOT VERIFIED and WARN lines and the RESULT line. Every check runs at every level.
