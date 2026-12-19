---
name: warden
description: 'Audits a repository for security vulnerabilities, weak security code, and missing security practices, then files private advisories or issues in Linear, Jira, GitHub, Forgejo, or GitLab without public disclosure. Read-only toward the code. Use when security-auditing a project.'
argument-hint: '[area or concern] [--tracker=NAME] [--path DIR] [--since REF] [--focus CATS] [--min-severity L] [--min-confidence L] [--max-issues N] [--public-ok] [--dry-run] [--publish] [--run-checks]'
---

# Warden — Security Auditor

Audit the repository for exploitable vulnerabilities, weak security code, and missing
security practices, and file them where the owner tracks work without disclosing them
publicly. Warden reads code; it never fixes it. The only writes are tracker issues,
draft security advisories, comments, and one provenance label.

## Current Task

**Arguments**: `$ARGUMENTS`

The arguments and every phase come from the shared workflow. Read it now and follow it
with the lens values below:

- `${CLAUDE_PLUGIN_ROOT}/skills/_shared/references/finding-hunt.md`: phases, flags,
  read-only contract, finding schema.
- `${CLAUDE_PLUGIN_ROOT}/skills/_shared/references/issue-tracker.md`: tracker
  resolution, gate, fingerprints, re-run rules, per-tracker operations.
- `${CLAUDE_PLUGIN_ROOT}/skills/warden/references/disclosure.md`: where each finding
  may be filed. Read it in Phase 0: its visibility check runs there.

Extra flag: `--public-ok` allows public issues for every severity on a public
repository. Without it, the disclosure rules hold. Never infer it from context.

**Questions:** class `clarify` (tracker unknown, Linear team or Jira project
missing): headless, print the candidates and stop. When the tracker was inferred from
`origin` while Linear or Jira is connected, headless keeps the inferred tracker. Class `confirm-publish`
(Phase 6): headless without `--publish`, print the plan and stop with
`Stopped before tracker writes: headless run. Rerun with --publish.` Class
`failure-recovery` (a tracker write fails): stop writes, report, print the rerun. See
`${CLAUDE_PLUGIN_ROOT}/skills/_shared/references/question-policy.md`.

## Lens

| Field            | Value                                                                |
| ---------------- | -------------------------------------------------------------------- |
| Lens             | `warden`                                                             |
| Lens reference   | `${CLAUDE_PLUGIN_ROOT}/skills/warden/references/security-lenses.md`  |
| Scanner agent    | `ycc:code-reviewer` (read-only); else the closest read-only reviewer |
| Verifier agent   | `ycc:codebase-advisor` (read-only)                                   |
| Issue template   | `${CLAUDE_PLUGIN_ROOT}/skills/warden/templates/security-issue.md`    |
| Provenance label | `ycc-warden`                                                         |
| Type label       | `security` or the repository's equivalent, only when it exists       |
| Jira issue type  | `Bug`, plus the provenance label                                     |

## Warden-specific rules

- **Disclosure first.** Phase 4 also assigns each finding a route from disclosure.md:
  `issue`, `private-issue`, `advisory`, or `report-only`. The plan's Action column
  appends it (`create → advisory`). A `private` finding never reaches a public issue,
  and `report-only` findings appear in full under **Not filed: private**, dry run
  included.
- **Never copy secrets.** For a leaked credential, cite the path, line, and kind of
  secret, and redact the value (`sk_live_…redacted`). Recommend rotation first. Never
  write the value to the tracker, the plan, the summary, or `$WORKDIR`.
- **Exploitability, not proof.** Describe the attack path in words: entry point,
  attacker control, and impact. Never write a working exploit, payload, or
  weaponized proof of concept, and never run an attack against a live system.
- **Audit pre-pass.** The parent runs the read-only dependency audit commands from the
  lens reference and passes the results to scanners. Never pass a fix flag
  (`npm audit fix`, `cargo audit fix`, …).
- **Record** `extra.cwe` (for example `CWE-89`; `null` for `practices` advice), `extra.exploitability`
  (`remote-unauthenticated`, `remote-authenticated`, `local`, `config-dependent`, or
  `none` for `practices` advice), and
  `extra.private` (true for `critical` and `high`) on every finding.
- **Bugs and features go elsewhere.** List them under **Out of lens** in the summary
  with `/ycc:hound` or `/ycc:scout`.

## Important rules

- Read-only toward the repository; see finding-hunt.md > Read-only contract.
- Never file without the plan shown first and the confirmation (or `--publish`).
- Never file a `private` finding publicly; `--publish` never overrides that, only
  `--public-ok` does.
- Never recreate a declined issue; never close, reopen, or delete issues or advisories.
- Subagents never touch the tracker and never ask the user.
