---
name: review-behavior
description: |
  Review a change for behavioral regressions, compatibility and release readiness.
  Trace intended outcomes through callers, state changes, retries and recovery.
---
<!-- codex: tool-name mapping applied. See the kk Codex bootstrap instructions -->

# Behavior review

Assess whether the selected change delivers its intended outcomes and preserves
existing contracts. Give one behavior verdict. Separate that verdict from any
conditions for deployment, migration or activation.

## Invocation

Choose one workflow before preparation. Consume `--isolated` only as a
separate argument before any `--` separator. Forward the remaining arguments
unchanged. In either mode honor supplied files and revisions before using
local defaults.

- With the flag or an explicit request for isolation, follow only
  [isolated behavior review](review-isolated.md). Example
  `$kk:review-behavior --isolated HEAD~3..HEAD`.
- Otherwise follow the [standard workflow](#workflow) in session
  without PAL or sub-agents. Example `$kk:review-behavior HEAD~3..HEAD`.

Review alone does not authorize edits. In both modes remove sensitive values
from reports and index inputs, including quotes and diagnostics. Mark omissions
and explain their effect on coverage.

## Workflow

**Mandatory order — instructions before investigation.** Follow this standard workflow
strictly. Load all instructions and resolved guidance before investigation,
knowledge searches, findings, edits or tests. After basic instructions load,
the sole early content access is for a declared routing predicate. Log the
predicate and path, inspect at most about 16 KiB per candidate file and load
uncertain conditionals conservatively. Defer analysis and full diffs.

1. Read the [standard procedure](shared-diff-review-process.md),
   [behavior method](functional-review.md), [task scope](shared-review-scope-protocol.md),
   [change context](shared-change-context.md), [knowledge protocol](shared-capy-knowledge-protocol.md)
   and [profile detection](shared-profile-detection.md) directly. Read every
   Known profile’s detection rule.
2. Select paths and revisions from metadata. Resolve profiles using the
   **`review-behavior`** phase only. Read applicable indexes and selected
   instructions directly. Keep a matched profile with zero checklists when
   its phase is absent. Never substitute a quality checklist or packet.
3. Complete the loading checkpoint. Use the standard procedure’s
   **Investigate the selected change** section as the sole investigation
   entry. Apply the behavior method even without a specification or profile
   guidance. Trace changed paths through unchanged consumers.
4. Apply selected guidance, verify findings, rate impact and index systemic
   issues. Report the evidence and verdict, close the review and verify outputs
   as directed by the standard procedure.

## Required Outputs

- [ ] Report intent and its authority, reviewed scope and revisions, scenarios,
      observed outcomes, unchanged consumers and evidence limits.
- [ ] Give the behavior verdict and applicable compatibility conclusions with
      named baselines, missing evidence and prerequisites. Withhold the
      verdict if no reviewer could establish relevant coverage.
- [ ] In isolated mode disclose the backend decision, reviewer outcomes,
      parent checks and any limits on independence or receipt.
- [ ] Index systemic P0/P1 patterns as `kk:review-findings` or note when none qualify.
- [ ] Address supported next steps or close a clean review without inventing work.
