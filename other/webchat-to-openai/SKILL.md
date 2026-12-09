---
name: webchat-to-openai
description: Use when turning a web chat product into an OpenAI-compatible endpoint from your own session, including capture, session handling, SSE translation, and browser-driven fallback.
metadata:
  version: "1.1.0"
---

# Webchat to OpenAI-Compatible Bridge

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

Run [rea-bridge-triage](../../skills/rea-bridge-triage/SKILL.md) first. Do not start this skill without a triage verdict of `go` for the webchat pattern and a written auth hypothesis.

## When to use

- Target is a webchat service reachable in a browser, with no official API lane that fits.
- You have your own account or a legitimate guest session to capture.
- You need `/v1/models` and `/v1/chat/completions` (streaming and non-streaming) backed by the webchat.

## When NOT to use

- Triage returned `no-go` or `park` — stop and record the reason.
- Target requires a phone number, payment instrument, or attestation you do not have — stop.
- Only value is bulk free quota — see Guardrails; this skill is for your own use of your own account.
- A signed payload or captcha gate blocks every message and has not been assessed — hand off to `signature-and-captcha` first.

## Inputs to collect before building

- [ ] One complete capture of a real chat exchange from your own session (HAR or devtools export).
- [ ] Internal chat endpoint URL, method, and payload shape.
- [ ] Auth carrier: cookie, `Authorization` header, or guest token (see [session-anatomy](references/session-anatomy.md)).
- [ ] Model list source: network response, page state, or hardcoded UI list.
- [ ] Session lifetime measured from capture timestamps.

## Workflow

1. **Capture one real exchange.** In browser devtools, send one short message in your own session. Export the HAR. Identify: chat endpoint, request JSON fields (message, conversation id, model), response format (JSON or SSE), and auth carrier. Redact secrets from any notes you keep.
2. **Classify the session.** Read [session-anatomy](references/session-anatomy.md). Record: session type, storage location, expiry signal, refresh behaviour. IF re-login would rotate and invalidate the captured credential THEN never re-login that session; work from the capture.
3. **DECISION — raw HTTP vs browser-driven.**
   - IF no per-message fresh token, signature, or captcha parameter is required AND session lifetime is >= 5 min THEN raw-HTTP replay is allowed.
   - IF every message needs a fresh challenge parameter THEN go browser-driven (step 6) or stop; raw replay will fail on the second message.
   - IF session lifetime is < 5 min THEN treat raw HTTP as operationally fragile; default to browser-driven.
   - IF a signature is present THEN pause and apply the `signature-and-captcha` skill before choosing.
4. **Map the model catalog.** Find where the UI gets model names (models endpoint, bootstrap JSON, or bundle constants). Record per-model availability for your tier. Note guest-tier limits: a guest session may be locked to a single preview model with the picker sign-in-gated — in that case expose only the model that is actually servable, never the full UI list.
5. **Check quota viability.** IF quota is < 50 msgs/day for the account tier THEN stop: not worth operating. Record the quota source (verified from UI/headers, or inferred).
6. **Build the bridge.** Start from [bridge.py](../../templates/bridge-skeleton/bridge.py). Implement: `/v1/models` from the verified servable list, `/v1/chat/completions` translating request fields to the upstream payload, and SSE translation per [sse-translation](references/sse-translation.md). Keep the served `model` value from the upstream's own field, never from the request echo.
7. **Choose the execution lane.**
   - Raw HTTP: replay the captured auth carrier; detect expiry (see thresholds) and re-auth only through a fresh, deliberate login.
   - Browser-driven: follow [browser-bridge](references/browser-bridge.md) — one warmed profile per account, drive the page's own send path, serialized queue.
8. **Implement session lifecycle.** Detect expiry, back off, and surface a clear error instead of looping logins. IF two execution lanes are needed THEN use separate sessions/profiles; never share one browser profile directory between two automation instances.
9. **DECISION — parallelism.** IF the lane is browser-driven with a shared profile THEN serialize all jobs through one queue. IF the lane is raw HTTP with independent sessions THEN parallelism up to the account's observed concurrency limit is allowed; default to 1 until measured.
10. **Verify.** Run the Verification gate below. IF it fails THEN the bridge is not done, regardless of a manual 200 response.

## Quantitative thresholds

| Signal | Threshold | Action |
|---|---|---|
| Session lifetime | < 5 min | Browser-driven; raw HTTP fragile |
| Captcha solve rate | < 20% over 20 trials | Stop; see `signature-and-captcha` |
| Daily quota | < 50 msgs/day | Stop; not worth operating |
| Browser job timeout | ~300 s per job | Fail job, run self-healing check |
| Expiry errors | 3 consecutive 401/403 on chat endpoint | Mark session dead; require re-auth |
| Model mismatch | 1 occurrence | Fail the job; never return wrong model silently |

## Dead ends

- Replaying a captured per-message challenge parameter — it is single-use; the upstream demands a fresh one. See [dead-ends.jsonl](../../data/dead-ends.jsonl).
- Listing every model the UI shows when your tier can serve only one — produces masking by catalog.
- Re-logging in to "refresh" a working captured session — rotation can invalidate the stored credential.
- Sharing one browser profile directory between two automation instances — corrupts the profile and mixes sessions.
- Treating `/v1/models` success as proof chat works — it proves nothing about the chat lane.

## Verification gate

- [ ] Read and apply [bridge-verification](../../skills/bridge-verification/SKILL.md).
- [ ] Run [verify_bridge.py](../../tools/verify_bridge.py) against the running bridge: `python3 ../../tools/verify_bridge.py --base-url <bridge-url> --api-key <bridge-key>`.
- [ ] Result is PASS for every model you expose, including streaming, unique-prompt probes, and served-model checks.
- [ ] Optionally sanity-check detection with [masking_simulator.py](../../tools/masking_simulator.py): your workflow must catch its lying mode.
- IF any check fails THEN do not call the bridge done, do not announce it, and record the failure mode.

## Guardrails

- Own accounts only. Capture and operate only sessions you own or are explicitly authorised to use.
- No farming: do not create account batches, rotate identities, or rotate egress to multiply a free tier.
- Never publish a live lane you depend on: no endpoints, credentials, or operational details of a working production lane in public material.
- ToS risk stated openly: bridging a webchat may violate the provider's terms; record that risk in your notes and let the owner decide. Do not hide it.
- Never commit captured cookies, JWTs, or HAR files containing secrets to a repo.

## Confidence & dating

- Label every claim `verified` (backed by a capture or probe in this run) or `inferred` (reasoned from bundle/UI evidence, not exercised).
- Date observations as `observed 2026-12` (month precision minimum). Upstream behaviour changes; undated claims expire silently.
- A model is `verified` servable only after a probe returns that model in the upstream's own served-model field.
