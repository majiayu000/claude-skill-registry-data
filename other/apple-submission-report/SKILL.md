---
name: apple-submission-report
description: >
  Write, finish, review, and package an Apple Security Bounty submission after
  the finding survives red-team: Apple-facing REPORT.md, portal reply copy, ZIP,
  Xcode App-Sandbox project, evidence-to-claim mapping, file audit, cadence,
  resubmission, PoC standards, cleanup, and pre-submission QA. Load for any
  submission-report task, even when the operator does not say package or ZIP.
phase: packaging
prerequisites: redteam_verdict, runtime_artifact, evidence_claim_map, appleworm_pass_provenance
chains_with: apple-red-team, apple-target-flags, appleworm-submission-lifecycle
gate_artifacts: package_lint, evidence_manifest, report_md, package_status
default_oracle: package-lint
validator_roles: package-checker, evidence-map-checker, portal-copy-checker
negative_policy_traps: missing-artifact, non-bijective-evidence, stale-package, over-5000-char-reply
---

# Apple Submission Report and Package

Prerequisite: the finding already has a Gate-0 runtime artifact and survived
**apple-red-team**. This skill covers report authoring, review, and packaging. If any claim depends on static
app/helper behavior, endpoint construction, Objective-C/Swift logic, Mach-O
offsets, or `.ips` root cause, the package must include the relevant runtime
proof note from `macos-re-proof-workflow`.

## Report Body

The full Apple-facing report lives at `apple/REPORT.md`. Do not generate
`comment.txt`; it is a legacy artifact and must not be used as a package
interface, lint input, portal-paste sidecar, or ZIP member.

`apple/REPORT.md` is Markdown, but keep it analyst-readable: lead with impact,
avoid tables, avoid hedging, and do not bury the boundary crossing in mechanism
details.

```text
[One-line max impact]

Platform: macOS [version] ([build]), [arch]
Component: [framework/daemon path]
Tested: [date], SIP enabled, no TCC permissions, stock configuration
[Target Flag: <captured commpage-user/kernel/tcc + evidence>]

## Worst-Case Impact
[2-4 sentences, <=200 words. Concrete attacker capability, strongest proven
first, boundary crossed, and how the attacker gets it. No "could allow" /
"may enable". Do not call a boundary-bypassing primitive "DoS".]

## Background
[1-2 short paragraphs: what the component does, what boundary it enforces, and
why a caller on the attacker's side normally cannot do this.]

## Root Cause
[2-3 paragraphs: exact missing/wrong check, code path, attacker-controlled
field, and why the operation crosses the boundary. Label proven versus inferred
claims explicitly.]

## Reproduction
1. [Exact steps on stock system.]
2. [...]

## Evidence Map
- `evidence/...`: [specific claim proven by this file]
- `poc/...`: [how to build/run]

## Remediation
[1-3 sentences. Specific gate, bound, or authorization check that closes the
root cause without weakening the claim.]
```

Only include the Target Flag line when `FLAG_CAPTURED` passed audit. If the flag
was not captured, not applicable, or still in progress, omit it entirely from
`apple/REPORT.md`; keep that state in internal tracking only.

Do not self-downgrade valid impact in Apple-facing text. If the package proves a
kernel panic, boundary bypass, data exposure, or state mutation, state that
capability directly and stop. Do not add defensive sentences such as "does not
prove code execution," "does not prove privilege escalation," or "only a DoS" to
`apple/REPORT.md` or `apple/EVIDENCE_MANIFEST.txt`; those invite triage on the
absence of a higher-tier chain. Keep unsupported stronger impact out of the
report instead. If a ceiling matters for internal severity calibration, record it
in `REDTEAM_CHECKLIST.txt`, `QA_STATUS.json`, or other internal package state,
not in the Apple-facing thesis.

Read the generated Apple-facing files as a human before packaging. A report that
technically passes lint but reads like token-compressed notes is still a QA
failure: every sentence in `REPORT.md`, `README.txt`, and
`EVIDENCE_MANIFEST.txt` must have a subject, verb, and concrete claim; every
Evidence Map bullet must describe what the file proves; no section may contain
fragment-only lines such as bare symbol names, path names, or unexplained
metadata. Compile or syntax-check packaged PoC source with the documented build
command before submit-ready.

## WebKit / Safari Version

For findings whose surface is `browser:WebContent`, `browser:*`, or whose
primitive is reproduced through Safari/WebKit, the report must state the exact
WebKit version / bundle version that reproduced the bug, not just the macOS
version. Apple triage often needs this to map the bug to a branch and rule out
already-fixed builds.

Record it in both `apple/REPORT.md` and the runtime evidence log(s):

```text
- **Platform:** macOS 26.6 (25G72), arm64e, WebKit 21624.4.5.11.5
- **Tested:** 2026-08-06, Safari 26.6 / WebKit 21624.4.5.11.5, SIP disabled, ...
```

Obtain the version from the running system, e.g.:

```bash
defaults read /System/Library/Frameworks/WebKit.framework/Resources/Info.plist CFBundleVersion
```

or from `Safari.app`/`WebKit.framework` version strings. Do not assume the
version from the OS marketing version alone.

## Impact And Tier

The report's job is to claim the highest tier that is actually proven. Red-team
removes over-claims; this step prevents under-claims.

- Lead with the strongest proven capability: boundary crossed, data exfiltrated,
  state mutated, root code execution, TCC bypass, or kernel reach.
- The one-line max impact and the package title must state a concrete attacker
  capability, not just the mechanism. "X performs no ownership check" is a root
  cause; "A sandboxed app can mutate Y state for arbitrary victims" is impact.
- State the tier explicitly when it helps Apple triage the impact.
- Frame worst-case ceilings only when the primitive supports them. Mark them as
  `inferred:` and keep the proven artifact separate.
- Do not self-downgrade to "info leak" or "DoS" when evidence proves a stronger
  primitive. Downgrade only when red-team proves the stronger tier unreachable.
- Do not self-downgrade by listing unproven stronger chains the package does
  not claim. A lower-tier but valid finding should read as a positive,
  current-build capability: "an unprivileged local user can panic the kernel,"
  not "this does not prove controlled write or code execution."

## Failed Flag/PAC Conversion

Do not discard a runtime-backed lead because the first Target Flag, PAC bypass,
PC-control, or code-execution conversion misses. A one-run or small-budget miss
is temporary unless `push-harder` hard-wall criteria are satisfied:

- exact primitive reached,
- exact flag/PAC/PC target attempted,
- fresh failed-conversion artifact captured,
- multiple materially different delivery or shaping attempts tried,
- root cause explains why this primitive cannot satisfy the target semantics
  without becoming a different bug.

For packaging, omit uncaptured flag/PAC status from `apple/REPORT.md`. If the
generic runtime artifact still proves a payout-worthy boundary impact after a
real hard wall, package that proven lower-tier impact rather than deleting the
lead.

Classify Target Flag state before submit-ready, even when it stays internal:

- `captured` only when a real capture passed the `apple-target-flags` validity
audit.
- `not_applicable` when the package does not reach a Target Flag category, such
as an availability-only kernel panic with no register control, arbitrary
read/write, code execution, or TCC database mutation.
- `not_captured` only when a Target Flag category applies and conversion was
attempted but failed or remains in progress.

For `not_applicable` and `not_captured`, keep the rationale in `QA_STATUS.json`,
`REDTEAM_CHECKLIST.txt`, or package lifecycle state. Do not paste
`target_flag=not_applicable`, `FLAG_NOT_CAPTURED`, or equivalent bookkeeping into
`apple/REPORT.md`.

## Required Package Shape

Submission packages have root metadata for APPLEWORM and one Apple upload subtree:

```text
<package>/
  PACKAGE_STATUS.json
  QA_STATUS.json or COMPLETENESS.txt
  REDTEAM_CHECKLIST.txt
  apple/
    REPORT.md
    README.txt
    EVIDENCE_MANIFEST.txt
    evidence/
    poc/
    xcode-poc/          # optional
```

The ZIP is built from `apple/` only, so archive root contains only Apple-facing
files such as `REPORT.md`, `README.txt`, `EVIDENCE_MANIFEST.txt`, `evidence/`,
`poc/`, and optional `xcode-poc/`. Root legacy payload files such as
`report.txt`, root `REPORT.md`, root `README.txt`, root `EVIDENCE_MANIFEST.txt`,
root `comment.txt`, root `evidence/`, and root `poc/` are blockers.

Before building the ZIP, scrub APPLEWORM-internal branding from the `apple/` subtree:
no "APPLEWORM" in `REPORT.md`, `README.txt`, `EVIDENCE_MANIFEST.txt`, PoC source, or
Info.plist; no `research.appleworm.*` / `com.appleworm.*` bundle identifiers in PoC source,
Xcode project, entitlements, or plist (use `com.example.*` or the reporter's own
neutral namespace). Captured runtime artifacts may retain historical bundle ids;
add a one-line note if they differ from the sanitized PoC.

Run:

```bash
appleworm-mem package-lint -dir <package-dir> -fix-zip-only
```

## SIP And QA Gate

The SIP posture a report states is the posture of the CAPTURE RUN that produced
the artifact, never the posture of the host that assembles the ZIP. The runtime
host packages with SIP off while `verify-vm` guests capture with SIP on, so
reading `csrutil status` on the packaging host writes "SIP DISABLED" onto a
report whose own evidence says `CHECK sip-enabled=PASS`, handing the triager the
TL;DR #2 rejection lever against a valid SIP-on capture. Derive the posture from
the typed markers in the packaged evidence (`CHECK sip-enabled=`, verify-vm
`sip_enabled`), record it in `QA_STATUS.json` as `capture_sip_mode` with
`sip_mode_source`, and disclose the packaging host separately. When the packaged
evidence declares nothing, state that the SIP state is recorded in the attached
runtime evidence; never assert a SIP-disabled test by default. Evidence that
disagrees with itself is `capture_sip_mode=conflicted` and blocks submit-ready
until resolved.

A package can be `submit-ready` only when it has passed `package-lint` and has
stock SIP-on evidence for the target version. The only exception is a finding
whose impact specifically requires SIP off; that exception must be explicit in
internal `QA_STATUS.json` and must never be hidden from the report.

If QA classifies a package as problematic, auto-resolve the status away from
`submit-ready`/`triage-ready` until the package is fixed and rerun. Do not keep
a stale ready status around a failing ZIP, missing PoC, missing SIP proof,
contradictory evidence, or non-bijective attachment set.

## Xcode Project For App Sandbox Reach

For any reach-from-App-Sandbox claim, strongly prefer an Xcode project that:

- builds a signed App-Sandbox macOS app with
  `com.apple.security.app-sandbox = true`,
- has no extra capability unless the bug requires it,
- runs end-to-end on launch or from a single documented command,
- writes captured evidence under the app container,
- bundles external inputs under `Contents/Resources/`,
- is generated by XcodeGen when practical,
- ships sandboxed run output and `codesign -d --entitlements -` proof.

A generated Xcode project alone is **not** sufficient evidence. The package must also show that the sandbox actually enforced — e.g., `sandbox_check ... denied=1`, a `DIRECT_READ ... DENIED` baseline, `EPERM`/`EACCES`/`You don’t have permission` from the direct path — or explicitly document that the reached service is in the real `/System/Library/Sandbox/Profiles/application.sb` allow-list. `sandbox-exec` with a permissive profile (including `(allow default)` or a custom `allow mach-lookup` grant) does not satisfy this requirement.

## Evidence Mapping

Every attached file must map to one specific claim. No file may contradict its
own claim. Auto-swept `work/` attachments are uncurated until their contents
match the surface's own tokens and their claim is recorded in
`apple/EVIDENCE_MANIFEST.txt` and `apple/REPORT.md`.

Prove the mapping both ways before upload:

```bash
grep -Eo '[a-zA-Z0-9_.-]+\.(c|m|swift|py|log|txt|mov|ips|plist)' apple/REPORT.md | sort -u > referenced.txt
unzip -Z1 submission.zip | grep -E '\.(c|m|swift|py|log|txt|mov|ips|plist)$' | sort -u > zipped.txt
diff referenced.txt zipped.txt
```

The diff must be empty or every intentional difference must be explained by the
manifest.

## PoC Standards

The PoC must compile with one documented command, run on stock SIP-on macOS, use
the default runtime, avoid root/TCC/special-entitlement preconditions unless the
bug specifically requires them, print observable evidence rather than narrative,
verify the side effect, and clean up changed state.

Cleanup examples:

- `security authorizationdb read X > backup.plist` then restore with
  `security authorizationdb write X < backup.plist`.
- Delete exact TCC rows by `service, client, client_type`.
- Snapshot and restore `scutil --dns` / `scutil --proxy` changes.
- Restore preference domains or delete exact keys.
- Unload and remove LaunchDaemon plists created by the PoC.

## Cadence And Resubmission

Use one submission per ticket. Do not submit more than five new reports per day.
Resubmit only when the new submission changes the impact tier; otherwise wait
for Apple's initial response and use follow-up evidence only when it answers
Apple's question or materially raises the tier.

A new ticket on the same component must have a clearly distinct title and proven
impact from any prior submission. Do not reuse names like "App-Sandbox escape via
X confused deputy" for a follow-up that actually demonstrates cross-app state
injection or another distinct primitive; the title must reflect the new impact
so Apple (and the internal ledger) can tell the two apart.

Before finalizing a title, grep `data/submitted_surfaces.json` and the prior
`project_apple_bounty` memory for the component name and any similar short-form
title. If a prior submission already used "App-Sandbox escape via
<Component> confused deputy", the next ticket must not use that phrase even as a
prefix; use a title that names the new primitive (e.g., "Cross-app StoreKit
state injection via ASOctaneSupportXPCService"). Reused titles cause Apple
analysts to treat the report as a duplicate and break internal deduplication.

## Post-Submit

Record the ticket ID, analyst responses, PoC environment, macOS build, SIP
state, entitlements, and submission time in `project_apple_bounty` memory. On
rejection, write the root cause into the anti-pattern record so APPLEWORM does not
repeat it.

## Pre-Submission Checklist

- [ ] `appleworm-mem package-lint -dir <package-dir>` passes.
- [ ] SIP-on QA proof exists, or an explicit SIP-off-only exception exists.
- [ ] `QA_STATUS.json` declares the package's claims structurally under `claims`
  (`target_flag`, `app_sandbox_reach`, `document_revisions_reach`, `protected_bytes_read`,
  `user_privesc`, `victim_proc`). `package-lint` prefers those typed fields over report
  prose and prints an advisory for any claim it had to infer from wording.
- [ ] Gate-0 runtime artifact proves a distinct victim or real boundary.
- [ ] EVERY `.ips`/`.crash`/`.panic` in the payload parses clean: `procName` is a distinct
  victim, not a binary this package's own PoC builds, and the fault address is not below
  `0x1000`. `package-lint` now checks this for every crash artifact regardless of filename
  (a harness crash at `0x3ca` shipped once because the check was filename-gated).
- [ ] `apple/REPORT.md` is full Apple-facing text; no `comment.txt` exists.
- [ ] ZIP was rebuilt from `apple/` only.
- [ ] ZIP filename denylist is clean.
- [ ] Evidence map is bijective or manifest explains intentional extras.
- [ ] PoC builds and verifies an observable side effect, not just a return code.
- [ ] Target Flag state is internal unless a captured/audited flag is cited.
- [ ] `QA_STATUS.json` uses `target_flag=not_applicable` rather than
  `not_captured` when the submitted impact is outside Target Flag categories.
- [ ] Apple-facing report/manifest do not self-downgrade by naming missing
  higher-tier chains; unsupported stronger impact is simply absent.
- [ ] Static RE claims have runtime proof notes where needed.
- [ ] Memory-safety claims include caller trace, disassembly, FAR analysis, and
  store/load classification as applicable.
- [ ] Public-API differentials show observable mutation.
- [ ] Red-team checklist survived all relevant rejection angles.
- [ ] Ticket is logged after submission.

## Apple-Facing ZIP Hygiene

The ZIP is evidence only. Legacy `comment.txt`, `APPLE_REPLY_DRAFT.txt`, reply
drafts, portal paste text, red-team notes/checklists, verification checklists,
internal audits, scratch plans, memory notes, TODOs, package-building scripts,
and "why this is ready" files stay local unless Apple explicitly asks for that
exact file.

Allowed ZIP classes are Apple-facing `REPORT.md`/`README.txt`, manifest, PoC
source/build inputs, runtime evidence logs, broker/system logs,
entitlements/environment proof, Gate-0 artifacts, and screen recordings only
when directly evidentiary.

Run before upload:

```bash
unzip -Z1 submission.zip | rg -i '(^|/)(APPLE_REPLY_DRAFT|comment|reply|red[-_ ]?team|checklist|audit|notes?|scratch|todo|plan|memory|internal|verdict|COMPLETENESS)([^/]*)(\.txt|\.md|\.log)?$' && { echo "INTERNAL FILE IN ZIP"; exit 1; } || true
```

## Lint-passing report rules (machine-checked — do not hand off to a human re-run)

The report, README, and manifest are gated by `appleworm-mem package-lint` and by the
Node `package-audit.mjs` that writes `COMPLETENESS.txt`. A report that needs a
human to "re-run an LLM on it" means these rules were skipped. Follow them while
writing, then prove it with the loop in "Finish" below — do not declare the
package done on a draft the linter has not accepted.

**Lead with the strongest PROVEN impact.** Order selectors/primitives by severity
of the *captured* side effect, not by which was easiest to run. If the only thing
you ran end-to-end is low-sensitivity (e.g. a keyboard-type write) but a
high-impact selector on the same interface is reachable, either prove the
high-impact one (snapshot/restore or a throwaway VM — see apple-red-team) or do
not headline impact you did not capture. Never open with the benign selector.

**Every Evidence Map bullet and every manifest claim is a complete sentence with a
recognized verb.** The readability gate parses one physical line at a time and
only accepts a line that contains a verb from this set (exact list it checks):
is/are/was/were/be/been/has/have/had/can/cannot/does/do/did, proves, shows,
demonstrates, triggers, reads, writes, returns, leaks, panics, mounts, opens,
runs, builds, attaches, contains, defines, installs, maps, captures, records,
validates, crosses, receives, uses, checks, rejects, allows, bypasses,
authorizes, loads, parses, copies, overflows, corrupts, calls, fails, crashes,
inspects, launches. Words like `sets`, `reaches`, `grants`, `executes`,
`forwards`, `refused`, `proven` are NOT recognized — rephrase ("writes",
"records that X writes", "shows", "allows"). Do not write a bullet as
"`evidence/x`: fragment"; write "The <noun> `evidence/x-full-name.txt` records
that …".

**Reference every evidence file by its FULL filename** (`evidence/04-loginwindow-no-auth-disasm-2026-10-23.txt`,
never bare `evidence/04`). The ref check resolves the exact name; a bare stem is
reported "referenced evidence missing". Every evidence file present must be cited
(bijective) or it is "unreferenced".

**Write OS file paths absolutely.** `/Library/Preferences/com.apple.keyboardtype.plist`,
`/etc/kcpassword`. A bare `name.plist` / `name.txt` / `name.log` token is read as
a package attachment and reported "referenced file missing"; an absolute path that
exists on the stock system passes. For a runtime output file the PoC creates
(e.g. the sandbox-container log), either drop the extension in Apple-facing prose
or keep it on a line that also says "runtime path" / "appears inside" / "writes
to", which the runtime-reference allow-list accepts.

**No internal/pipeline language in Apple-facing files.** No `Gate-0`/`Gate-4` (any
`Gate` + digit), `APPLEWORM`, `autonomous`, `red-team`, `auto-submit`, `agent must`,
`see COMPLETENESS.txt`, `fill every EDIT`. These are template markers the lint
rejects. Keep internal tiering/ceilings in `REDTEAM_CHECKLIST.txt` or
`QA_STATUS.json`, never in `REPORT.md`/`README.txt`/`EVIDENCE_MANIFEST.txt`.

**Label proven vs inferred** in Root Cause. A selector reachable "by the same
dispatch pattern" but not executed is additional exposed capability, not a proven
side effect — say so explicitly so red-team's theoretical-chain angle is already
answered.

**QA_STATUS.json impact must be an exact enum value** for submit-ready:
`victim-sensitive-data`, `memory-disclosure`, `security-state-change`, or
`authorization-bypass`. Do not append free text ("authorization-bypass; autologin
write") — it breaks the match. Put the detail in a separate note field.

### Finish (run this, do not skip)

1. `appleworm-mem package-lint -dir <D>` → iterate until it prints `package-lint: OK`.
2. `appleworm-mem package-lint -dir <D> -fix-zip-only` to rebuild the ZIP from the
   payload AFTER the last edit (so the ZIP matches `apple/`).
3. Regenerate `COMPLETENESS.txt` (overseer refresh, or
   `refreshPackageCompleteness(dir,null,{force:true})`) AFTER the ZIP, so it reads
   a consistent tree; confirm it says `TRIAGE-READY`.
4. Read `REPORT.md`, `README.txt`, `EVIDENCE_MANIFEST.txt` top to bottom as a
   human. Every sentence has a subject, a verb, and a concrete claim. If any line
   reads like token-compressed notes, rewrite it now — that is the exact failure
   that forces a human LLM re-run.

### Impact tier honesty and the one-line title (the failure this guard was written for)

The first line is ONE sentence, <= ~22 words: the single strongest PROVEN effect plus the
boundary crossed. No em-dash clause-stacking, no "no X, no Y, no Z" trailing lists, no second
independent clause. If you need three clauses you are padding a weak impact.

Classify against Apple's tiers and never exceed it (the deterministic guard
`packageOverclaimImpactIssues` enforces this against QA_STATUS, not prose):
- "sandbox escape" means the attacker's CODE runs OUTSIDE the sandbox. A confused deputy that
  makes a daemon perform a write/action is NOT a sandbox escape — call it a "confused-deputy
  privileged write" or "authorization bypass".
- "arbitrary read/write" means an attacker-chosen address/offset. A selector that writes one
  specific file with constrained content is not arbitrary write.
- "RCE" / "code execution" / "kernel R/W" / "PAC bypass" require the captured primitive, not an
  analogy; the guard rejects the term unless QA_STATUS records the matching claim (user_privesc,
  memory-disclosure/protected_bytes_read, or a captured Target Flag).
- A recoverable forced restart / logout / lock is DoS, not impact. Do not headline it or call it
  a "chain".
- State preconditions ("where autologin is enabled") IN the impact line, not buried.

If the finding is at its bug-class ceiling (an authorization/logic bug that structurally cannot
reach PAC/RW/RCE/escape/flag), set `impact_ceiling_reached` in APPLEWORM_PACKAGE.json so the pipeline
accepts it as a legitimate mid-tier finding instead of retackling forever — the honest alternative
to dressing it up as a higher tier.
