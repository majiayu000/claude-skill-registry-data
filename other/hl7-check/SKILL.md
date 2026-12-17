---
name: hl7-check
description: Checks HL7 v2 messages (.hl7 files, ADT, ORU, ORM feeds) for a readable MSH header, segments in the order the message type allows, required fields filled and timestamps in HL7 format. Use when someone asks "is this HL7 message valid", "why does the interface engine reject this ADT", "check these lab result messages", or before a feed goes to a partner. Not for FHIR JSON (use fhir-validate), finding patient identifiers before sharing (use phi-scan) or checking ICD-10 or LOINC codes (use code-set-check).
license: MIT
metadata:
  pack: health
  version: 0.7.0
  needs: python3
---

# HL7 check

Produces, for a file or folder of HL7 v2 messages, every message whose header does not parse, whose segments are missing or out of order for its type, whose required fields are empty, or whose timestamps are not in HL7 format.

## Done when

- `scripts/hl7_check.py` ran on every file the user gave, and its RESULT line is reported as it printed it.
- Each failure is named with its file, message number, MSH-10 control id and the segment or field (for example `PID-3`, `OBX-14 in OBX[1]`).
- Message types with no structure in the table are listed as not verified, not counted as fine.
- The reply says which rule set was used: a small simplified subset of HL7 v2.5.1 in `references/`, unverified, or the user's own `--structures` and `--fields` files.

End in exactly one state: **pass** (every message parses, its order fits, required fields are filled, timestamps read), **fail** (a parse, order, required-field or timestamp problem), **not verified** (name the message types with no structure), or **blocked** (no path, no MSH anywhere, an unreadable structures or fields file).

This checks message structure against the stated tables only. It does not judge clinical content, conformance to a partner's full profile, or compliance with any law. It is not clinical, legal or compliance advice; a qualified interface analyst signs off.

## Needs

| Need | Check | If missing |
|---|---|---|
| python3 | `python3 --version` | end as blocked |
| The messages | a .hl7, .txt, .msg or .er7 file, or a folder of them | ask for an export from the interface engine; end as blocked |
| The partner's spec (optional) | a structures or fields file in the format of `references/` | without it the built-in subset is used; say so |

## Steps

The script is `scripts/hl7_check.py` in this skill's folder. In Claude Code that is `"${CLAUDE_SKILL_DIR}/scripts/hl7_check.py"`.

1. **Check needs.** Find the message file or folder. Do not paste message contents into the reply: they hold patient data.
2. **Run the check.**
   ```
   python3 scripts/hl7_check.py <file.hl7 | folder> [--structures my-structures.json] [--fields my-fields.json]
   ```
   - `references/message-structures.json` covers ADT^A01/A04/A08, ORU^R01, ORM^O01, SIU^S12 and ACK, cut down from v2.5.1. Notation: `SEG` required, `[x]` optional, `{x}` one or more.
   - `references/fields.json` lists the required fields and the timestamp fields. Both files are marked unverified.
   - If the user has the partner's specification, write its structures into a new JSON file and pass it with `--structures`; never edit the files in `references/` for one feed.
3. **If not verified.** A type such as MFN^M02 has no structure. Ask for the structure from the specification, add it with `--structures`, and run again. Do not guess an order.
4. **Report.** End state first. Then each FAIL grouped by message, the NOT VERIFIED items, and warnings (Z-segments, duplicate control ids, an MSH-12 version other than the table's).

## Rules

- Report the script's findings. Do not re-read segments by eye and add findings of your own.
- Never edit or "fix" the messages. Corrections belong in the sending system or the interface engine.
- Values outside MSH are printed only as shapes (`99/99/9999`). Keep it that way in the reply: no names, record numbers or dates of birth.
- A Z-segment is site-specific; it is a warning, not a failure, unless the user's spec says otherwise.
- A different MSH-12 version is a warning: say the table may not fit that version.

## Not for

- FHIR R4 JSON resources or bundles → use `fhir-validate`.
- Finding names, record numbers or other identifiers before data is shared → use `phi-scan`.
- Whether ICD-10, SNOMED CT or LOINC codes inside OBX or DG1 exist → use `code-set-check`.
- Plain rules on a CSV export of messages → use `data-check`.

## Level

- beginner: explain what MSH, PID, PV1, OBR and OBX are, and what a segment order means to the receiving system.
- standard: as written.
- expert: the FAIL and NOT VERIFIED lines and the RESULT line. Every check runs at every level.
