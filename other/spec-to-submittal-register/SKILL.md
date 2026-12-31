---
name: spec-to-submittal-register
description: Read a construction specification (project manual, spec sections) and build the submittal register — every submittal each section requires, with type, responsible party, approval route, lead time and the date it must be submitted to protect the programme — as a CSV or spreadsheet. Use when a contractor or project engineer needs a submittal log, submittal register, submittal schedule or procurement log from the specs, or asks "what submittals does this spec require?".
license: CC BY 4.0
section: Quality, documents and closeout
tags: submittals, specification, procurement
updated: 2026-12-07
source: original (construction-agent-skills)
---

# Specification to submittal register

You need the submittal register built from the specification, with every required submittal and the date
it must go in to protect the programme. A missed submittal is found when the inspector asks for it, or
when the material is late.

## Inputs to collect

Ask for anything below that the user has not already given, in one message, and work with partial
answers where you can.

- **The specification** — The sections or the whole project manual (PDF or text), and its numbering
  system (MasterFormat, NBS, Uniclass, or the project's own).
- **The programme** — Installation dates by trade or package, to work back from.
- **Review periods** — The contract's review period for submittals, and the usual resubmission allowance.
- **Lead times** — Known fabrication and delivery lead times, if any.
- **Packages** — Which subcontractor holds each section.
- **The register format** — The company's or the software's columns (Procore, ACC, a spreadsheet).

## Instructions

1. Work through each section's submittal clause (typically in Part 1). Extract every required submittal as
   its own row: product data, shop drawings, samples, mock-ups, calculations, test reports, certificates,
   warranties, O&M data, qualifications. Also pick up requirements that appear elsewhere in the section,
   such as "submit a sample panel" in Part 3.
2. For each row record: section number and title, the clause reference, the submittal description, the
   type, action or information only, the responsible party, and whether it is needed before
   fabrication, before installation or at closeout.
3. Where the user gives programme dates, lead times and review periods, work back: date needed on site −
   lead time − review period − one resubmission allowance = date to submit. Show the calculation.
   Leave the date blank where an input is missing.
4. Give the register in the user's format, or as CSV, with one row per submittal.
5. List the sections with no submittal clause, or where the text was not readable, so nothing is assumed
   complete.
6. If the document is long, work section by section and report progress; do not summarise sections you
   did not read.

## What good output looks like

- Every submittal has its clause reference, so the requirement can be checked.
- Dates are worked back from the programme, which is what makes the register a procurement tool.
- Gaps — unreadable or missing sections — are listed rather than silently skipped.

## Follow-ups

- "Sort the register by the date to submit and show the next six weeks."
- "Split the register by subcontractor and draft the email to each."
- "Which submittals are on the critical path for long-lead items?"

## Worked example

[examples/two-sections-register.md](examples/two-sections-register.md) — the register rows for two
specification sections.

## Guardrails

The specification governs. Every row is checked against the section by the person responsible for the
register, and review periods and procedures come from the contract. The register is a planning tool, not
an interpretation of what the specification requires.

---

*Part of the construction agent skills library — CC BY 4.0. Verify anything that leaves your
company: a named person owns every output.*
