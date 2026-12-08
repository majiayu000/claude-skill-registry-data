---
name: deep-review
description: >-
  Run independent multi-dimensional code and PR review for Mikka diffs, branches,
  and pull requests before marking Ready or enqueuing with Mergify. Uses isolated
  reviewers, adversarial verification, codebase calibration, and deduplicated
  consolidation; Light mode is default, full parallel Deep mode requires explicit
  request.
---

# Deep Review

Stage 5 quality gate in Mikka's 5-stage design & review loop (`product-design` → private `.hosted-ui/.agents/design-loop/` UI stages `mikka-ux`, `mikka-design-prototype` / `figma-prototype-review`, `mikka-ux-audit` + `impeccable-audit` → **`deep-review`**).

Breadth comes from parallel executable dimension checklists; precision comes from independent adversarial verification and global duplicate consolidation before findings reach the report.

## Five Core Invariants

1. **Anti-hallucination** — Reviewers inspect surrounding files, callers, schemas, and real API contracts, never diff hunks alone. Deep mode verifies every candidate finding through an independent verifier returning `confirmed` / `false_positive` / `need_more_context`; Light mode uses one bounded counterevidence round.
2. **Anti self-approval** — An agent that wrote the code must never grade its own diff. Both modes dispatch **isolated subagent(s)** with fresh third-party stance and no author conversation bias. If the harness exposes no subagent tool (or spawn fails / user declines on a harness that asks), stop or emit a mandatory top-line banner: `⚠️ DEGRADED: single-context (<exact reason>)` — never degrade silently.
3. **Rules over model** — Quality comes from concrete, Mikka-calibrated dimension rules under [`references/dimensions/`](references/dimensions/), not heavier prompting. Each dimension defines exact `Quick checklist`, `How to check`, `Violations`, and `Not violations`.
4. **Calibrate to codebase & lifespan** — Judge the diff against the bar the codebase already meets and its declared lifespan. Widespread pre-existing patterns not worsened by this diff are not findings; short-lived experiments/scripts are judged against expiry cleanup rather than permanent extensibility. **Exceptions (`calibration_exempt: true`)**: `security` and Mikka hard invariants (isolation, no permission approvals, Five-Tier Truth, zero polling, error causes, public/private repo split, Mergify queue) always report regardless of precedent.
5. **Parallel speed** — Prune inapplicable dimensions up front, run surviving reviewers in one parallel wave, pipeline verification per finished dimension (never wait for a global barrier), and deduplicate once at the end.

## Two Entry Modes

| Mode | Trigger | Execution |
| --- | --- | --- |
| **Light** *(default)* | Any normal review ask ("review this PR", "check my diff", follow-up review after fixes) — never explain-only asks | 1 isolated reviewer reading only `Quick checklist` of surviving dimensions + at most 1 follow-up verification round for fixes or disputed findings |
| **Deep** *(explicit only)* | Explicit `/deep-review`, "run deep review", or "full multi-agent review" | Parallel dimension reviewers → pipelined independent verifiers → global consolidation → full structured report |

Keep Light as default for casual review asks. Before a Light review or before marking a PR Ready, **suggest Deep in one sentence** (naming the risk signal) when the diff:
- touches billing, credits, subscriptions, usage metering, or payment webhooks;
- touches auth, route guards, tenant/workspace isolation, personal MCP, or model-key boundaries;
- adds or alters Postgres migrations (`drizzle/`), JSONB persisted shapes, or destructive data writes;
- changes `HOSTED_API_VERSION`/`FLOOR`, daemon/protocol contracts, or cross-repo `.hosted-ui/` seams; or
- exceeds ~1,000 non-test changed lines.

**Deep-mode budget:** Run Deep at most once per logical PR/requirement by default. Subsequent re-reviews after fixes, CI updates, or rebases use Light unless the user explicitly asks for another Deep pass.

## Dimensions & Pruning

All dimension files live in [`references/dimensions/`](references/dimensions/). Prune inapplicable dimensions before spawning and record pruned dimensions + one-line reason in the report header. When unsure, keep the dimension.

| Dimension | Prefix | Focus | Verify? | Skip When |
| --- | --- | --- | --- | --- |
| [`logic`](references/dimensions/logic.md) | `logic` | Edge cases, null/races, error causes (`CodedError`), state machines, requirement drift, regression tests | yes | human-prose docs/lockfile-only diff |
| [`business-logic`](references/dimensions/business-logic.md) | `design` | Mikka domain invariants (Environment/Bot/Task/Thread, no permission approvals, ship-on flags), framework misuse, solution weight | yes | human-prose docs/lockfile-only diff |
| [`security`](references/dimensions/security.md) | `sec` | Injection, SQL/JSONB safety, route guards, tenant/MCP/key isolation, Five-Tier Truth (`lib/env/`), secrets, public/private split (`calibration_exempt: true`) | yes | lockfile/generated-only diff (never skip for prose/copy/docs — text leaks secrets & competitor internals) |
| [`compatibility`](references/dimensions/compatibility.md) | `compat` | Cloud vs self-hosted parity, `HOSTED_API_VERSION`/`FLOOR`, Web/Desktop/iOS/daemon clients, Light/Dark, i18n, personal vs workspace tenancy | yes | no API contract, runtime, tenancy, UI/i18n, or deploy config touched |
| [`reuse-architecture`](references/dimensions/reuse-architecture.md) | `reuse` | `lib/primitives/*`, `lib/live/*` (zero polling), single reader/writer, view-model decoupling, public-vs-hosted boundary, fix layer placement | yes | pure-deletion or human-prose docs-only diff |
| [`release-risk`](references/dimensions/release-risk.md) | `risk` | Drizzle migrations, JSONB drift, in-flight runs/cron, prompt shifts, rollout flags, PR purity (emits `issues` + unverified `release_checks`) | yes + checks | no schema/persisted payload, workflow/cron/config/outbound, prompt/tool text, shared API, or mixed PR scope |
| [`ai-coding-bad-habits`](references/dimensions/ai-coding-bad-habits.md) | `ai` | Narrow special cases in generic code, patch-over-refactor, partial renames, redundant internal guards, narration comments, precedent-blind code | yes | human-prose docs/lockfile-only diff |
| [`ux`](references/dimensions/ux.md) | `ux` | Top-product authority, R-40 copy & Mikka glossary, Cowan ≤4 load, empty/loading/error recovery, nullable links, scale (50+), zero public UI | yes | no user-facing surface, copy, messages, or UI-facing view-model contract touched |
| [`workflow`](references/dimensions/workflow.md) | `flow` | `main` target, single-change PR, Draft/Mergify discipline, PR description vs diff, `docs:check`/`i18n:check`, Mac boundary, zero skill scripts | no (facts) | Light: no PR/CI context; Deep: never |

**Executable-prose rule:** Agent instructions (`AGENTS.md`, `.claude/skills/**`, `.agents/**`, prompt/tool templates) count as code for pruning — never treat them as docs-only.

**Extension packs:** Check active skill roots (including overlaid `.hosted-ui/.claude/skills/` when present) for sibling `deep-review-*` directories containing `dimensions/*.md`. Matching filenames extend the built-in dimension (load both); new names add a dimension. Never copy private rules into public `Mikka`.

## Light Mode Procedure

1. Scope the target with [`references/scoping.md`](references/scoping.md) (three-dot `<base>...HEAD`, exclude bulk files, ≤200-word scope summary).
2. Apply the pruning table above to select surviving dimensions + any extension-pack files.
3. Instantiate [`references/review-prompt.md`](references/review-prompt.md) in **Light mode** and dispatch **one isolated subagent** (fresh context, read-only stance). If subagents cannot run, fail loudly or emit `⚠️ DEGRADED: single-context (<reason>)`.
4. Triage findings against evidence (applying `AGENTS.md` `occurrence × impact` triage alongside severity/likelihood). Do not overrule a finding silently — either fix accepted in-scope issues (if editing is authorized) or send concrete counterevidence to at most **one** follow-up isolated verification round.
5. Present concise markdown findings + verification status, keeping `release_checks` separate from defects.

*Done when*: an isolated pass reviewed all surviving checklists, findings cite `file:line` evidence, and pre-deploy checks stay separate from defects.

## Deep Mode Procedure

1. **Scope**: Execute [`references/scoping.md`](references/scoping.md) to verify base range, size tier, and ≤200-word scope summary.
2. **Prune**: Select surviving dimensions (and extension-pack files); record pruned dimensions and reasons.
3. **Parallel review wave**: Launch isolated subagents concurrently using [`references/review-prompt.md`](references/review-prompt.md) (one subagent per dimension, or small logical groups if harness concurrency is capped; never share author context).
4. **Pipelined verification**: As each verifiable reviewer (`verify: true`) finishes with ≥1 finding, immediately dispatch an **independent verifier subagent** using [`references/verify-prompt.md`](references/verify-prompt.md) (never reuse the reviewer or author agent). Unverified `workflow` findings and `release_checks` bypass verification.
5. **Global consolidation**: Once all verifiers finish, if ≥2 `confirmed` findings remain, run one consolidation subagent using [`references/consolidate-prompt.md`](references/consolidate-prompt.md) to fold shared-root duplicates.
6. **Render report**: Apply verifier overrides and consolidation mappings, then emit the full report matching [`references/report-template.md`](references/report-template.md) (including PR-mode `Merge verdict` when reviewing a named PR). Pass the pre-send self-check before replying.

*Done when*: every surviving dimension completed, every verifiable candidate was independently adjudicated (`confirmed`/`false_positive`/`need_more_context`), shared-root duplicates were consolidated, and the report matches `report-template.md`.
