---
name: pi-host-delta
user-invocable: false
version: 5.0.3
description: >
  Absorb a package-release delta into this repository (repo-internal, never
  distributed): the routine procedure for a new Pi host release — and for any
  upstream package update — from reading the installed changelog through the
  per-package update order (pi-nan-provider first, then pi-nan-agentic-workflow,
  then pi-agentic-workflow). Triggers: "pi host delta", "pi released a new
  version", "absorb the pi release", "package delta", "pin watch fired on pi".
metadata:
  internal: true
---

# pi-host-delta — absorb a package release

**Repo-internal** (`metadata.internal: true`): this skill drives work on
agentic-workflow itself and is never offered to a target project (a shipped
skill may not name a host; it runs here where the host is this repository's
own integration). It is the **executor** of a method whose owner is
[docs/workflow/PI_DELTA.md](../../docs/workflow/PI_DELTA.md) — read that file
in full before stage 1 and let it own every stage's definition, trap and
evidence table. This skill adds only what the method's prose does not carry:
the invocation routes, the per-package update order, and where each verdict
lands.

## When to use

- A new Pi host release exists (`pin-watch` reported the peer move, the
  owner names a release, or `/model` shows a newer host than the baseline).
- Any upstream package either Pi package depends on releases a delta that
  can touch a used API surface (the NaN provider, the schema package).
- The owner asks "what changes for us in <release>".

## Step 0 — Discover the project (always first)

1. **Resolve the installed versions.** The host is a peer, never a pin: read
   what is actually installed
   (`pi --version`; the installed package's `package.json`) and what the
   manifests declare (`peerDependencies` floors, `dependencies` pins).
2. `runner workflow-status` — what is in flight; a delta unit never stacks
   on an open PR to the same packages.
3. Read the **method owner**: `docs/workflow/PI_DELTA.md` (its six stages,
   its traps, its evidence carrier and its four checks are the contract this
   skill executes).
4. Decide the delivery route with the computed tier
   (`runner ceremony tier classify --paths <planned set>`): a read-only
   investigation with no re-pin is passive prose; a delta unit that moves
   package bytes or re-pins owned surfaces routes through the owner's chosen
   lane (`unit-lane` unless the owner ordered inline work).

## The per-package update order (what the method's prose assumes)

One release train, one order — the packages update **in dependency order**,
and a provider-side fact never lands in a wrapper package:

1. **`@gtrabanco/pi-nan-provider` first.** Every host gain that touches a
   provider surface (`label`/`rank` on model configs, model-type configs,
   gateway-visible behaviour) routes here as its own issue in that package.
   Investigate, adopt or dismiss **there**, publish there — the wrapper
   packages never grow a provider fact.
2. **`pi-nan-agentic-workflow` next.** Bump its `@gtrabanco/pi-nan-provider`
   dependency once the provider published, re-derive the catalog facts
   (`bun run --cwd packages/pi-nan-agentic-workflow check:model-facts`), and
   re-scan for provider-side changes that now improve it. A catalog model the
   release added gets **one route/hold verdict** of its own (issue #905):
   *route* = it enters the preset's recorded fleet (`NAN_MODELS` + the tariff
   snapshot + the capability record + the README tables); *hold* = catalog-only
   with the reason recorded. Rung placement is **not** part of that verdict —
   a routed model is a documented fleet member without a rung until a ladder
   re-cut places it, which keeps a route verdict from moving every profile's
   economics on an unmeasured benchmark.
3. **`pi-agentic-workflow` last.** Re-scan for host-side gains worth using,
   re-pin the surfaces the method owns (stages 3–5) and run the gate.

Rationale (owner ruling recorded in issue #905): the provider package owns
the NaN model facts; a wrapper edit would be a second copy of a fact that has
one home (AGENTS.md IR11's shape, applied across packages). At minimum, *both*
Pi packages get their delta verdicts in the same unit even when the answer is
"no change" — a silent skip is never a verdict.

## Process — the method, executed

Run the six stages in `docs/workflow/PI_DELTA.md` in order, with these
invocation routes:

- **Stage 1 (read the changelog):** the **installed** package's own
  `CHANGELOG.md` is the only authority — the pi.dev changelog lags and a
  release page may not exist (a `/1.10.1` URL answered 404 while the
  installed host was 1.10.0). Record version, date, covered range.
- **Stage 2 (adopt / dismiss / route):** one row per entry that can matter to
  either Pi package, in the unit doc; **route** rows name their owner — a
  provider fact routes to pi-nan-provider's own issue list, a host-side gain
  another unit would consume routes to that surface's roadmap row. A breaking
  entry is never dismissed without naming the call site that would have been
  hit (the `rg` receipt goes in the row).
- **Stage 3 (two-leg bun check):** `bun scripts/local-gate.ts --only
  pi-compat-guard --jobs 1` — both legs must print `bun check clean`.
  The peer floor moves only for a live break, never as routine.
- **Stage 4 (replace the baseline):** packages/pi-agentic-workflow/README.md
  §Notes, exactly one dated entry — **replace, never append** (IR6).
  `verified-baseline.test.mjs` referees.
- **Stage 5 (re-pin the event citation):** re-count from the installed
  typings with the command the method prints, then move the `source` cell of
  `pi-event-reliability@1` (docs/workflow/CONFIG.md) — the listener rows move
  only when a listener's own contract changed. The cell is machine-read;
  `scripts/normative-drift.test.mjs` referees.
- **Stage 6 (re-derive the NaN facts):** `bun run --cwd
  packages/pi-nan-agentic-workflow check:model-facts`. `identical`/
  `immaterial` is a green answer — never edit a rate to match a narrative.

Then the full gate: `bun scripts/local-gate.ts` green at the head.

## Where the verdicts land

- The unit doc's `## Log` `E` lines: every stage's command, exit and count.
- The unit doc carries stage 2's table in full (it is the review's evidence).
- The skill set, if a code change ships, follows the ordinary authoring
  contract — but a delta that changes no bytes records `test-impact: empty`
  and pays no invented suite.

## Guardrails

- Allowed: reading the installed package and its types; the read-only
  sensors; the method's stages in order; opening the provider-package issue
  a route verdict creates.
- Forbidden: editing a package CHANGELOG by hand (`release.ts apply` writes
  them at cut); deleting a provider workaround from here (they answer the
  NaN gateway, not pi — re-verify, never remove); raising the peer floor
  without a live break; claiming an adoption for a host fix that cannot
  engage this provider (`detectCompat` gates on provider/baseUrl — measure,
  then say so); a delta verdict left unrecorded because "nothing changed"
  (the no-move verdict is itself the evidence).

## Relationship to other skills

- [`workflow-status`](../workflow-status/SKILL.md) — the state sensor Step 0
  reads.
- [`unit-lane`](../unit-lane/SKILL.md) — the delivery lane a delta unit with
  byte-moving verdicts runs through; this skill's stages are the lane's
  phases' content, not a replacement for them.
- [`aw-local-apply`](../aw-local-apply/SKILL.md) — the inline route when the
  owner ordered minimal ceremony and the tier answers passive.

## Done when

- The covered range, the verdict table and every stage's receipt are in the
  unit doc; both packages carry a delta verdict (even "no change").
- The full gate is green at the head, and the method's re-pins landed through
  the surfaces that own them.
- Any route verdict's owner issue exists before the unit closes.

→ Next: /unit-lane <this unit> — when the delta moves package bytes and needs the lane's evidence
  · /aw-local-review <unit dir> — the owner's external verdict on an inline delta
  · the provider-package issue → the route verdict's owner acts on it first
