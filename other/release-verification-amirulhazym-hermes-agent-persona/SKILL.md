---
name: release-verification
description: Use when reporting any release/deploy/publish completion.
version: 1.0.0
author: Hermes Agent
license: MIT
---

# Release Verification

## When to Use

Load this skill before writing the final report of any task that commits,
merges, publishes, deploys, restarts, or otherwise ships code — including
protected-main PR flows, cron/script deployments, and config activations.

A merged commit is not a deployment, and a deployment is not proof the live
process loaded it. Report release work as five independent statuses, each
PASS/FAIL with its own evidence — never collapse them into one DONE.

## The Five States

1. **SOURCE IMPLEMENTATION** — exact files/bytes exist in the candidate or
   commit. Prove with `git show <sha> --name-status` (and patch file list for
   overlay architectures).
2. **MERGED TO ORIGIN/MAIN** — fresh `git ls-remote` agrees with local HEAD,
   0 ahead/behind, no stale publication branches or open PRs.
3. **LIVE DEPLOYED** — byte parity between committed source and live on-disk
   files. Prove with per-file `sha256sum` on both sides. Git state proves
   nothing about disk.
4. **LIVE PROCESS RUNNING IT** — the active process started after deployment
   and its loaded code contains the change. Prove with process start time plus
   live code markers. A pre-deploy PID is FAIL, not "probably reloaded".
5. **E2E OPERATIONALLY VERIFIED** — the user-visible behavior exercised
   against the live system. A controlled test is CONTROLLED-PROVEN, never
   NATURAL-PROVEN.

## Rules

- Any status line saying DONE/COMPLETE while any of the five is FAIL is the
  same failure class as presenting unverified data as fact.
- Each state change (amend, rebase, redeploy, restart) invalidates downstream
  evidence only — re-verify from the point of change, but never silently reuse
  a pre-change PASS for a post-change state.
- Provenance/hash manifests must be refreshed after any source byte change
  before validation; a stale hash row fails closed and must be updated and
  re-validated, not waived.
- See `references/release-status-template.md` for the copy-paste report shape.

## Gate integrity — a PASS must be provable (2026-11-16)

A green gate line is a claim, and a claim needs the scope it actually scanned. Before quoting any
`PASS`, establish that the gate consumed your change:

- **Ask what range the tool diffed.** `scripts/guard/pii-review.py` shells out to its own
  `git diff`, so piping your changes into it inspects nothing. With nothing committed,
  `--diff origin/main..HEAD` is an empty range and prints `PII-REVIEW PASS` — a vacuous pass. For
  staged work the correct invocation is `--diff=--cached` (with `=`; argparse treats a bare
  `--cached` as its own flag).
- **Hash manifests need a commit.** `manifest_recompute.py` hashes blobs with `git show <sha>:<path>`,
  so it cannot run on staged-only work. Sequence: commit → recompute → commit the manifest update →
  `manifest-validate` → push. Only rows *listed* in the manifest are pinned — check which of your
  changed paths are listed before assuming manifest work is required.
- **Attribute pre-existing failures.** A `--tree` or full-repo gate can fail on files you never touched.
  Name those paths and label them pre-existing; never let them blur into "my change is clean", and never
  let them block the receipt.
- **Staged-but-uncommitted is a legitimate terminal state** at a human approval gate. Prove it with
  `git log -1 --oneline` (unchanged), `git rev-list --left-right --count origin/main...HEAD` = `0 0`, and
  the staged path count — rather than implying a commit exists.
- **Exercise the real entry point.** If the change sits on a cron/daemon path, run the wrapper the
  scheduler calls (not just the module): silence is the pass signal when stdout-is-the-message, and any
  diagnostic `print()` you added must appear in the wrapper log, not in the delivered message.
- **A green CI check-run is not evidence your tests ran.** Read `.github/workflows/ci.yml` first. On
  PR #63 both checks reported `completed/success` in ~6 s because the `test` job runs med-chain
  `unittest`, `py_compile` and `bash -n` only — the 156 huawei/guard tests and the 258-test contract
  suite were *local* evidence. Report two separate lines: check-run name + `conclusion` at the exact
  SHA, and the local suite counts. A suspiciously fast green is a coverage question, not a relief.
- **Verify branch deletion with `ls-remote`, not the HTTP status.** `DELETE /git/refs/heads/<branch>`
  returns `204` with an empty body (parsing it as JSON throws), so a failed deletion and a successful
  one look identical from the client side. Prove it with `git ls-remote --heads origin` no longer
  listing the ref.
- **Foreign leftovers stay and get named.** Pre-existing remote branches you did not create
  (`feat/*`, `nightly/publication-*`) are out of cleanup scope; list them and offer a prune instead of
  deleting them to make the receipt look tidy.

Exact command forms and the vacuous-PASS case: `references/quality-gate-mechanics.md`.

## Approval-SHA integrity (2026-11-28)

A release approval names one immutable commit. Anything that rewrites that commit
invalidates the approval, so the sequence is: finish the gates → amend if a gate
rewrote a tracked artifact → revalidate → *then* quote the SHA.

- **Manifest refresh is a code change.** `manifest_recompute.py` printing
  `status=REFRESHED refreshed=2` means the manifest file changed; amend it into
  the candidate before validating. Observed failure: candidate `a6b0670` failed
  with `row 21 hash mismatch for source=README.md`, then `61bdbf0` (post-amend)
  passed 695/695. A SHA quoted before that amend would have been meaningless.
- **Re-run the suites after any amend.** Contract suite (~2 min) plus the
  affected module tests belong to the final SHA, not the earlier one.
- **"Go ahead and merge" is not a release approval.** The repository
  constitution still wants the literal `APPROVE RELEASE <full-sha>`. Ask for it
  in one line rather than treating a blanket instruction as authorization.
- **Mobile line-wraps split SHAs.** `d702244db084c632 eaa623b81f4979660352c3e0`
  is the same token with a space; concatenate only after confirming the joined
  string is 40 hex chars and equals the requested SHA. A genuinely different
  token is never "repaired".
- **Skill/plugin edits are inert until the gateway restarts.** On-disk parity
  proves state 3 only. Say so in the receipt, and do not restart the gateway
  from inside the working session.

## Scope check before echoing "N files"

When the owner says "commit the N modified files", list them first and compare
against where the work actually lives. The SSOT repo tracks only a subset of the
live tree (2026-11-28: 493 tracked skill files vs 203 live `SKILL.md`), so live
skill upgrades under untracked directories produce a clean `git status` that
silently omits them. Report the gap (paths + count) and offer a separate capture
commit; never let a 4-file receipt imply the whole evening's work was captured.
