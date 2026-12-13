---
name: badger-iso27001
description: BADGER ISO/IEC 27001 gap assessment. Maps a repository's controls and evidence to ISO/IEC 27001:2022 Annex A and writes compliance.md, giving each control a status (COVERED, PARTIAL, MISSING, NOT ASSESSABLE) with the file that proves it and what is missing. Use when the user asks for an ISO 27001 assessment, a compliance or GRC review of a repository, a gap analysis, or evidence for an audit. It never certifies a project.
argument-hint: "[folder to assess, default: the current project]"
---

# BADGER ISO/IEC 27001 gap assessment

Assess the folder given in `$ARGUMENTS`, or the current project if it is empty, against
ISO/IEC 27001:2022 Annex A. Work in one pass and write a single report, `compliance.md`, at the root
of the assessed folder.

## Rules

- **Read only.** Never run, build or install the assessed code. The only file you write is
  `compliance.md`.
- **Evidence or nothing.** A control is COVERED or PARTIAL only if you can cite a file (and a line
  when it helps) that shows it. Never infer a control from a folder name or a README promise alone.
- **Honest limits.** A repository cannot prove most organisational, people and physical controls
  (training, background checks, locked doors, signed contracts). Mark them NOT ASSESSABLE, never
  COVERED and never MISSING.
- **No certification.** Never write that the project is "compliant" or "certified". This is a gap
  assessment: only an accredited certification body can certify an organisation, and it certifies
  the organisation's ISMS, not a repository.
- **Never print a secret** found while reading: show its first 3 characters followed by `***`.

## Statuses

| Status | Meaning |
|---|---|
| COVERED | The repository has clear, working evidence for the control |
| PARTIAL | Some evidence, but a part of the control is not met (say which) |
| MISSING | The control applies to this repository and no evidence was found |
| NOT ASSESSABLE | The control cannot be proven or disproven from a repository |

## Steps

### 1. Map the project

List the files, skipping `.git`, `node_modules`, `venv`, `.venv`, `dist`, `build`, `vendor` and
binary files. Note what the project is (application, infrastructure, library), its CI workflows,
infrastructure as code (Terraform, Ansible, Kubernetes, Dockerfiles), its policies and its docs
(`SECURITY.md`, `README`, runbooks, `LICENSE`).

### 2. Reuse an existing security audit

If an `audit.md` from `/badger-audit` exists, read it: its findings are evidence for 8.8
(vulnerabilities), 8.28 (secure coding), 5.17 (authentication information) and 8.24 (cryptography).
An open CRITICAL or HIGH finding makes the matching control PARTIAL at best. Do not run the audit
again.

### 3. Assess each control

Go through every control of [controls.md](controls.md). For each one, look for the evidence it
lists, open the files you cite, and give it a status with the scale above.

### 4. Write `compliance.md`

Follow [template.md](template.md) exactly. Every assessed control has its status, its evidence
(`path:line`), what is missing, and one concrete next step.

### 5. Report in the chat

Keep it short:
- the counts by status,
- the MISSING controls in one line each, with the next step,
- that the full report is in `compliance.md`,
- that this is a gap assessment, not a certification.
