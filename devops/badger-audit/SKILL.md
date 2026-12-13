---
name: badger-audit
description: BADGER security audit. Reviews a whole codebase for exposed secrets, vulnerable dependencies, injection flaws and insecure configuration, then writes audit.md with every finding ranked by severity, with its file, line, impact and fix. Use when the user asks for a security audit, a security review of a repository, or to check a project for leaked credentials or vulnerable packages.
argument-hint: "[folder to audit, default: the current project]"
---

# BADGER security audit

Audit the folder given in `$ARGUMENTS`, or the current project if it is empty. Work in one pass and
write a single report, `audit.md`, at the root of the audited folder.

## Rules

- **Read only.** Never run, build or install the audited code. Never change its files: the only
  file you write is `audit.md`.
- **Never print a secret in full**, in the report or in the chat: show its first 3 characters
  followed by `***`.
- **Every finding is real.** Open the cited line and confirm it before reporting it. A test value,
  an example or a placeholder (`changeme`, `<token>`, `${VAR}`) is not a finding.
- **Exact location.** Each finding cites `path/to/file:line`, relative to the audited folder.
- **No false comfort.** Never write that the project is secure. Say what was checked and what was not.

## Steps

### 1. Map the project

List the files, skipping `.git`, `node_modules`, `venv`, `.venv`, `dist`, `build`, `vendor`,
`__pycache__` and binary files. Note the languages, frameworks, dependency manifests
(`requirements.txt`, `package.json`, `go.mod`, `pom.xml`…), and the infrastructure files
(`Dockerfile`, Kubernetes manifests, Terraform, CI workflows).

### 2. Run the scanners that are available

Check which of these are installed and run each one that is, read-only, on the audited folder:

| Tool | Command |
|---|---|
| Gitleaks | `gitleaks detect --source <folder> --no-banner --report-format json --report-path -` |
| Semgrep | `semgrep scan --config p/default --json --metrics=off <folder>` |
| Trivy | `trivy fs --scanners vuln,secret,misconfig --format json <folder>` |

A missing tool is not an error: note it for the "Coverage" section and continue. Treat scanner
results as leads: confirm each one in the code (rule above) before keeping it.

### 3. Review the code yourself

Go through every category of [checklist.md](checklist.md) and search the code for each pattern.
This step is required even when scanners ran: it finds what they miss and removes their false
positives.

### 4. Rank the findings

Give each confirmed finding a severity with the scale in [checklist.md](checklist.md). Merge
duplicates (the same flaw reported by two tools is one finding). Sort CRITICAL, HIGH, MEDIUM, LOW.

### 5. Write `audit.md`

Follow [template.md](template.md) exactly. Every finding has: title, severity, location, evidence
(the redacted line), why it matters, and a fix shown as a diff.

### 6. Report in the chat

Keep it short:
- the counts by severity,
- each CRITICAL and HIGH finding in one line, with its location,
- that the full report is in `audit.md`,
- if a secret was found: it must be **rotated**, because deleting the line leaves it in the Git history.
