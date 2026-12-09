---
name: signature-and-captcha
description: Use when a chat request is blocked by a signed payload or a captcha/challenge gate and you must assess implement, browser-driven workaround, or walk away.
metadata:
  version: "1.1.0"
---

# Signature and Captcha Assessment

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

Run [rea-bridge-triage](../../skills/rea-bridge-triage/SKILL.md) first. This skill is mostly STOP criteria: its most valuable output is often a dated, evidence-backed `walk away`.

## When to use

- A captured chat request carries a signature field you cannot yet reproduce.
- Requests fail unless a fresh challenge/captcha parameter is present.
- A solver service is being considered and its real acceptance rate is unknown.

## When NOT to use

- Requests replay cleanly with only a session credential — no signature or challenge is present; return to the calling skill.
- The target gates signup (not per-message requests) and you have no account — that is a triage `no-go`, not this skill.
- The goal is to defeat a gate on accounts or services you do not own — out of scope entirely.

## Workflow

1. **Locate the signing function.** In the shipped JS bundle, search near the chat request builder for `sign`, `signature`, `hmac`, `createHmac`, `digest`, and the exact signature field name from your capture. Record the file/chunk and function location. See [signature-chains](references/signature-chains.md).
2. **Reconstruct the canonical string.** From captures of your own sessions (minimum 3 requests), determine: which fields are signed, their order, separators, timestamp format, and nonce source. Change one field at a time across captures to see which changes move the signature.
3. **Verify offline reproduction.** Implement the candidate algorithm offline. IF you reproduce one captured signature byte-for-byte from its captured inputs THEN the chain is understood (`verified`). IF not THEN return to step 1; do not guess-and-ship against the live service.
4. **DECISION — what does the signature cover?**
   - IF it covers only static fields + timestamp (+ nonce you generate) THEN it is implementable: proceed to step 6 with verdict `implement`.
   - IF a signed input is a fresh per-request challenge token issued by a captcha THEN go to step 5.
   - IF a signed input is a device/session secret you cannot extract from your own session THEN verdict is `browser-driven workaround` (let the page sign) or `walk away`.
5. **Captcha assessment.** Apply [captcha-economics](references/captcha-economics.md):
   - Classify the gate: answer-checked vs behavior-scored. A solver token being rejected despite correct answers is evidence of behavior scoring.
   - Run the measurement protocol: 20 trials from the intended operating environment; record pass rate and egress class.
   - IF pass rate is < 20% over 20 trials THEN verdict `walk away`. Do not average in trials from a different egress class to lift the number.
   - Compute cost per solved-**and-accepted** request (not per solve attempt) and compare with the lane's value and quota.
6. **Apply cooldown discipline.** IF a failed solve arms a cooldown THEN design retries around it: e.g. in a multi-roll strategy, attempt a solve only on the final roll; earlier rolls rely on silent passes. Record the observed cooldown length.
7. **Issue the verdict.** Exactly one of: `implement` (raw signing in the bridge), `browser-driven workaround` (drive the page so it signs itself — hand back to the calling skill's browser lane), or `walk away` (record the dead end). Date and label the verdict per Confidence & dating.
8. **Verify.** IF the verdict is `implement` or `browser-driven workaround` THEN the resulting bridge still passes the Verification gate below before it is called done.

## Quantitative thresholds

| Signal | Threshold | Action |
|---|---|---|
| Signature reproduction | 1 byte-for-byte match required, 3 captures analysed minimum | No match = not understood |
| Timestamp window | ±300 s typical | Implement clock sync; reject designs needing a wider window |
| Captcha pass rate | < 20% over 20 trials | Walk away |
| Solver token rejection | 7/7 rejected despite correct answers | Classify as behavior-scored; expect walk away |
| Cost per accepted request | > value of the request on that lane | Walk away |
| Failed-solve cooldown | Observed, often >= 180 s | Solve only on final roll; never brute-retry |

## Dead ends

- Replaying a captured challenge parameter — it is single-use; replay returns a "fresh challenge required" error. See [dead-ends.jsonl](../../data/dead-ends.jsonl).
- Solver services for invisible captcha variants whose tokens the target's risk engine silently rejects — correct answers, zero acceptance.
- Treating a solver's "solved" response as success — success is upstream acceptance of the resulting request, nothing else.
- Rotating egress or fingerprints to chase a behavior score — that is evasion at scale and farming-adjacent; see Guardrails.
- Signing with a near-miss canonical string and debugging against the live service — each failed attempt is indistinguishable from attack traffic and can burn the account.

## Verification gate

- [ ] Read and apply [bridge-verification](../../skills/bridge-verification/SKILL.md).
- [ ] For an `implement` verdict: offline reproduction evidence (3 captures, 1+ byte-for-byte match) is recorded.
- [ ] Run [verify_bridge.py](../../tools/verify_bridge.py) against any bridge built from this assessment: `python3 ../../tools/verify_bridge.py --base-url <bridge-url> --api-key <bridge-key>`.
- [ ] Result is PASS, including served-model checks — a working signature proves authenticity of requests, not honesty of models. Use [masking_simulator.py](../../tools/masking_simulator.py) to sanity-check detection.
- IF the verdict is `walk away` THEN no gate applies; instead record the dead end with its measurements.

## Guardrails

- Own accounts only. Assess gates only on sessions and accounts you own or are authorised to use.
- No farming: no account batches, identity rotation, or egress rotation to multiply quotas or outrun risk scoring.
- Never publish a live lane you depend on: a published working bypass burns the lane and invites a patch; keep operational details private.
- ToS risk stated openly: circumventing a signature or captcha gate may violate the provider's terms and can cost the account; state this in the verdict, do not minimise it.
- Captcha solver spend is real money: cap trial spend before the 20-trial protocol starts.

## Confidence & dating

- Label claims `verified` (offline reproduction, or measured pass rate over the stated trial count) or `inferred` (bundle reading without reproduction, vendor claims about a solver).
- Date observations as `observed 2026-12` (month precision minimum). Gates change without notice; an undated pass rate is not evidence.
- A verdict inherits the weakest label of its inputs: an `implement` verdict built on an inferred canonical string is an inferred verdict.
