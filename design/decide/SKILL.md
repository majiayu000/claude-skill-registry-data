---
name: decide
description: Verify blockers and trade-offs, drop obvious choices, and interview the user only when human decisions remain.
disable-model-invocation: true
---

## Workflow

1. **Ground facts with `expert-eye`.** Treat caller-supplied reports and prior decision summaries as fixed constraints. Read and run [`expert-eye`](../expert-eye/SKILL.md) for any claim, defect, trade-off, or unknown not already verified by those inputs.
2. **Filter out obvious resolutions.** Drop single-right-choice fixes, repo-settled conventions, and verified false positives. Keep only genuine human decisions: real trade-offs, UX or design preferences, ambiguous requirements, scope changes, external blockers, or risky, hard-to-reverse actions.
3. **Grill remaining decisions if needed.** When human decisions remain, read and run [`grilling`](../grilling/SKILL.md) with a fresh `<topic>` slug. Run a targeted `expert-eye` pass if a user reply opens a new unknown.

## Notes

- Keep tracked repository files unmodified.
- Batch open blockers or findings from the same pass into one run; re-run in later passes with prior reports, decision summaries, and a fresh `<topic>` slug.
