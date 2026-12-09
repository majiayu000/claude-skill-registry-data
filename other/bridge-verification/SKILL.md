---
name: bridge-verification
description: Use when a bridge claims to serve one or more models, before calling it done or releasing it — prove served-model identity with nonce probes and replay checks, because an HTTP 200 proves nothing.
metadata:
  version: "1.1.0"
---

# bridge-verification

## Step 0 — Check for a skill update (before any recon)

1. Fetch `https://raw.githubusercontent.com/keicodex/rea-bridge/main/VERSION` — a tiny file; this check costs almost nothing.
2. Compare it with this skill's pack version (frontmatter `metadata.version`).
3. **Remote is newer → STOP.** Tell the user the installed and latest versions and ask for approval to update the pack (replace the installed `skills/` tree with the latest from the repo). Start recon only after their answer; if they decline, proceed with the local version and note that in your report.
4. **Same, older, or the fetch fails → proceed to the workflow without comment.** (If the fetch failed, note "update check skipped — offline" once in your report.)

Run this check once per task, never per phase.

The core discipline skill; every other bridge skill defers to it.

**Golden rule: an HTTP 200 proves nothing. The served `model`
field in the response is the only proof of identity.**

## When to use

- A new bridge or lane is built and about to be called done.
- A model is added, renamed, or re-pointed to a different leg.
- An upstream, client, or bridge code changed since the last PASS.
- Responses feel wrong (style, capability, speed) despite 200s.

## When NOT to use

- No bridge exists yet — start with
  [rea-bridge-triage](../../skills/rea-bridge-triage/SKILL.md).
- Pure availability checks (is the process up) — uptime is not
  identity, and this skill is about identity.
- Quota or billing reconciliation — different evidence, different
  skill.

## Workflow

Scripts over prose: run the tool first, probe manually only what
it skips.

1. **Run the verifier.**
   `python3 ../../tools/verify_bridge.py --base-url <bridge-url> --key <test-key>`
   Record the full output; do not summarise away failures.
   - IF the tool cannot run, THEN stop — no manual-only PASS
     exists. Fix the tool invocation first.
2. **Check the probe coverage.** The tool must have probed every
   slug the bridge lists, each with a **unique-nonce prompt**
   (a random nonce embedded in the prompt, echoed or referenced
   in the request). Identical prompts are useless: an upstream
   prompt cache can replay one cached answer for every model
   name, and identical prompts cannot detect that.
   - IF any listed slug was skipped, THEN probe it manually with
     a unique-nonce prompt before proceeding.
3. **Apply the served-model match rule** to every probe (see
   thresholds). Record requested slug and served `model` side by
   side.
   - IF any slug fails the rule, THEN that slug is not verified,
     regardless of status code or answer quality.
4. **Run the replay battery.** Send the same unique-nonce probe
   set across at least 3 differently-named models and compare
   full response bodies.
   - IF ≥ 3 responses are byte-identical across different model
     names, THEN verdict for those names is **masking** — stop,
     file a case (step 7), do not release.
5. **Check streaming and error paths manually** if the tool
   skipped them: one streamed request (SSE chunks arrive
   incrementally, served `model` present in the stream), one
   malformed request, one request for a nonexistent model.
   - IF errors leak an upstream identity different from the
     claimed one, THEN record it as a served-field mismatch.
6. **Check the garbage-key rule.** Repeat one probe and the
   `/v1/models` call with a deliberately invalid key.
   - `/v1/models` returning 200 for a garbage key is expected on
     many bridges and is **not** an auth check and not a failure
     of this gate. The chat probe with a garbage key MUST be
     rejected (401 / 403). IF it succeeds, THEN auth is broken —
     FAIL, do not release.
7. **File new patterns.** IF anything failed in a way not already
   recorded, THEN append a case to
   [../../data/masking-cases.jsonl](../../data/masking-cases.jsonl)
   per [masking-cases.md](references/masking-cases.md).
8. **Complete the release gate.** Fill
   [release-checklist.md](references/release-checklist.md) in
   full. Exit only on tool PASS + checklist complete.

## Quantitative thresholds

| Check | Rule |
|---|---|
| Served-model match | Served `model` equals the requested slug exactly, OR equals requested + `-…` suffix, OR requested + `/…` suffix family. Anything else = mismatch = FAIL for that slug |
| Byte-identical replays | ≥ 3 identical response bodies across different model names = masking verdict |
| Nonce uniqueness | Every probe prompt carries a distinct random nonce; 0 reused prompts in a battery |
| Garbage key | Chat probe must return 401 or 403; 200 = FAIL |
| Coverage | 100% of listed slugs probed; 1 skipped slug = not done |
| Re-verification | Any upstream / leg / code change voids the PASS; re-run in full |

## Dead ends

- Verifying with identical prompts: a prompt cache replays one
  answer for all names and the battery "passes" a masked lane.
- Trusting `/v1/models`: it lists claims, not servings, and can
  return 200 for garbage keys.
- Trusting a slug because it is listed: a slug can outlive its
  model and be silently served by another model (see
  [masking-cases.md](references/masking-cases.md)).
- Sampling one model and extrapolating to the catalog: masking
  is per-slug and per-leg, including silent fallback legs.
- Simulator note: [../../tools/masking_simulator.py](../../tools/masking_simulator.py)
  reproduces masking locally for practice and regression checks;
  a simulator PASS is training evidence, never release evidence.

## Verification gate

- This skill **is** the gate. A bridge may be called done only
  with: (1) PASS from
  [../../tools/verify_bridge.py](../../tools/verify_bridge.py),
  (2) the replay battery clear, (3)
  [release-checklist.md](references/release-checklist.md)
  completed and dated.
- IF any element is missing, THEN the correct status word is
  "unverified", never "done" or "working".

## Guardrails

- Own accounts only. Verify with accounts and keys you own or are
  explicitly authorised to use.
- No account farming to obtain test accounts or extra quota for
  probing.
- Never publish a live lane you depend on, including in filed
  cases: masking cases record patterns and evidence shapes, not
  live endpoints or credentials.
- Terms-of-service risk is stated openly: probing and bridging
  may violate a service's terms. That risk is the user's decision
  and responsibility.

## Confidence & dating

- Label each result `verified` (tool output or captured response)
  or `inferred` (reasoned from partial evidence). A PASS may rest
  only on `verified` rows.
- Date every verification run, e.g. `observed 2026-12`, and record
  the bridge version / commit probed. A PASS does not transfer
  across changes.
- Results older than 30 days, or predating any upstream change,
  are stale: re-run before relying on them.
