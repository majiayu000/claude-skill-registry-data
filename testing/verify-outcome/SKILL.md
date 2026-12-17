---
name: verify-outcome
description: "Verify whether a specific change actually took effect, a job ran as scheduled, or a result reached its destination. Use for 'did it work?' follow-ups that need a fresh check. Skip broad QA, explanation of supplied logs alone and requests to ship code."
---

# Verify Outcome

Answer the user's actual claim at the place it should be observable. Lead with the verdict, the strongest evidence and any gap that matters.

## Define the check

- Resolve “it” from the current conversation, the user's goal and recent changes. Identify the intended target, version or time window. Ask only if a remaining ambiguity would change the check.
- Before checking, decide what would distinguish success from a plausible false positive. Prefer the smallest independent observation that would settle that distinction.
- Use current evidence from the destination. Match identity and time to the change. A successful command or the previous assistant's report can point to evidence, but neither proves the outcome.

## Check the relevant boundary

Choose only what the request needs.

| Claim | Evidence to look for |
|---|---|
| Saved or installed | Read back the intended record, or check the active installation and what a fresh session actually loads. Separate that from an older open session. |
| Running or live | Match the intended revision or artifact to the target environment. Check the affected behavior there. A healthy response alone can come from the prior version. |
| Scheduled | Match the job, scheduled time, time zone, trigger, run result and expected output. A successful manual test leaves the scheduled run unverified. |
| Delivered | Distinguish submission, service acceptance and receipt at the intended destination. Use available delivery records without sending again. |

## Preserve the evidence

Verification alone is read-only. Avoid retries that create another record, reinstallation, restarts, redeployment or tests that change real data. Use permitted read-only checks and isolated fixtures. If the user also authorized a fix, capture the original result, make only the scoped correction and repeat the decisive check.

If a check is pending, follow its status for a reasonable interval within the request. Respect an explicit monitoring window. If evidence conflicts, compare targets and timestamps. If the destination is inaccessible, say what is confirmed, what remains unknown and which observation would resolve it. Missing evidence alone cannot establish failure. Keep private data out of the report.
