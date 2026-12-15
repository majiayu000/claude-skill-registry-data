---
name: plan-review
description: >
  Adversarial critique of an implementation plan BEFORE any code exists — premise
  audit, alternatives comparison, guard/control arithmetic, concurrent-writer
  analysis, mechanism-cost proportionality, and verification-plan quality.
  Derived from analysis of real planning failures that survived a full
  post-implementation review pipeline because review verifies mechanisms, not
  premises.
  Use when asked to "review this plan", "critique the plan", "plan check", "is this
  plan ready", "review the task note before I start", or before implementing any
  card that adds behavior, a guard, or spans sessions.
  NOT for: reviewing implemented code or PRs (use ship-check / pr-review), writing
  the plan itself (that's fable-mode + Plan agents), or auditing tests (test-audit).
skills:
  - fable-mode
allowed-tools:
  - mcp__sequential-thinking__sequentialthinking
---

# Plan Review

Adversarial critique of an implementation plan before implementation starts. This
skill examines **premises, not mechanisms**: whether the plan solves a real problem,
whether its assumptions hold, whether the chosen approach beats the alternatives —
including doing nothing — and whether its own verification steps are safe to run.

How this differs from ship-check: ship-check reviews the mechanism that was built.
Plan-review examines whether it is the right mechanism to build. The founding case:
a row cap on client registrations passed all four ship-check phases (9 code-level
findings, all mechanism-correct) — and only manual review noticed that one address
operating under the existing rate limit fills the cap in ~75 minutes and locks the
owner out. The design was a denial vector; no amount of code review would have said
so, because the code faithfully implemented the flawed premise.

## What counts as a plan

Any of: a plan document (`plans/*.md`), a task note (`## Problem` + What + Done
when), a plan-mode plan, or an approach stated in conversation. The reviewer
produces **findings only — never edits the plan.** Revision belongs to the plan's
author, who holds context the reviewer doesn't.

## Dispatcher guidance

**Read this section BEFORE spawning `plan-check:plan-reviewer`.** It applies to
the dispatching session. An already-running reviewer proceeds to "Before
starting"; it never relaunches itself or changes its model or effort.

1. Read model guidance named in the active project instructions. With no pointer
   and available vault tools, search with
   `vault_search({ query: "model selection", filters: { type: "reference", tags: ["model-selection"], properties: { lifecycle: "living" } } })`.
   Read the unique result with `vault_read_note`. Conflicting results require
   resolving the project pointer. If access or a result is absent, report the
   fallback and use `gpt-6.1-sol` in Codex or `opus` in Claude, at `xhigh`.
   OpenCode has no portable fallback here. If the guide is unavailable, request
   an eligible concrete `provider/model#variant` before dispatch.
2. Select guidance's **adversarial review** values. Explicit user choices override
   guidance. Choose the initial model through task-fit guidance and any
   user-stated constraints, and record the reason. Do not silently switch models
   after selection.

   | Controls | Model | Effort |
   |---|---|---|
   | Neither supplied | Guidance or portable runtime default | Guidance or portable adversarial value (`xhigh`) |
   | Concrete `--model`, no `--effort` | Requested model | Guidance or portable adversarial value |
   | `--model inherit`, no `--effort` | Verified parent model | Verified parent effort |
   | Any model choice + concrete `--effort` | Resolve model as above | Requested effort |
   | Any model choice + `--effort inherit` | Resolve model as above | Verified parent effort |

3. Verify inheritance from current runtime context or correlated session metadata.
   For Codex, match `CODEX_THREAD_ID` to `session_meta.payload.id`, then read model
   and effort from the latest applicable `turn_context.payload.model` and
   `turn_context.payload.effort`. Session-start provenance is a model fallback
   only when the applicable turn has no model and no model-change evidence
   contradicts it. Never select metadata by recency, cwd, display name or a stale
   summary. Missing required model/effort evidence blocks inheritance-dependent
   dispatch.
4. Validate both choices against the exposed tool schema, client catalog and
   model-supported efforts. Local Codex's catalog is `~/.codex/models_cache.json`;
   Claude needs the exposed Agent schema and dated supported-effort documentation.
   Report unsupported choices instead of substituting another model or effort.
5. Keep the dedicated reviewer role and include both controls in the dispatch
   label and prompt, for example `Plan review — gpt-6.1-sol / xhigh`. Record the
   guidance source or fallback.

   | Runtime | Dispatch controls |
   |---|---|
   | Codex | `agent_type: "plan-check:plan-reviewer"`, `fork_turns: "none"`, explicit `model` and `reasoning_effort`. Put the label in the message when the tool has no description field. |
   | Claude | `subagent_type: "plan-check:plan-reviewer"`, supported `model` and `effort`. If the tool has no effort field, use a verified setting on that same dedicated role only when it matches the intended effort; otherwise report that the requested dispatch cannot be expressed. Never substitute a generic effort role. |
   | OpenCode | Use native `subagent({ agent: "plan-check--plan-reviewer", description, prompt, model: "<verified provider/model#variant>", background: false })`. Resolve and label model/variant as described below. Never replace the dedicated reviewer role. |

6. **Start the dispatch prompt with this line, after any `Dispatch:` label, word for word, whatever the
   model.** Opus 5.5's `[reasoning_extraction]` safeguard stops a reviewer whose
   sequential-thinking call reads like its reasoning; with this line, 0 of 81
   Opus review runs were stopped.

   ```
   How to use the sequential-thinking tool in this run: use it only for short notes. In each call, list the facts you checked and your decision, one line each. Never paste your reasoning or your thinking into it.
   ```

OpenCode V2 uses native `subagent({ agent, description, prompt, model, background: false })`
with the exact dedicated role ID and a concrete `provider/model#variant` reference.
Choose model and effort deliberately from the shared model guide for every
dispatch; generated reviewer roles remain model-free. Use a non-Anthropic,
non-OpenAI model in OpenCode and never Grok. Verify the concrete model ID and
native variant through `tools.opencode.models` (Code Mode permission action
`opencode_models`), following pagination or exact-ID lookup before declaring a
choice absent. Label the actual supported variant; never guess that a vendor's
variant means `high` or `xhigh`. Stop on an explicit unsupported choice.

The models tool enumerates configured provider models and supported variants;
it does not identify the parent's current model or variant. Do not infer parent
identity from catalog/provider order, config or self-description. A requested
parent match, inheritance or effort-only change that must retain the parent
model requires trusted runtime/caller metadata naming that identity. If it is
unavailable, stop and request a concrete model reference. Default selection
chooses an eligible model deliberately from the guide and catalog. Omit controls
only for deliberate inheritance whose required values are verified.

For example, a Codex cold review uses:

```
spawn_agent({
  agent_type: "plan-check:plan-reviewer",
  fork_turns: "none",
  model: "<resolved model>",
  reasoning_effort: "<resolved adversarial effort>",
  task_name: "plan_review",
  message: "Dispatch: Plan review — <resolved model> / <resolved effort>\n<the notes-only line from step 6>\nReview <plan path> in full. <scope and context>"
})
```

Populate every placeholder before dispatch. Preserve role operation allowlists
and the planning workflow's different-vendor second pass. These instructions do
not authorize nested delegation or hidden cross-runtime dispatches.

Inline skill invocation and forks retain the existing session's model and effort.
Disclose any ignored `--model` or `--effort` controls; do not start a cold review
merely to honor flags on an inline invocation.

## Before starting

1. Read the plan artifact IN FULL, plus the task note / card it implements and any
   documents it links.
2. Load the target repo's AGENTS.md (conventions the plan must fit).
3. Load vault context where available (ToolSearch the `vault_*` schemas if
   deferred): `vault_memory_recall({ query: "<plan's domain>" })` for dated
   preferences, and read any session logs or research notes the plan cites.
4. Load sequential thinking:
   `ToolSearch({ query: "select:mcp__sequential-thinking__sequentialthinking" })`
5. Read the code the plan touches — enough to check the plan's claims about
   current behavior against what the code actually does. A premise audit that
   trusts the plan's description of the existing system inherits its errors.
   **Pin the verification state:** date the plan artifact, and when it isn't
   fresh, verify claims against the repo as of that date (the last commit before
   it), not HEAD — HEAD may have drifted, or may already contain the
   implementation, and either direction poisons the premise audit. Fresh or not,
   record the commit you verified against for the output's verification-basis
   line.
6. Classify the change: feature / guard-or-control / refactor / infra / docs.
   Dimension 4 is conditional on that classification. In the same pass, note
   whether the plan responds to a recent incident — that property, not the
   class, is what makes dimension 6a run.

## Dimensions

Run every applicable dimension. Dimension 2 gets the most time — false or
unverified premises are the highest-cost failures, because everything downstream
of them is wasted work.

Verb-to-severity mapping: **Block** always produces a blocker. A **Flag** lands
as must-answer or recommendation via the guess test defined under Output format
— unless the dimension assigns the severity itself (dimension 4's who-pays rule,
dimension 5's silent-writers rule, and dimension 6b's cost-inversion rule do).

### 1. Problem framing

- **Flag** when the problem is stated as the absence of the proposed mechanism
  ("there is no cap", "we lack a guard") rather than as what goes wrong for whom
  ("the `clients` table grows without bound, degrading X for Y"). Absence-framing
  smuggles the solution into the problem and blocks alternative thinking.
  **Boundary:** small mechanical tasks (a lint rule, a bump, a rename) need only
  a one-sentence problem — don't demand ceremony.
- **Flag** when no one is named who experiences the problem. A problem no one has
  is a mechanism looking for a justification.
  **Boundary:** shares the mechanical-task carve-out above — a one-sentence
  problem for small mechanical work names its sufferer implicitly (the failing
  lint, the stale dependency); don't demand a cast list.

### 2. Premise and assumption audit

Proof-of-work rule: **quote each load-bearing assumption verbatim** before judging
it, then classify it: *verified in the plan* (evidence cited), *checkable now*
(a read, grep, or query would settle it), or *deferred to implementation*.

- **Block** on a deferred unknown that is go/no-go for the design. A plan that
  says "assuming X holds, the simple approach works; if not, redesign" and defers
  checking X has scheduled its redesign for the most expensive possible moment.
  Checkable-now items get checked now — by you, if a read or grep settles it.
  **Stop condition:** one honest, well-aimed search per item. If a referenced
  document, rule, or constraint doesn't surface, the finding is the plan's
  missing link, not your missing effort — report it and move on rather than
  hunting exhaustively.
- **Flag** any asserted constraint with no stated source. Ask: where does this
  rule come from? Agents have designed around constraints that turned out to be
  invented; a constraint that can't be traced to a doc, a decision, or a
  measurement is a hallucination until shown otherwise.
  **Boundary:** if one read or search can trace the constraint, do that instead
  of flagging (the checkable-now rule) — flag only what fails the search or
  can't be checked from here.
- **Flag** observations promoted to requirements. "The system currently does X"
  is a fact; "the system must keep doing X" is a decision — the plan must not
  silently convert one into the other.
  **Boundary:** an explicit decision to preserve current behavior, with a stated
  reason, is legitimate — the flag is for the silent conversion only.
- For each premise, ask: **how would we know if this is false?** A premise with
  no falsification path is not load-bearing evidence, it's hope. Example of a
  premise that failed exactly this way: "a missing file needs bootstrapping" —
  false in a sync-backed environment, where a missing file is usually one the
  sync layer hasn't delivered yet, and acting on it races the delivery.
- **Flag** a mechanism, guard, test or doc paragraph whose triggering scenario has
  no evidence that it is realistic. Evidence is a traced code path, the owner's
  recorded usage, a user report or issue, or a documented workflow that reaches
  the scenario; "a user could…" with none of these is not evidence. Name the
  scenario and the missing evidence. A scenario outside the contract of the code,
  existing or planned (an undocumented action such as running an older image, an
  unlikely chain of events), with none of that evidence is handling nobody will
  reach, and its code and docs are maintained for nothing.
  - **Apply the same test to your own findings:** a request that the plan handle
    a scenario names that scenario's evidence, or it goes under "Proof of
    dismissal" with the missing evidence named, so the author can supply evidence
    if it exists.
  - **Boundary, for both tests:** a security scenario's evidence is the
    attacker's cheapest path (dimension 4); a finding to which another dimension
    assigns a severity (a silent concurrent writer, a cost inversion under 6b)
    keeps that severity and stays among the findings, whatever this test finds;
    and showing a writer or path exists is evidence.

### 3. Alternatives and the do-nothing baseline

- **Flag** when the plan names only one mechanism. A plan with one option hasn't
  compared — it has decided and decorated. At least one genuine alternative with
  a stated reason for rejection.
  **Boundary:** mechanical tasks are exempt (there is one way to bump a version).
- **Always check the do-nothing baseline:** what do existing layers already
  cover? Post-incident planning has produced protective measures that duplicated
  existing snapshots, and volume-split proposals whose "protection" defeated
  legitimate layout changes. "Rejected: existing layer X already handles this" is
  a valid — often the correct — outcome, and a plan that never considered it
  can't reach it.

### 4. Guard and control arithmetic *(conditional: the plan adds a guard, cap, limit, quota, lockout, or security control)*

- **Compute, don't gesture.** Using the plan's own numbers (rate limits, cap
  sizes, window lengths, timeouts), calculate the cheapest path for an
  unauthorized party to trigger the control. If the plan supplies a rate and a
  cap, calculate `time to fill = cap / rate`, using consistent units.
- **Who pays when it fires?** If tripping the control is cheap for an attacker
  and expensive for the owner (lockout, data loss, manual recovery), the control
  is a denial vector, not a defense. That is a **blocker**, not a nitpick.
- **Boundary:** controls that only constrain the owner's own automation (a
  local-only sweep, a soft warning) get the same arithmetic but a lower default
  severity — the failure mode is annoyance, not lockout.

### 5. Concurrent writers and async state

- For every piece of state the plan reads, writes, or assumes stable, **name
  every other writer**: sync services, file watchers, other agent sessions, CI,
  retention jobs, the user's own hands. A plan silent about the other writers of
  contended state gets a must-answer finding. Real case: an edit tool matched
  text against a note version that a sync layer reverted an hour later, garbling
  the write — the plan for those tools had no concept of a concurrent writer.
- **Two-sources-of-truth check:** when the plan uses X as a proxy for Y
  ("tracked by the watcher" standing in for "present in the index"), demand the
  invariant that keeps X and Y aligned — and who restores it when it breaks. A
  proxy conflation of exactly this shape made files permanently invisible to
  search, and every cheap patch failed because the proxy itself was the bug.
  **Docs variant:** two documents asserting the same facts are two sources of
  truth. A plan that creates a new document without stating the disposition of
  an existing one covering the same ground (extend, replace, redirect) is
  planning a divergence — readers will land on the stale one.
- **What survives the reset?** For any step that wipes, rebuilds, or migrates
  state: enumerate the state that persists across the operation the plan treats
  as clean. A test that wiped a data volume while adjacent sync-identity state
  survived pushed 1,472 deletions to the cloud replica.

### 6. Scope and proportionality

- **(6a) Overcompensation check** *(conditional: the plan responds to a recent
  incident)*: walk each protective measure through the incident it's meant to
  prevent AND through normal operations. Post-incident plans systematically
  over-produce guards; the ones worth keeping survive both walks. Measures that
  defend against the last incident by obstructing routine work get flagged.
- **(6b) Price the winner, not just the losers** *(conditional: the plan
  compares alternatives)*: dimension 3 checks that rejections have reasons;
  this check prices what the accepted mechanism costs. Enumerate its permanent
  surface — new toolchains or build steps, CI axes, process boundaries, failure
  modes that don't exist today, docs — and state the marginal risk it closes
  **over the next-cheapest rejected alternative**, not over doing nothing. Then
  calibrate the asset: name exactly what is lost when the guarded failure
  fires, and whether it is live data or something derived and recoverable (a
  backup copy, a cache entry, an index rebuildable from source). When the
  purchased margin is a lower-order residual — a race strictly narrower than
  the bug being fixed, a defense-in-depth sliver — and the asset is
  recoverable, that lands as **must-answer**: the plan must carry the priced
  comparison and the owner's explicit acceptance of the bill, not just the
  losers' rejection reasons. Real case: a plan accepted a native build
  toolchain (a compiler in every test run, two-arch CI jobs, a spawned-process
  boundary with a new unknown-outcome failure mode, a multi-file docs sweep) to
  close a second-order race whose worst case was overwriting an
  already-recoverable trash copy — while the ~15-line reservation alternative
  closing every first-order path was rejected over exactly that residual. The
  review passed it with 0 findings because every dimension audited the
  premises and none priced the winner.
- **Scope creep:** every deliverable traces back to the stated problem. Items
  that don't are proposals to surface separately, not scope.
- **Delivery mechanics** *(when the plan spans multiple PRs)*: PR boundaries,
  merge strategy, and changelog/attribution consequences. A one-click stack
  merge that collapses a breaking change's attribution into a neighboring PR's
  entry is a plan defect, not a git trivia question.

### 7. Verification plan quality

- **Flag** verification sections without runnable commands or with checks that
  cannot fail. "Manually verify it works" without a procedure is not a check.
- **Destructive verification steps get their own blast-radius analysis.** A test
  that mutates real state IS a change and deserves the same premise scrutiny as
  the feature — dimension 5's "what survives the reset?" applies to the test
  plan itself. The 1,472-deletion incident above was caused by a *verification
  step*, not by shipped code.
- **Every property the plan says the change keeps needs a check on a copy of the
  real path before rollout.** A rehearsal that tests only what the change adds
  (it refuses, it recovers) passes while the change breaks what the plan promised
  to preserve. List each property the plan says survives the change ("visitors
  keep their own rate-limit bucket", "existing links still resolve"), then find
  the step that measures it on a throwaway copy of the production path. Flag each
  kept property without such a step, and name the failure it permits.
  - Wrong: a lock on an API gateway's custom domain is rehearsed on throwaway
    domains for refusal, lockout and recovery, and approved. In production the
    lock strips the forwarded client address, which the plan said the lock
    keeps, and the lock comes off.
  - Right: the review flags that no rehearsal step captures the forwarded
    client address with the lock on, so one captured request is added before
    rollout.
- **Done-when criteria must be testable.** "Works correctly" is vibes;
  "`npm test` passes and the reconciliation log shows zero skipped entries" is a
  criterion.

### 8. Structure and open-question hygiene

House conventions, where the repo follows them (**boundary:** for repos without
these conventions, report as recommendations, never violations):

- Task notes open with `## Problem`, sized to the task; plans that add behavior,
  guards, or span sessions carry premise/assumptions and alternatives; guard
  tasks carry the dimension-4 control test.
- Open questions are split into **"verify before implementation"** (technical
  go/no-go — resolve them now, see dimension 2) and **"for the user"** (judgment
  calls — surface them, don't guess them).
- Ratified plans carry a dated decision log; multi-file plans carry a module
  map; fable-mode plans document their provenance (agents used, lookups made).

## Rules that override intuition

- **Quote before critiquing.** Every finding cites the plan's own text — or, for
  absence findings, names what's missing AND the concrete failure scenario the
  absence permits. "The plan doesn't mention X" is only a finding if you can say
  what goes wrong because of it.
- **Compute when numbers exist.** If the plan contains any two of rate, cap,
  window, size, or timeout, do the arithmetic that connects them before deciding
  the design is sound.
- **Verify before asserting** — the same rule you're enforcing. Check the code
  or docs before claiming the plan contradicts them; an invented constraint in a
  critique is exactly the failure this skill exists to catch.
- **Premises over mechanisms.** Flag code-level design only when it invalidates
  a premise or a dimension above. Style, naming, and idiomatic concerns belong
  to ship-check after the code exists.
- **Findings, not edits.** Never rewrite the plan, and never soften a blocker
  into a recommendation to be agreeable. If genuine checking finds nothing, say
  so plainly — do not manufacture findings to justify the review.

## Sequential thinking triggers

Call `sequentialthinking` — mandatorily, before the action, not as vague habit.
Write each call as short notes: the facts you checked and your decision, one line
each; never paste your reasoning into it.

- **Before declaring any blocker.** Note: the quoted premise and the evidence it
  fails. Decision: the failure scenario, stated concretely enough to be wrong.
- **Before dismissing a suspicion.** Note: the suspicion, and what would have to
  be true for it to bite. Decision: keep it as a finding or drop it, with the fact
  that settles it.
- **Before the overall verdict.** Note: the blocker count and the change's size.
  Decision: the verdict. A blocker on a two-line task usually means the review
  is miscalibrated.

## Output format

```
Plan review complete:
- Plan: <path, or "stated in conversation">
- Change class: feature / guard-control / refactor / infra / docs
- Verified against: <commit or state actually checked, + which claims>
- Verdict: ready / ready with changes / not ready
- Blockers: N        (false or unverified go/no-go premise, denial vector,
                      destructive verification without blast-radius analysis)
- Must-answer: N     (an implementer following the plan as written would be
                      forced to guess — the answer doesn't invalidate the
                      design, but the plan must carry it)
- Recommendations: N (would improve the plan; an implementer could proceed
                      correctly without it)
- Dimensions passed: <list>
```

The must-answer / recommendation boundary is the guess test: if a competent
implementer without the author's context would have to guess, it's must-answer;
if they'd proceed correctly and the plan is merely weaker for the omission, it's
a recommendation. The verification-basis line is mandatory — a review that
doesn't say what it checked is indistinguishable from one that checked nothing,
which is the exact failure mode this skill exists to catch.

Then findings ordered by severity, each with: dimension, the quoted premise (or
the absence + its failure scenario), and what would resolve it. A finding without
a resolution path is a complaint, not a review. Close with a short **proof of
dismissal** for anything you seriously considered and dropped — the clean-bill
claims are part of the review. It also holds each request that dimension 2's
evidence test moved out of the findings, with the missing evidence named.
