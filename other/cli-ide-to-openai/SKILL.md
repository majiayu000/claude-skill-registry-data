---
name: cli-ide-to-openai
description: Use when a desktop CLI/IDE code-assistant client talks to its own API lane and you need to derive an OpenAI-compatible bridge from that client lane.
metadata:
  version: "1.1.0"
---

# cli-ide-to-openai

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

Derive an API lane from a desktop code-assistant app (CLI or IDE client),
then expose it as an OpenAI-compatible endpoint. Evidence-first, per REA:
every claim about the lane points to bundle content or a live probe.

Run [rea-bridge-triage](../../skills/rea-bridge-triage/SKILL.md) first.
This skill starts only after triage selected the client-lane pattern.

## When to use

- A desktop code-assistant app works on your own account, but offers no
  public API key or no OpenAI-compatible endpoint.
- The client is an Electron app or a bundled JS/CLI binary you can inspect
  locally on your own machine.
- Triage found signs of a distinct client lane: a base URL, custom auth
  headers, or an internal model catalog inside the client.

## When NOT to use

- The service already offers a documented public API that fits: use it.
- The target is a webchat only, or an app-born mobile service: use the
  matching pattern skill instead.
- You do not have your own account and your own install of the client.
- Triage returned no-go or park: do not override that verdict here.

## Quantitative thresholds

| Gate | Threshold | Verdict if failed |
|---|---|---|
| Unmetered models | ≥1 unmetered model in the client catalog on your account tier | 0 = no lane; stop |
| Lane probe | HTTP 200 + served `model` equals requested model on ≥3 unique-prompt probes | Any mismatch = do not ship |
| Egress test | Lane works from ≥1 clean, non-datacenter, non-VPN exit | Blocked from ≥2 independent clean exits = park |
| Version match | Client lane-version header equals the installed client's version | Mismatch (often HTTP 426) = re-dissect, never guess |
| Replay check | 0 byte-identical responses across different requested models | ≥3 byte-identical = masking suspect; fail gate |

## Workflow

1. **Obtain the client legitimately.** Install the current release and sign
   in with your own account. Record client version, install path, and date.
2. **Dissect the bundle.** Follow
   [bundle-dissection.md](references/bundle-dissection.md): extract the
   Electron asar (or unpack the CLI bundle), then search for the lane base
   URL, header names, and the model catalog source. Record each finding
   with file path and offset — no offset, no claim.
3. **Recover the client auth scheme.** Follow
   [client-lane-auth.md](references/client-lane-auth.md): identify the
   API-key header name, the lane-version header, any tenant/account header,
   and how the key is stored locally (config file, OS keychain, env var).
   Never print the key value into notes, logs, or evidence files.
4. **Classify the catalog.** From the client's own catalog metadata, label
   each model metered or unmetered using its per-request cost fields and
   premier/paid flags.
   - IF the catalog shows ≥1 unmetered model on your account tier THEN
     continue with those models only.
   - IF the catalog shows 0 unmetered models THEN stop: there is no lane
     worth bridging on this tier. Record the catalog evidence and exit.
5. **Decide the signing class.**
   - IF the lane accepts plain HTTPS plus the recovered headers THEN build
     a pass-through bridge from
     [bridge.py](../../templates/bridge-skeleton/bridge.py) with header
     injection: store base URL and headers together in one connection
     record, translate request/response shapes, pass SSE through unchanged.
   - IF requests are additionally signed per-request (signature header that
     changes per body/timestamp) THEN stop building here and hand off to
     [signature-and-captcha](../../skills/signature-and-captcha/SKILL.md)
     for a signature assessment before any bridge code is written.
   - IF signing is bound to a hardware or OS key you cannot inspect THEN
     treat as a dead end; record it and exit.
6. **Run the egress check before blaming keys.** Probe the lane with your
   recovered headers from your normal exit and from a clean exit.
   - IF the key works from a clean exit but is refused from datacenter/VPN
     egress THEN the lane classifies egress; the key is healthy. Operate
     only from an egress class the lane accepts, or park the lane.
   - IF the lane refuses from ≥2 independent clean exits THEN park: record
     status codes per exit class and stop retrying.
   - IF all exits fail with auth errors THEN re-check step 3; do not mint
     or rotate keys speculatively.
7. **Apply version discipline.** Pin the lane-version header to the exact
   client version you dissected. On any client update, re-run step 2 on
   the new bundle before changing the bridge.
   - IF the lane returns a version-mismatch error (for example HTTP 426)
     THEN re-dissect the new bundle and update the header from evidence.
   - IF you cannot find the new version string in the bundle THEN park the
     bridge; never guess, increment, or fuzz version values.
8. **Pass the verification gate** (below) before calling the bridge done.

## Dead ends

- Guessing lane-version values after an HTTP 426 instead of re-dissecting
  the updated bundle. See [dead-ends.jsonl](../../data/dead-ends.jsonl).
- Concluding keys are dead from a single datacenter/VPN exit when the same
  keys succeed from a clean exit.
- Bridging a catalog where every model is metered/premier on a free tier:
  the bridge works technically and is useless economically.
- Scraping the client's UI or automating its editor surface when a lane
  exists in the bundle; UI automation rots faster and proves nothing.
- Storing base URL in one place and headers in another: routers that read
  upstream config from a connection record will silently fall back to a
  default upstream when the record is incomplete.
- Treating a `/v1/models` list from your own bridge as proof the lane
  serves those models. It proves only what you configured.

## Verification gate

Mandatory, no exceptions:

1. Complete [bridge-verification](../../skills/bridge-verification/SKILL.md).
2. Run [verify_bridge.py](../../tools/verify_bridge.py) against the running
   bridge with unique prompts per model.
3. PASS requires: exit status PASS, served `model` equals requested model
   on every probe, streaming (SSE) checked, and the error path checked.
4. IF the verifier FAILs THEN the bridge is not done, whatever manual tests
   suggested. Fix, or record the failure and park.

## Guardrails

- Own accounts only: your install, your account, your key. No borrowed,
  shared, or harvested credentials.
- No farming: do not create multiple accounts, rotate identities, or cycle
  egress to multiply a free tier.
- Never publish a live lane you depend on: no base URLs, headers, or keys
  from a working lane in posts, issues, or commits.
- ToS risk stated openly: imitating a first-party client may breach the
  service's terms even on your own account. Name that risk in your notes
  and accept it explicitly, or do not proceed.
- Keep captured keys out of the repo: local config, mode `600`, never in
  evidence bundles.

## Confidence & dating

- Verified = read from the dissected bundle at a recorded offset, or
  observed in a live probe response. Inferred = reasoned from naming or
  structure without a probe; label it inferred wherever you record it.
- Date every observation in `observed 2026-12` style (year-month minimum)
  and record the client version alongside it; lane facts expire on the
  next client release.
