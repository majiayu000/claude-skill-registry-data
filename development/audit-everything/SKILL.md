---
name: audit-everything
description: Audit anything - run what can be run (two compilers and sanitizers, shellcheck, tests as shipped), scan secrets in the tree and in history, dependencies and licenses, a system against Cyber Essentials, public claims as a recruiter reads them; first pass is scripts/repo-audit, the report has findings only, ordered high, medium, low. Use for an audit, a review, a check of a repo or system, is this ready, przeglad, audyt, czy to jest gotowe.
metadata:
  priority: "2"
  tags: "#thirdparties #audit #review #security #quality #dev #domain-code"
  requires: "skill:code skill:languages ?cmd:shellcheck ?cmd:gcc|clang ?cmd:lynis cmd:bash cmd:grep"
  upstream: "DietrichGebert/ponytail@16352ac JuliusBrussee/caveman@81958ad"
---

# audit-everything

An audit is a report: findings only, no code changed, unless he asks for the fixes too.

## Always

- Run first, read second: `scripts/repo-audit [-n] DIR` gives the ten-minute findings in one call (secrets in the tree and
  in history, home paths, claims, missing licence and lock files, big files, and `languages/scripts/lang-check`). Read code
  only where it points.
- Every finding is `severity area path:line text`, ordered high, medium, low. High: a secret, a failing strict build, a
  leak of identity in history. Medium: no licence, no lock file, home paths. Low: a claim without a number, a big file.
- A finding I did not reproduce is marked "read, not run". A tool that is missing is reported as not run, never as clean
  (`languages (lang-check)` prints SKIP).
- Secrets found in history are not fixed by deleting the file: the key is rotated first, history is his decision
  (`rules (discipline)`).
- A finding in `tests/` or a fixture (a fake token on purpose) is checked by hand and listed as a false positive, not dropped.

<!-- digest -->

## Run it, don't only read it

| layer | what | tool |
|---|---|---|
| build | C and C++ with two compilers and ASan + UBSan, a TSan build when there are threads; Rust clippy; sh with shellcheck; Python tests with warnings as errors | `languages/scripts/lang-check`, then the project's own tests |
| secrets | key-like assignments, private key blocks, `AKIA`, `ghp_`, in files and in added lines of history | `repo-audit` |
| identity | a path under the home directory, the local login, his real name or e-mail in tracked files or commits | `repo-audit`, then `publish-anything` |
| deps | what is pulled in and why, pinned or not, lock file present, advisories (`cargo audit`, `npm audit`, `pip-audit` when installed), licences compatible with MIT | `repo-audit` for locks, the tools for advisories |
| system | failed units (`systemctl --failed`), repeated journal errors, open ports (`ss -tlnp`), users and sudoers, SSH config, pending updates, firewall, disk encryption, backups that restore; `lynis audit system` when installed | by hand, read-only |
| claims | README or comments that promise more than the code does ("production-ready" with a TSan failure), a 79k-line single-day commit dump, text that reads generated | `repo-audit`, then `unslop-anything` |

For client machines his Cyber Essentials checklist is the frame: firewalls, secure configuration, user access control,
malware protection, security update management. Each is one pass/fail line with the command that showed it.

## Worked example (2026-12-06, the public skills repo, `repo-audit -n .`)

Two high findings: a key-like string in `tests/secret-guard.bats:31` and a history hit in commit `e14be02`. Both were the
deliberately fake tokens of a test for the secret guard: checked by hand, listed as false positives with the reason. The
first run also printed three "no Cargo.lock" findings for test fixtures; the script now skips fixtures, because a finding
that is always ignored teaches the reader to ignore the report. That is the loop: a false positive is a bug of the audit
tool, fixed in the tool (`evolve`).

## When to stop

The audit is done when every layer in the table has either a result or a stated "not run: reason", every high finding has
a repro or "read, not run", and the report fits one screen of findings (a longer one gets grouped by area). Do not go
looking for medium findings in a layer that already has a high one: report the high first.

## Parts

- Method, findings order, report text, comments to paste into a PR: `code (review)`; a whole repo and the shortcut ledger: `code (ponytail)`.
- Tests of the script: `tests/run` (12 checks, throwaway git repos).
