---
name: app-session-bridge
description: Use when a service's accounts are born inside a mobile app and the only legitimate bridge input is a captured session from your own app install.
metadata:
  version: "1.1.0"
---

# app-session-bridge

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

Bridge a service whose accounts are app-born: enrolment happens inside a
mobile app, often gated by a device-attestation token (DeviceCheck /
App Attest) that only genuine hardware can mint.

Core honesty: enrolment may be impossible from the web. If attestation is
required to create the account, no web signup flow, script, or emulator
can create a usable account. The only legitimate feed for this pattern is
capturing your own app's session. Anything else is fabrication.

Run [rea-bridge-triage](../../skills/rea-bridge-triage/SKILL.md) first.
This skill starts only after triage selected the app-session pattern.

## When to use

- The mobile app works on your own account, but there is no usable web
  account, public API, or client lane.
- Web endpoints reject web-created logins for lack of an app session.
- You can run the app on your own device and capture its traffic.

## When NOT to use

- A public API, web session, or client lane already works: use that
  pattern instead; it will be sturdier than a captured session.
- You do not own the device or the account in the app.
- Attestation is verified per-request (see step 5): no bridge is possible.
- Triage returned no-go or park: do not override that verdict here.

## Quantitative thresholds

| Gate | Threshold | Verdict if failed |
|---|---|---|
| Operable session life | Effective session lifetime ≥1 hour, or a working refresh path of any lifetime | <1 hour with no refresh path = not operable; stop |
| Refresh stability | Refresh succeeds on ≥3 consecutive scheduled cycles in testing | Any unexplained rejection = chain suspect; see lifecycle reference |
| Attestation scope | Attestation required at enrolment only | Required per-request = hard stop; walk away |
| Probe truth | Served `model` equals requested model on ≥3 unique-prompt probes | Any mismatch = do not ship |
| Capture freshness | Capture ingested and probed within the session's first lifetime window | Stale capture = re-capture, do not debug blind |

## Workflow

1. **Confirm app-born status.** Create or use a web login if one is
   offered, then call the service's normal web/API endpoints with it.
   - IF endpoints return an explicit "missing account session" class of
     error (or the account plainly lacks the app-created profile) THEN
     app-born status is verified; record the error verbatim and continue.
   - IF the web login works end-to-end THEN this is not an app-born
     target; exit to the web pattern.
   - IF there is no web surface at all THEN treat app-born as inferred,
     label it as such, and continue on capture evidence only.
2. **Capture your own session.** Follow
   [capture-ingest.md](references/capture-ingest.md): export a HAR from
   the app where offered, or proxy your own device's traffic with
   mitmproxy and a user-installed CA. Extract: base URL, session
   cookie/token, auth header shape, refresh endpoint, and expiry fields.
3. **Ingest the capture into bridge config.** Treat the captured refresh
   token as the durable credential; the access token is disposable. Store
   config locally with mode `600`, redact the capture per the reference,
   and make one probe call before writing any translation code.
   - IF the probe with captured credentials fails immediately THEN the
     capture is incomplete (missing header, cookie, or device field);
     re-capture with a full session start, do not patch values by guess.
4. **Apply token lifecycle discipline.** Follow
   [token-lifecycle.md](references/token-lifecycle.md): exactly one
   component may refresh the token (single-writer rule). Refresh rotation
   means the stored copy and the app copy diverge after either side
   refreshes.
   - NEVER re-login an account whose captured session is working: a fresh
     login can invalidate the captured chain and the app session both.
   - IF the bridge refresh is rejected THEN the chain is dead; re-capture
     from the app. Do not attempt web re-login as a repair.
5. **Decide the attestation scope.**
   - IF attestation (DeviceCheck / App Attest) is checked only at
     enrolment THEN a captured-session bridge is viable: the session you
     captured carries the enrolment's authority. Continue.
   - IF attestation is checked per-request (each API call requires a
     fresh attestation assertion) THEN no bridge is possible from a
     capture. Hard stop: record the evidence and walk away.
   - IF the scope is unclear THEN test it: replay a captured request
     after its original attestation material ages out. Success implies
     enrolment-only; rejection implies per-request.
6. **Build the bridge** from
   [bridge.py](../../templates/bridge-skeleton/bridge.py): config holds
   base URL, session headers, and the refresh token as one record; the
   bridge refreshes on schedule/expiry, never per-request by default.
7. **Pass the verification gate** (below) before calling the bridge done.

## Dead ends

- Web signup flows for an app-born service: accounts are created but hold
  no app session and are rejected by every useful endpoint.
- Emulator enrolment: attestation commonly fails on emulators, so the
  account is born broken even when signup appears to succeed.
- Re-login as a repair for a rejected refresh: it can kill the surviving
  copy and leaves you with zero working sessions.
- Two refreshers (bridge plus the app left running, or two bridge
  instances) racing one rotating refresh token: the chain forks and one
  side is invalidated. See [dead-ends.jsonl](../../data/dead-ends.jsonl).
- Scraping session tokens from a rooted/jailbroken device image of an
  account that is not yours, or from shared capture files: out of scope
  and out of bounds, not a technique.
- Treating a long access-token lifetime as operability when there is no
  refresh path: the bridge has an expiry date, not a lifecycle.

## Verification gate

Mandatory, no exceptions:

1. Complete [bridge-verification](../../skills/bridge-verification/SKILL.md).
2. Run [verify_bridge.py](../../tools/verify_bridge.py) against the running
   bridge with unique prompts per model.
3. PASS requires: exit status PASS, served `model` equals requested model
   on every probe, streaming (SSE) checked, and the error path checked.
   Additionally for this pattern: one forced refresh cycle must complete
   and a post-refresh probe must still PASS.
4. IF the verifier FAILs THEN the bridge is not done. Fix, re-capture if
   the chain is implicated, or record the failure and park.

## Guardrails

- Own accounts only: your device, your app install, your account, your
  capture. Never ingest a capture from anyone else.
- No farming: do not enrol batches of app-born accounts, rotate devices,
  or spoof attestation to multiply a free tier.
- Never publish a live lane you depend on: no captured hosts, tokens, or
  session shapes from a working bridge in posts, issues, or commits.
- ToS risk stated openly: capturing and replaying an app session outside
  the app may breach the service's terms even on your own account. Name
  that risk in your notes and accept it explicitly, or do not proceed.
- Captures are credentials: store mode `600`, redact before sharing
  anything, never commit a capture to the repo.

## Confidence & dating

- Verified = observed in your own capture or in a live probe response
  (status, error body, served model). Inferred = reasoned from behaviour
  (for example, attestation scope before the step-5 test); label it.
- Date every observation in `observed 2026-12` style (year-month minimum)
  and record app version and OS alongside it; session mechanics change
  between app releases without notice.
