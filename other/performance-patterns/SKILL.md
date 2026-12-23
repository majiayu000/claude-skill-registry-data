---
name: performance-patterns
user-invocable: false
version: 5.0.3
metadata:
  internal: true
description: >
  Internal agentic-workflow maintenance: the measured performance catalogue for
  this repository's JavaScript/TypeScript — the patterns, the numbers this repo
  actually measured, the mechanical anti-pattern detectors, and the TypeScript /
  Node runtime rules. Repo-only (`metadata.internal: true`): the `skills` CLI
  never offers it to a target project. Triggers: "is this loop slow", "which is
  faster", "perf pattern", "measure this optimisation", "performance-patterns".
---

# Performance patterns (internal, repo-only)

This repository's performance catalogue: sixteen patterns, each backed by a
measurement or a runtime probe that this repository ran, plus the mechanical
rules that flag a suspect spot for a measurement.

It is **repo-only**. `metadata.internal: true` keeps it out of the `skills` CLI's
discovery and out of the pi bundle, because it names one language and one
runtime — the exact thing the "stack/architecture agnostic" rule forbids a
*shipped* skill from doing (owner decision 2026-12-07, unit
[`docs/features/870-performance-patterns-skill`](../../docs/features/870-performance-patterns-skill/SPEC.md)
§D1).

## When to use

- A loop, a lookup, a string build or a file read is about to be "optimised",
  and nobody has measured it.
- `review-perf` raised a WARNING on a hot path and the fix needs a number.
- A `.ts` file must run without a build step, or a `tsconfig` needs the
  stripping-compatible settings.
- Before adding a pattern to the catalogue, or a case to the bench.

Not for: web/browser optimisations, profiling tooling, or any micro-optimisation
whose measured gain is inside the noise band.

## The two files this skill reads

| File | What it owns |
|---|---|
| [`references/PATTERNS.md`](references/PATTERNS.md) | the sixteen patterns, the measured table, the folklore corrections, the runtime support matrix and the type-stripping decision table |
| [`references/RULES.md`](references/RULES.md) | the six mechanical detectors, the three rules that are deliberately *not* mechanical, and how the sweep runs |

Missing either file → STOP: the skill without its evidence is exactly the
folklore it exists to replace.

## Process

1. **Measure before deciding.** Run the case that matches the site:
   `bun scripts/perf-benchmarks.ts --case <case-id>`. No case fits → the change
   is not yet a measured optimisation; write the case first (step 5) or leave the
   code alone.
2. **Read the direction, not the digit.** The ratio is baseline ÷ candidate;
   anything inside ±5 % is `within-noise` and is **not** a win. A range the runs
   disagreed on is published as "no reliable direction" — quote it as such.
3. **Check the runtime.** The catalogue carries two columns because they differ:
   `Float64Array` won on JSC and did not on V8; `forEach` lost 17× on V8 and 3–8×
   on JSC. Advice that ignores the engine is folklore with a citation.
4. **Apply the smallest structural change.** `Set` for repeated membership, an
   early-stopping iterator for a bounded prefix, a memo for a pure hot call. Not
   a micro-rewrite of a loop that measured `within-noise`.
5. **A new pattern lands in both places, or the gate refuses it.** Add the
   catalogue row (`PATTERNS.md`) **and** the bench case
   (`scripts/perf-benchmarks.ts`); `--check` fails on a row that names no case
   and on a case no row cites.
6. **Re-measure after the change** and rewrite the row that quotes the old
   number in the same commit. A stale number is a false claim with a command
   next to it.

## The sweep (advisory, never a rewrite)

```bash
bun scripts/perf-benchmarks.ts --scan <changed paths…>   # one line per hit, exits 0
bun scripts/perf-benchmarks.ts --check                   # the gate: rules compile, catalogue and bench agree
```

The scan is advisory by design — the issue's own recommendation was "advisory
warnings first". A hit is a prompt to measure, never a verdict, and the skill
never rewrites code from a scan alone.

## Runtime facts (probed, not recalled)

Verified on 2026-12-07 against the runtime this repository pins, Node 26.13.0:

- `node file.ts` runs a type-only `.ts` directly; stripping is the default and
  `--no-strip-types` turns it off.
- `enum`, parameter properties and value namespaces are refused with
  `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX` — `--experimental-transform-types` no
  longer exists, so there is no transform escape.
- A relative import needs the `.ts` extension (or `rewriteRelativeImportExtensions`),
  otherwise `ERR_MODULE_NOT_FOUND`.
- Node ignores `tsconfig.json`; the upstream settings are `erasableSyntaxOnly`,
  `verbatimModuleSyntax` and `rewriteRelativeImportExtensions`
  ([`nodejs.org/api/typescript.html`](https://nodejs.org/dist/v26.13.0/docs/api/typescript.html)).

Re-probe instead of trusting this list on another runtime:

```bash
node -e 'import("node:fs").then(() => console.log(typeof [].values().map, typeof Object.groupBy, typeof RegExp.escape))'
```

## Guardrails

- **No unmeasured multiple.** A number that this repository did not produce is
  not published, and a rule that cannot be checked mechanically is declared as
  review-judged instead of smuggled into the detector table.
- **Never trade the review pack's ownership.** `review-perf` owns the checklist
  and `review-implementation` owns the severity ladder; this skill supplies
  evidence, never a second table or a second `Sev` vocabulary.
- **No timing in the gate.** `scripts/perf-benchmarks.ts` is never a
  `local-gate` step: a wall-clock assertion under a 120 s killer is flaky by
  construction, and `tests/perf-benchmarks.test.ts` pins that fact.
- **Advisory means advisory.** The scan exits 0 whatever it finds, and a hit
  inside the noise band is not a finding.

## Relationship to other skills

- `execute-phase` reads [`../execute-phase/references/PERFORMANCE.md`](../execute-phase/references/PERFORMANCE.md)
  — the quick reference it hands an executor.
- `review-perf` cites this skill for the measured half of its checklist; the
  checklist stays `review-perf`'s.
- `skill-lint` records the optional perf check and why it stays out of its eight
  blocking authoring checks.
- `unit-lane`'s design step points here when a phase plans an optimisation.

## Done when

- The site was measured with a named case, or the change was abandoned because
  the measurement said `within-noise`.
- Any number quoted comes from `bun scripts/perf-benchmarks.ts` on this head,
  with the runtime named.
- `bun scripts/perf-benchmarks.ts --check` exits 0 after the catalogue or the
  bench changed.
- Nothing was rewritten from a scan hit alone, and no `Sev` token was minted.

```text
→ Next: /execute-phase <unit> P<n> — apply the measured pattern to the phase in flight
  · /review-change — let the review pack check the change against the same catalogue
  · /flow <unit> — drive the unit to done from machine state
```
