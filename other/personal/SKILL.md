---
name: personal
description: "Use when staff, roles or leave requests are involved."
version: 1.0.0
author: OpenAmer Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  openamer:
    tags: [hr, employees, leave, roster, company, approvals]
    related_skills: [company-os, secretariat, buchhaltung]
prerequisites:
  commands: [python]
---

# personal

## overview

Department pack #4 on the `company-os` spine: it puts a **person** behind a spine
role (the gate checks roles, this pack says who holds one), keeps a roster, and
files leave requests as approval-gated tasks. Nothing about pay, health or
performance is stored here.

## when to use

- "Wer arbeitet hier", "Urlaubsantrag", "Mitarbeiter anlegen", "Roster".
- A spine role must map to a named human before a leave request is filed.
- Not for: payroll, contracts, sick notes, applicant tracking, any special
  category data (GDPR art. 9) - keep those out of this file.

## setup

A company workspace from the spine with the roles already defined.

## installation

```bash
P=skills/productivity/personal/scripts/personal.py
python $P hire ./firma Anna buchhaltung
python $P roster ./firma
python $P leave ./firma Anna 2027-01-04 2027-01-08
```

## usage

- `hire <name> <role>` writes `employees.json`; an unknown spine role refuses
  with exit 2 so a person cannot hold a role the gate does not know.
- `roster` prints name plus role and the employee count.
- `leave <name> <from> <to>` creates `URLAUB-<name>-<from>` with `--approval`,
  `due = from`, `to` and `days` on the task, and refuses an overlap with an
  existing request of the same person (exit 7).
- Approval happens on the spine: `company.py approve ./firma URLAUB-Anna-... chef`.

## verification

- `hire` with a role that was never added -> exit 2.
- A leave task is `pending_approval`; the same role that filed it cannot approve
  it (exit 3), another role can.
- A second request touching the same days -> exit 7 `overlap with ...`.
- `company.py audit ./firma` -> `chain OK`.

## pitfalls

- The employee name is the identity key and part of the task id - renaming a
  person creates a new key, it does not rename the old one.
- Overlap is checked on the task id prefix, so do not invent `URLAUB-*` ids by hand.
- Days are calendar days inclusive (Mon-Fri and public holidays are not modelled).
- This pack stores no leave balance; `days` is the request length only.

## troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `unknown employee` | never hired | `personal.py hire ./firma <name> <role>` |
| `unknown role ... on the spine first` | role missing | `company.py role ./firma <role> <limit>` |
| `overlap with URLAUB-...` | request already covers those days | pick other days or approve/drop the old one |
| `from is after to` | swapped dates | swap them |

## Exit criteria

Every person in the roster holds an existing spine role; each leave request is a
`URLAUB-*` task that is either approved by a different role or visibly
`pending_approval`; `audit` prints `chain OK`.
