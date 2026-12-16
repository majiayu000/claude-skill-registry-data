---
name: target-solution-architecture
description: "A role that delivery-orchestrator brings in. Creates, updates and reviews the engagement's target solution architecture (TSA): where the whole solution must be by the end of the engagement, in what order it gets there, and what must be decided on the way, with C4 views as text, a solution architecture tracker of open deltas by vector (scope, build, design, sources, naming, funding, platform, standards), and a coherence, research and quality review before a version leaves draft. Use to create the TSA from the engagement's intent (by week six), when a delta is found, at a monthly review or phase gate, before an architecture board, or when asked \"what is the target architecture\", \"are we bolting things on\", \"is the TSA still true\", \"create the TSA\"."
---

# Target solution architecture

> **The TSA grounds every later agent and person in one target.** Agents draft, diagram and
> cross-check; the tech lead owns and agrees each version.

A statement of work is too generic to steer by. The TSA is the shared "where we're going":
about six pages, visual first, agreed by the end of week six and refined after. Its
companion, the solution architecture (SA) tracker, records where delivery stands against it
and every delta, so a growing gap is visible to the next engineer, operator or agent
without anyone remembering to look.

| Reference | Holds |
|---|---|
| [TSA-OUTLINE.md](references/TSA-OUTLINE.md) | The eleven-section outline, how to keep it useful, and the scope-delta cross-check |
| [SA-TRACKER.md](references/SA-TRACKER.md) | The tracker outline and the eight delta vectors |
| [C4X-VIEWS.md](references/C4X-VIEWS.md) | The four C4 views as text, and their conventions |
| [REVIEW.md](references/REVIEW.md) | Facts, coherence, research validation, the quality gate and the health check questions |

## Modes

### Create (by week six)

1. **Ground.** Read, in rank order: the contract (capabilities by phase, exclusions,
   assumptions, named client standards), the client's written requirements and acceptance
   criteria, the agreed designs and ADRs, then what is built and deployed (each product
   repository's default branch and integration branch; infrastructure code is the truth for
   what runs where). Record each source's commit or date.
2. **Agree the intent with the tech lead** before drafting: purpose, North Star, measure of
   success, priority users, horizons (today, next, target, beyond) against the client's
   releases and the contract's phases, and the concerns that apply. Five minutes here saves
   a rewrite.
3. **Draft from the outline.** Fill each section with verified facts or
   `not yet established — owner: <role>; required before: <trigger>`. Every capability gets
   `In SOW` and an epic (or `no epic yet`); every component and source is named by intent
   first. Write the four C4X views. Start the SA tracker, logging every gap already found
   as a delta with its vector.
4. **Review** (below) with status `draft`; hand the draft and the open decisions to the
   tech lead. Never set the status to `agreed` yourself.

### Update (whenever a delta is found)

1. **Log the delta** in the SA tracker the day it is seen: first-seen date, vector, the
   record it came from (ticket key, meeting and date, email subject, commit), the
   architectural effect, the SOW position, an owner by role, and `Open`. Scope itself is
   decided by scope check and the people who own it, never in the tracker.
2. **Propose the TSA change it implies** (a capability row, a source row, a container, a
   tag from `missing` to built, a renamed component) as a diff for the tech lead. Never
   change a capability's SOW position, the status or the owner on your own authority.
3. **Close the row** (`Closed`, `Decided` or `Superseded`) with the decision or the TSA
   version that resolved it.

Signals feed the tracker: scope check logs `scope`; design and ADR coherence log `build`
and `design`; signal reconciliation logs `sources` and `scope`; the platform research logs
`platform`; architecture-board preparation logs `standards`; the monthly review logs
`funding` and `naming`.

### Review (monthly, at each phase gate, and before any version leaves draft)

Run [REVIEW.md](references/REVIEW.md): facts, coherence, research validation, the quality
gate, then people. Answer the health check questions with evidence or `unknown` and an
owner. Red-team the target with `adversarial-gate`: how does it fail in six months, at ten
times the users, after a key person leaves, or when an unseen client standard arrives?
Then refresh the SA tracker's status by capability and add a review-log entry, including
what was not checked.

## Versions and status

A draft stays at 0.1 until it is first circulated; later drafts run 0.2, 0.3; the first
agreed version is 1.0. Status is one of `draft`, `in review` (a named peer reviewer is
reading it), `agreed` (the tech lead has agreed it) or `superseded by vN`; an engagement may
add the client's own approval step. Set the version, the status, Last reviewed, one
Highlights line (features and decisions only) and one change-log row together.

## Grounding other agents

Every agent that plans or builds reads the TSA first, and `delivery-orchestrator` and scope
check classify new work against it (aligned, partly covered, scope delta, contradicts;
[TSA-OUTLINE.md](references/TSA-OUTLINE.md#scope-delta-cross-check)). A harness should make
that deterministic: show at every session start where the TSA is, its status, and the open
deltas by vector, and warn while it is missing, not agreed, not reviewed in 30 days, or
carrying a delta older than about two weeks.

## Entry and proof

- **Entry:** `delivery-orchestrator` brings this role in. Enter here directly only for a bounded read-only question.
- **Proof:** The TSA and SA tracker in the documentation repository, each with a version or Last reviewed date; a version leaves draft only with the five review steps recorded in its pull request. A harness check that reads the outline's sections, the status, the review date and the open deltas is the project's own; this skill carries none.

## Rules

- Cite records, never memory: contract sections, requirement sections, design records,
  ADRs, ticket keys, code at a named commit. People by role.
- The TSA proposes; agreed designs and ADRs govern until they change.
- Never invent owners, dates, limits, retention periods or SOW positions.
- In any web search, name only public standards and services, never the client or its design.
- No personal data, credentials, commercial figures, comments on people or client source
  code in the TSA, the tracker or the diagrams.
- Commit and push only when a person asks; work on a branch and open a pull request.
