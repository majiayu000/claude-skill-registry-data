---
name: product-design
description: >-
  Frame new Mikka surfaces, redesigns, and ambiguous product asks before drawing
  UI or writing code. Establishes real domain and API contracts (P-14), user
  view models, majority-benchmark scope restraint, and early copy/control
  distillation; built-screen audits and code reviews live in separate skills.
---

# Product Design

Decide **what a surface means and may honestly claim** before drawing layout or writing code.

Two non-negotiable rules govern every run (`P-14`):

> **Ground before surfacing.** Establish the real domain model, backend APIs, and upstream payload guarantees first — never design outward from an existing screen or imagined widget.

> **Domain constrains claims; user task organizes IA (`P-14`).** What the backend models caps what the interface may promise; the user's retrieval and decision task determines grouping, ordering, and surface contracts.

Keep engineering implementation details out of product framing: strip out framework, component, and table names — if no product insight remains, the point belongs in an engineering or architecture skill (`codebase-design`, `domain-modeling`).

## 5-Stage Mikka Design & Review Loop

This skill is Stage 1. Hand off UI, Figma, prototype, and UX-audit stages cleanly to private `mikka-hosted-ui` (`.hosted-ui/.agents/design-loop/` and `.hosted-ui/.agents/skills/`):

| Stage | Skill | Home | Question Answered |
| --- | --- | --- | --- |
| **1. Frame** | **`product-design`** (this skill) | Public `Mikka` | What should this surface be, what may it honestly claim, and what is cut? |
| **2. Specify UX** | `mikka-ux` | Private `mikka-hosted-ui` (`.hosted-ui/.agents/skills/`) | How should the interaction, tokens, states, and surface contracts behave? |
| **3. Prototype & Gate** | `mikka-design-prototype` / `figma-prototype-review` | Private `mikka-hosted-ui` (`.hosted-ui/.agents/skills/`) | Is the Figma/prototype API-real, low-load, benchmark-restrained, and implementation-ready (`PASS`/`FAIL`)? |
| **4. Audit Built UI** | `mikka-ux-audit` + `impeccable-audit` (+ [`mikka-zero-base-ui-review`](../mikka-zero-base-ui-review/SKILL.md)) | Private `mikka-hosted-ui` / Public `Mikka` | Does the rendered official build honor craft floor, cognitive load, provenance, and edge resilience? |
| **5. Code & PR Review** | [`deep-review`](../deep-review/SKILL.md) (+ [`merge-risk`](../merge-risk/SKILL.md)) | Public `Mikka` | Is the implementation diff independently verified, calibrated, and safe for `@Mergifyio queue`? |

## Select the Smallest Run Mode

| Mode | Finish Line |
| --- | --- |
| **Discover** | Real API Allowed-Claims Checklist, domain ground truth, user-model hypotheses, structural diagnosis |
| **Frame** | Discover + single mental model, view model, benchmark intersection, IA, early Distill/Clarify cuts, scoped buckets, open decisions |
| **Materialize** | Frame + written spec (`docs/design/` or requested path) and/or handoff brief for `mikka-design-prototype` / Figma |

Write repository files or prototypes only when requested. For any substantial run, read [`references/layer-model.md`](references/layer-model.md) and [`references/pattern-base.md`](references/pattern-base.md) in full before framing; for narrow questions, read the matching sections and state the checked scope.

## Step 1 — Ground Domain & Build the Real API Allowed-Claims Checklist

Inspect actual Mikka sources before proposing any element: `docs/design/glossary.md`, applicable `docs/design/decisions/`, real API routes (`app/api/`, `apps/api/`, `lib/`), Drizzle schemas (`drizzle/`), and live/documented upstream API payloads (e.g., GitHub, Linear, Composio).

Produce the **Real API Allowed-Claims Checklist**:

1. **Entities, roles, and states** — including domain variants the current screen omits (`P-04`). Verify Mikka's fixed domain rules: run settings belong to **Environment** (`workspace_environments`), not Project; Bots are Captains without Promote/Demote; creating a task records it while assigning a Bot wakes it; task states are workspace-defined while Needs you / Waiting are derived run states; thread root run ID, task ID, and execution run ID remain distinct.
2. **State obligations & terminal actor** — what each state obliges someone to do (`P-01`), and who closes the lifecycle (`P-12`).
3. **Action events** — the concrete business event each button produces (`P-02`). Verify the write endpoint exists.
4. **Nullable & absent fields** — mark every optional or external relation (unlinked task, unlinked thread, empty upstream check summary, missing labels/reviewers) and every concept Mikka explicitly does **not** have (`P-06`, red lines):
   - No permission-approval or consent cards (`2026-11-27-1615`, `2026-11-27-1720`).
   - Personal MCP servers never share to a workspace (`2026-11-27-1700`).
   - Personal and workspace model keys never share or move across boundaries (`2026-11-27-1740`).
   - PR merges use normal merge commits via Mergify only (`2026-11-29-1700`).

*Done when*: every proposed data point, status cue, and action maps to an observed schema/route/upstream field, or is explicitly tagged `❌ Not modeled` / `NEW`.

## Step 2 — Lock a Single Unambiguous Mental Model & User View Model

Translate domain truth into what the person came to retrieve or decide without turning storage tables or execution logs into navigation (`P-14`).

1. **Circumstance & lookup object** — complete in plain user language: *"When I open this, I came to find every ___ ; for each one I need ___ without another click; I use ___ only to filter or inspect provenance."*
2. **First-2-second Trunk Test** — verify one unambiguous answer to: *Where am I?* *What is the ONE primary action?* *Where does this action go?* (e.g., does a composer continue an existing `线程` or start a new one?).
3. **Glossary fidelity** — use Mikka's canonical words (`线程`, never `会话` or "Conversation"; avoid `对话` except `对话框`; group chats `群聊`).
4. **Evidence grading** — label every user-model claim `observed`, `reported`, or `inferred` so assumptions stay visible (`references/layer-model.md`).

*Done when*: top-level sections name user lookup objects (zero raw table/run/report nouns), every screen has one primary CTA, and zero mental-model conflicts remain between entry points.

## Step 3 — Run Majority-of-Top-Benchmarks Feature Intersection

Anchor scope and restraint against external reality before inventing controls:

1. Identify **≥3 top-tier benchmark products** for this surface (applying Mikka's pinned authority from `mikka-hosted-ui/docs/design/decisions/2026-11-27-1409-top-products-over-paid-blocks.md`: ChatGPT / Codex and Claude / Claude Code for chat, composer, approvals, status and errors; Capy for the right rail, tabs, sidebar work tree and task detail; Linear for issue/board semantics; plus domain peers via Mobbin or public product docs). Keep any competitor source internals strictly in private `mikka-hosted-ui/docs/research/`.
2. Build the intersection matrix:
   - **Keep**: capabilities adopted by the **majority** of top benchmarks, or explicitly requested by Alex.
   - **Cut / Challenge**: single-vendor gimmicks, heavy proprietary infrastructure widgets, and viewport-inappropriate controls (e.g., cramming a full review toolbar into a narrow split drawer).

*Done when*: every non-trivial module, tab, and toolbar control carries either majority-benchmark backing or an explicit owner decision.

## Step 4 — Early Impeccable Distill & Clarify Pruning

Apply simplification **before** Figma or code locks clutter in place:

- **Distill**: enforce **≤4 visible choices** at every decision cluster (1 primary CTA, 1–2 secondary, overflow in `⋯`); collapse secondary dimensions (chronology, run ledger, metadata walls) behind drill-down (`P-08`, `P-13`); cut decorative summary boxes and duplicate containers.
- **Clarify**: apply R-40 — cut every word, subtitle, and helper banner whose removal leaves the screen just as clear; replace vague verbs (`Manage`, `Review`, `OK`) with concrete outcome verbs; specify silent absence rather than explanatory "unavailable" banners when a capability does not apply in the current context.
- **Structural diagnosis**: name what is structurally broken regardless of taste (`P-04`, `P-05`, `P-07`); if no structural defect exists, state that honestly instead of manufacturing one.

*Done when*: every surviving control has a concrete outcome verb, every decision cluster holds ≤4 choices, and all pruned bloat is listed explicitly.

## Step 5 — Scope Honestly & Align Open Decisions

Sort every required capability into three domain-readiness buckets (`P-10`, `P-11`):

| Bucket | Meaning | Treatment |
| --- | --- | --- |
| `✅ Modeled & exposed` | Exists in backend and API today | Rearrange or surface directly |
| `⚠️ Modeled, not exposed` | Domain exists; needs route/query wiring | Low domain risk; validate engineering cost |
| `❌ Not modeled` | Absent from domain or upstream API | Red line — name explicitly with cost drivers; omit from v1 or mark `NEW` |

Prefer a coherent `✅ + ⚠️` slice that completes the full user job. Never ship a misleading half-slice or silently drop a `❌` capability — name every excluded item and why.

Surface only **shape-changing open decisions**, ordered by dependency, each with a recommendation, evidence, and consequence. Never ask the user for facts verifiable from the repo or APIs.

*Done when*: every capability is bucketed, every `❌` item is named with cost/risk, coverage gaps are stated honestly, and handoff to private `mikka-hosted-ui` Stage 2/3 (`.hosted-ui/.agents/design-loop/`) is unambiguous.
