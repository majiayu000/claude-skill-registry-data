---
name: appleworm-submission-lifecycle
description: >
  Manage, update, and archive Apple Security Bounty submissions inside the M2
  APPLEWORM staging checkout (`<runtime-root>`). Covers package
  status transitions, lint/zip refresh, portal-reply handling, archiving,
  research-intel state updates, and the local↔M2 sync/commit/push workflow.
---

# APPLEWORM Submission Lifecycle on M2

Use this skill when the user asks to update a submission status, archive a
submission, record a portal reply, rebuild a ZIP, or mark a finding as
sent/dead/duplicate on the M2 staging host.

## Scope and Host

- The live APPLEWORM hunter/overseer runs on the M2 at
  `<runtime-root>` (see `AGENTS.md`).
- Submission packages live at `submissions/<id>-<short-title>/`.
- Apple-facing payload is under `submissions/<id>/apple/`.
- `PACKAGE_STATUS.json` is the single source of truth for a package's internal
  APPLEWORM status.
- Research-intel cue status lives in `data/intel/apple_research_state.json`
  (gitignored; synced via rsync, not committed).
- Research-intel manifest lives in `data/intel/apple_research_intel.json`
  (tracked; commit/push changes).

## Status Values

`appleworm-mem package-status` accepts:

- `draft` — work in progress, not ready for review.
- `triage-ready` — package assembled, awaiting red-team/operator review.
- `submit-ready` — lint passes, SIP-on proof exists, ready to upload.
- `gated-review` — blocked on a specific gate (target-flag, sip-on-proof, etc.).
- `hold` — paused, needs curated repackage or external input.
- `sent` — uploaded to Apple Product Security portal; record ticket ID in note.
- `follow-up-evidence` — Apple replied; new evidence being added.
- `addendum-ready` — follow-up evidence packaged, ready to attach/reply.
- `suppressed` — duplicate, out-of-scope, or non-viable; keep evidence.
- `not-ready` — lint or QA auto-resolved to a non-ready state.

## Read Current Status

```bash
ssh user@<m2-ip>
cd <runtime-root>
./bin/appleworm-mem package-status -dir submissions/<id>-<title>
```

## Change Status

```bash
./bin/appleworm-mem package-status -dir submissions/<id>-<title> \
  -status hold \
  -note "Upstream parser validates NSEC3 fields; see RUNTIME_EVIDENCE.md" \
  -reason operator-set \
  -owner operator
```

For `submit-ready`, the tool auto-runs `package-lint` and downgrades the status
if QA finds blockers.

## Refresh the ZIP

After editing `apple/REPORT.md`, evidence, or PoC:

```bash
./bin/appleworm-mem package-lint -dir submissions/<id>-<title> -fix-zip-only
```

For safe mechanical fixes plus ZIP refresh:

```bash
./bin/appleworm-mem package-lint -dir submissions/<id>-<title> -fix
```

Always re-run lint before marking `submit-ready`:

```bash
./bin/appleworm-mem package-lint -dir submissions/<id>-<title>
```

## Mark as Sent

After Apple Product Security portal upload:

```bash
./bin/appleworm-mem package-status -dir submissions/<id>-<title> \
  -status sent \
  -note "Apple ticket ID: <ID>" \
  -reason operator-set
```

Also record the submission in `data/intel/apple_research_state.json` and
`data/intel/apple_research_intel.json` so APPLEWORM stops re-queuing the lead:

```bash
./bin/appleworm-mem research-intel mark \
  -id <cue-id> \
  -status submitted \
  -evidence "Portal ticket <ID>; package submissions/<id>-<title>"
```

If there is no existing cue for the finding, add it to
`data/intel/apple_research_intel.json` first, then mark it `submitted`.

## Mark as Dead / Duplicate / Not Viable

```bash
./bin/appleworm-mem research-intel mark \
  -id <cue-id> \
  -status dead \
  -evidence "Reason and evidence path"
```

Then move or archive the package directory if it exists:

```bash
mkdir -p archive/<surface-type>
mv submissions/<id>-<title> archive/<surface-type>/
```

Update `data/intel/apple_research_state.json` with the dead reason. This file is
gitignored, so it must be preserved via local↔M2 rsync.

## Portal Replies

Apple portal replies have a 5000-character limit. Draft the reply in local
scratch, then paste a concise version into the portal. Attach technical detail,
logs, and refreshed PoC ZIPs instead of pasting them inline.

After a reply or new evidence:

1. Save the reply text to the package archive area (outside `apple/`).
2. Update `PACKAGE_STATUS.json` to `follow-up-evidence` or `addendum-ready`.
3. If attaching a new ZIP, rebuild it with `package-lint -fix-zip-only`.
4. Leave a copy of the finalized ZIP in `~/Downloads/` on the **local/current
   machine** (not M2) for portal attachment.

## Archive Workflow

When a submission is rejected, duplicated, or retired:

1. Set research-intel cue status to `dead` or `submitted` as appropriate.
2. Move package to `archive/<category>/`.
3. Write a one-line anti-pattern note if the rejection teaches a structural
   lesson (e.g., "static-only NSEC3 lead invalidated by upstream parser").
4. Do **not** delete runtime evidence or the original PoC; archive them.

## Local ↔ M2 Sync

After changing tracked files (manifest, project memory, reports):

```bash
rsync -avz --no-perms \
  <local-research-root>/apple/appleworm/appleworm/data/intel/apple_research_intel.json \
  user@<m2-ip>:<runtime-root>/data/intel/

rsync -avz --no-perms \
  <local-research-root>/apple/appleworm/appleworm/data/intel/apple_research_state.json \
  user@<m2-ip>:<runtime-root>/data/intel/

rsync -avz --no-perms \
  <local-research-root>/apple/memory-snapshot/project_*.md \
  user@<m2-ip>:<runtime-root>/memory-snapshot/
```

Then on M2:

```bash
ssh user@<m2-ip>
cd <runtime-root>
git add data/intel/apple_research_intel.json memory-snapshot/project_*.md
git commit -m "appleworm: <short reason>"
git pull --rebase && git push
```

## Files That Must Never Enter the Apple ZIP

Internal-only files stay outside `apple/`:

- red-team notes / checklists
- portal reply drafts
- `PACKAGE_STATUS.json`, `QA_STATUS.json`, `COMPLETENESS.txt`
- scratch plans, TODOs, memory notes
- internal verdicts or APPLEWORM branding

Run the denylist check before upload:

```bash
unzip -Z1 submissions/<id>-<title>/apple.zip | \
  rg -i '(^|/)(APPLE_REPLY_DRAFT|comment|reply|red[-_ ]?team|checklist|audit|notes?|scratch|todo|plan|memory|internal|verdict|COMPLETENESS)([^/]*)(\.txt|\.md|\.log)?$' && \
  { echo "INTERNAL FILE IN ZIP"; exit 1; } || true
```

## Common Mistakes

- Editing `PACKAGE_STATUS.json` by hand when `appleworm-mem package-status` exists.
- Forgetting to sync `apple_research_state.json` (gitignored) to M2 after a mark.
- Marking a lead `submitted` without recording the Apple ticket ID in the note.
- Leaving stale `submit-ready` on a package after lint starts failing.
- Pushing internal files inside `apple.zip`.
