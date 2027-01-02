---
name: compliance-gap-analysis
description: Use when a plan or a system is checked against ISO/IEC 27001, SOC 2 or French health-data hosting (HDS) before an audit or before building. Gap checklist, never a certification.
---

# compliance-gap-analysis

Business layer (`business/README.md`). Finds what would block an audit while it is still cheap to change.

**This is not an audit opinion and certifies nothing.** Only an accredited body or auditor does that.

## When
Before building something in the perimeter of a framework, or before an external audit.

## Steps

### 1. Fix the perimeter
Framework and edition, the systems and teams covered, the existing statement of applicability if any.

### 2. One line per control
For each control: the criterion (identifier only), the evidence found, the finding (major gap, minor gap,
observation, evidenced, not verifiable here) and the sample checked out of the whole population. Score
**design** (the control exists on paper and in code) apart from **operation** (records show it ran).

### 3. Framework anchors, to confirm against the official text
- **ISO/IEC 27001:2022**: management clauses 4 to 10, and 93 Annex A controls in four themes: A.5
  organisational, A.6 people, A.7 physical, A.8 technological. The output includes a draft statement of
  applicability.
- **SOC 2**: the AICPA Trust Services Criteria; security (the common criteria, CC series) always, availability,
  confidentiality, processing integrity and privacy when in scope. Type I reads design at a date, Type II
  operation over a period.
- **HDS**: French certification for hosting personal health data (Code de la santé publique, L.1111-8). Settle
  first whether you host or your provider does, then location and transfer requirements, and the contract
  clauses. Edition and requirement numbers: to confirm.

## Output / checkpoint
No pipeline checkpoint. It owes: the control lines, what needs an interview or a record, and what was not looked at.

## Guardrails
- A policy document is not proof the control is applied.
- Never write "compliant" or "certified".
- The standards are copyrighted: cite identifiers, never copy their text.
- A requirement you could not read is marked "to confirm".

## Origin
General knowledge of the three frameworks and of audit practice, written 2026-12-22 without reading the official
texts in this pass and without internal audit expertise. Status 🟡, never run.
