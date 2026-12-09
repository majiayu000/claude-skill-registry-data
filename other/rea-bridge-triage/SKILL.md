---
name: rea-bridge-triage
description: Use when starting work on a new target service, before building any bridge — classify its surfaces and auth, estimate quota and value, and return a GO / NO-GO / PARK verdict within a 30-minute recon budget.
metadata:
  version: "1.1.0"
---

# rea-bridge-triage

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

Entry skill for every new target. Evidence first, adapted from REA
(MIT). Classify before building: a wrong GO costs days, a triage
costs 30 minutes.

## When to use

- A new target is named and no bridge work has started.
- A known target changed (new client, new auth, new quota) and an
  existing lane needs re-classification.
- Effort is about to be spent and no written verdict exists.

## When NOT to use

- A verdict for this target already exists and nothing material
  changed — act on that verdict instead.
- A bridge is already built — use
  [bridge-verification](../../skills/bridge-verification/SKILL.md) to test it.
- The task is operating a live lane (rotation, monitoring, repair),
  not classifying a target.

## Workflow

Budget: **30 minutes total**. Stop at the budget even if recon is
incomplete; an incomplete verdict is PARK, not more recon.

1. **Inventory surfaces (0–5 min).** Follow
   [recon-checklist.md](references/recon-checklist.md). Record every
   surface that exists: web UI, official API, desktop client,
   mobile app.
   - IF no surface is reachable from your environment, THEN verdict
     is PARK (blocked environment), not NO-GO.
2. **Identify auth class (5–15 min).** Capture one real session
   (HAR export or client traffic) and classify the credential:
   cookie session / JWT + refresh / API key / client-lane headers /
   app-born attested session / signed payloads.
   - IF the credential type cannot be determined from captured
     traffic, THEN do not guess — verdict is PARK with the missing
     capture named.
3. **Estimate quota and value (15–25 min).** Record the free or
   owned-account quota, rate limits, and the model catalog source.
   See thresholds below.
4. **Check kill criteria (25 min).** Apply every criterion in the
   table below. One hit is enough.
   - IF any kill criterion holds, THEN verdict is NO-GO and the
     specific criterion is cited verbatim.
5. **Check prior dead ends (before any GO).** Read
   [dead-ends.md](references/dead-ends.md) and query the shared
   dataset for this target class and pattern.
   - IF a matching entry ended in NO-GO and its conditions are
     unchanged, THEN verdict is NO-GO citing that entry's `id`.
6. **Classify and pick a pattern (25–30 min).** Walk
   [decision-tree.md](references/decision-tree.md) and select
   exactly one pattern: `webchat` / `client-lane` / `app-session` /
   `official-API-lane` / `none`.
7. **Write the verdict.** GO / NO-GO / PARK, the pattern, and a
   written auth hypothesis (credential type, where it is born, how
   it refreshes, what kills it). A GO without an auth hypothesis is
   not a GO.

## Quantitative thresholds

| Check | Threshold | Effect if below / hit |
|---|---|---|
| Free quota | < 50 requests/day per IP or per account | NO-GO (kill) |
| Signup gate | SMS / phone verification required | NO-GO (kill) |
| Attestation | Genuine-device attestation required, no capture path | NO-GO (kill) |
| Captcha | Fresh interactive captcha on every message | NO-GO (kill) |
| Egress | Your egress IP class is blocked by the service | NO-GO (kill) for that lane |
| Recon budget | 30 min elapsed | Stop; verdict is PARK if undecided |
| Catalog | No model catalog observable from any surface | PARK until a catalog source is found |
| Refresh | Access credential lifetime < 5 min with no refresh path | PARK; automation cost unproven |

## Dead ends

- Recon by reading marketing pages instead of captured traffic:
  auth class stays unknown and every later step is a guess.
- Treating a free-tier API key signup form as proof of a usable
  lane before the quota counters are read.
- Continuing past 30 minutes "just to be sure" — that is building
  without a verdict.
- Re-trying a class listed in the shared dead-end dataset under
  unchanged conditions.
- Full dataset and query rules: [dead-ends.md](references/dead-ends.md)
  and [../../data/dead-ends.jsonl](../../data/dead-ends.jsonl).

## Verification gate

- Triage verifies classification, not a bridge. No bridge built
  from a GO verdict may be called done until it passes
  [bridge-verification](../../skills/bridge-verification/SKILL.md) — tool
  PASS plus its release checklist.
- IF verification later contradicts the auth hypothesis, THEN the
  verdict reverts to PARK and triage is re-run on the new evidence.

## Guardrails

- Own accounts only. Use accounts you own or are explicitly
  authorised to use.
- No account farming: no mass signup, disposable-identity rotation,
  or quota multiplication across throwaway accounts.
- Never publish a live lane you depend on; publication invites
  countermeasures that kill it.
- Terms-of-service risk is real and is stated openly: bridging a
  service may violate its terms. That risk is the user's decision
  and responsibility, never hidden or minimised in a verdict.

## Confidence & dating

- Label every claim in the verdict `verified` (seen in captured
  traffic or a live probe) or `inferred` (reasoned, not observed).
- Date every observation, e.g. `observed 2026-12`. Quotas, auth
  flows, and catalogs change; an undated claim is treated as stale.
- A verdict older than 30 days, or predating a known client or
  auth change, must be re-triaged before use.
