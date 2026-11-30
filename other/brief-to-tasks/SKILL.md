---
name: brief-to-tasks
description: Turn a design brief, technical design, or agreed requirements into a source-backed, dependency-ordered implementation task list. Use to break a design into tasks, identify what can be built now, or prepare an implementation-ready backlog. Updates the existing plan or saves a Markdown checklist. Not for executing tasks, general to-do lists, or running a design interview by itself.
license: Apache-2.0
---

# Brief to Tasks

Produce a plan someone can implement without silently making product decisions. Make it easy to see what can start, what is blocked, what unblocks other work, and what evidence will establish completion.

Preserve the upstream foundations: inspect existing work, reuse before creating, prefer complete vertical slices, make outcomes verifiable, and order by dependencies, risk, and early visual feedback. Apply them to the actual system, including UI, services, domain behavior, tools, and assets where relevant.

## Scope and depth

1. Recover the requested endpoint: a short breakdown, a detailed implementation plan, or an update to an existing backlog. For a small feature, use a compact ordered checklist. For a full design, several subsystems, or an implementation-ready handoff, read [the detailed plan format](references/detailed-plan.md).
2. Treat this as planning. Writing the requested planning artifact is in scope; implementation, creating issues or Codex tasks, starting goals, commits, publication, and deployment require authorization from the user's request. If those actions are already requested, finish the planning part and continue under that authorization; do not add a new approval pause.
3. Keep current instructions and explicit decisions above historical habits and this format. Do not turn one project's stack, release gate, live-test policy, or coordination scheme into a universal rule.

## Establish the source of truth

1. Start with the user-named design and the current conversation. Read applicable `AGENTS.md`, repository lessons, the owning specification, settled decisions, and relevant open-question or task records. Recover prior answers and explicit deferrals before asking anything again.
2. Locate an existing authoritative task file or backlog before creating another. `.design/<feature>/DESIGN_BRIEF.md`, nearby information architecture, and design tokens are useful conventions, not required inputs. A technical design or the conversation may be the brief. Resolve multiple plausible briefs from scope and references, not modification time alone; ask only if the ambiguity materially changes the plan.
3. Inspect the relevant implementation and its actual callers, integration boundaries, shared components, assets, dependencies, and checks. Confirm the actual editing and publication checkouts and relevant revision; do not assume they contain the same prerequisites. For migrations, capture the ordinary legacy user journeys from source before allocating preservation work, distinguishing approved changes from regressions. Keep inspection scoped to this design and the project's actual stack.
4. Distinguish **confirmed requirements**, **observed implementation**, **proposals**, and **open decisions**. A specification does not prove code exists; a class or component name does not prove behavior works. Mark unavailable or stale evidence and propose a bounded investigation only if it affects implementation.
5. Identify what can be reused as-is, modified, or created. Give already satisfied requirements a source/evidence reference rather than another implementation task. Existing behavior that still needs verification may warrant a verification task, not a rewrite.
6. Check the few assumptions most capable of invalidating execution: actual target version/protocol/data contract, required existing behavior, tools, and permitted verification environment. Use inspections or bounded probes within the request's authorization; otherwise make the unresolved prerequisite and its first permitted check explicit. Distinguish readiness to implement offline from verified target compatibility. Record this in the existing plan, not a separate readiness document or approval gate.

## Break down the work

1. Group a large design by meaningful capabilities or subsystems, then split each into reviewable outcomes. Keep task lists flat within each group. Each task should fit one focused work session or reviewable change; split larger tasks at real behavior or ownership boundaries, without inventing time estimates.
2. Prefer vertical slices that connect the necessary layers for one observable result. Bring the first ordinary journey through the actual shell or integration forward so it can expose wrong assumptions before the remaining work depends on them. Include relevant interactions, loading/empty/error states, accessibility, styling, and verification together; do not postpone them to a final polish phase.
3. Allow a shared prerequisite or technical walking skeleton when it has a concrete consumer and demonstrable result. Starting the selected engine and proving a local interaction is useful; creating empty folders or speculative infrastructure is not. Technical probes must not become unapproved gameplay, product, or architecture decisions.
4. Give each task a stable ID when dependencies or later tracking need one. Reuse the project's IDs and status vocabulary. Do not renumber surviving tasks during revisions, silently reuse retired IDs, or manufacture an epic/story hierarchy for a short checklist.
5. For every task, make these facts clear, inline for a small task or as a task card for detailed work:
   - **Outcome and source:** the observable behavior or deliverable and the requirement, decision, or design section it satisfies.
   - **Change:** what is reused, modified, or created; relevant existing files, components, or seams. Label proposed paths as proposed.
   - **Prerequisites:** exact task/decision IDs or an explicit external condition; say none when there are none.
   - **Done and verification:** concrete acceptance criteria and the smallest useful check, including material failure behavior and the relevant target, entrypoint, and starting state. State required evidence and unavailable verification separately; unperformed checks have not passed.
6. Add contracts, ownership boundaries, migration/compatibility handling, rollback, and documentation changes when the task actually needs them. Read current interfaces before defining replacements. Do not select missing product semantics, formulas, limits, or release exclusions just to make a task look executable. Detail blocked tasks only as far as the source supports: an export or interface decision does not automatically settle content scope or another subsystem's ownership. Identify additional material questions instead of implying that one known gate resolves every unknown; leave routine implementation choices to the implementer.
7. For a full breakdown, account for every in-scope requirement: task ID, already satisfied with evidence, blocked by a named question, or explicitly deferred with its reason. A proposed deferral remains a proposal until selected. No silent scope cuts or invented work to fill a template.

## Decisions, dependencies, and order

1. Keep unmade decisions visible. A blocked task names the unresolved choice and the tasks it prevents. Ask only consequential questions that cannot be answered from existing material; keep them numbered and dependency-ordered. Use `grill-me` when the user requests an interview, rather than forcing an interview before every draft.
2. Block only affected work. Find useful slices that do not depend on the unknown. Conversely, a mock, placeholder, or candidate formula cannot close a dependency on real behavior. When the user delegates decisions, make reasonable choices within that delegation and record them as agent-made decisions with their reasons.
3. Order actual prerequisites first. Among ready tasks, favor risk reduction and work that unlocks several others; for visual work, establish the agreed aesthetic early through a representative usable slice. Avoid a universal Foundation / UI / Interactions / Polish waterfall.
4. Distinguish hard dependencies from preferred sequencing. Validate dependency IDs and look for missing references, self-dependencies, and cycles of any length. Explain and repair a false planning dependency from evidence; do not invent an architectural decision to break a real cycle.
5. Show a brief **ready now / next / blocked / deferred** overview when it aids navigation, including the most useful unblockers. Readiness is about prerequisites and constraints, not permission to start executing. Derive this view from task records so it stays consistent.
6. Name parallel candidates only when their prerequisites and interfaces are settled and their edits do not conflict. Shared-file or integration ownership belongs in a detailed handoff where relevant. A planning diagram does not authorize launching agents or separate tasks.
7. For unattended or overnight work, make milestones agent-owned implementation/check/repair loops, with no added human check-ins or signoffs. If the user is unavailable, leave genuinely unresolved decisions for the next handoff, block only dependent work, and identify the next independent ready task. Keep approved outcomes and safeguards fixed while allowing evidence-backed changes to technical sequencing and implementation details within scope.

## Match proof to the outcome

1. Separate planned work, implemented work, and verified outcomes. Keep source/build checks, behavioral checks, live runtime, deployment, and visual acceptance distinct when those distinctions matter. A passing build, generated artifact, or startup log cannot stand in for the behavior the task promises.
2. Use realistic production behavior and plausible failures at actual boundaries. Inspect what fixtures change before the user's first action: automatic expansion, preloaded state, or disabled native hosts can hide the promised behavior. Match the check to the actual entrypoint and normal starting state where these matter. Reuse relevant checks; add a focused regression only when warranted, without default coverage targets, exhaustive fake scenarios, or a new framework.
3. Respect the project's allowed verification. If live writes, external systems, or UI control are disallowed, use permitted checks and keep the required outcome unverified where evidence is unavailable; do not lower acceptance to match the fixture or add an approval step for prohibited verification.
4. Define completion for the requested deliverable. A design task can be complete when its artifact is reviewed; that does not make the designed feature implemented. A bounded local feature need not pass production release gates unless delivery to production is part of the request.
5. Include affected documentation and task-status reconciliation in completion where needed. Reuse the canonical record; do not generate a new ledger or reporting system merely because the task is large.

## Save and hand off

1. Update the authoritative task artifact in place when requested. Preserve stable IDs, user-authored context, explicit deferrals, and valid evidence. Reconcile stale status against current facts; explain material corrections rather than silently marking work complete or rebuilding the plan from scratch.
2. Honor the requested output format and location. Otherwise save a Markdown task list beside the owning design; use `.design/<feature>/TASKS.md` when that is already the project's convention. For a conversational breakdown, answer there without an unsolicited file. Never overwrite a task file belonging to another feature.
3. Lead with the recommended first task or the decision that actually prevents a start. Keep choices numbered. For a detailed plan, put the outstanding-question register at the literal bottom and link blockers to it from tasks; record "None" when it is empty.
4. Review the plan for uncovered requirements, duplicated work, unsupported decisions, invalid dependencies, and verification that could pass while the promised result fails. Where independent acceptance review is warranted, give it the approved requirements, integrated artifacts, and verification setup; do not add a reviewer or human gate to every task. Use a table or diagram only when it helps inspection, and do not require an unavailable `/design-review` command.

## Compact example

Use this shape for a small change; expand only where the handoff needs more detail.

```markdown
# Tasks: Case list filtering
Source: approved case-list design, section 2. Status: planned.

- [ ] **T01 - Filter the existing case list.** Modify CaseListView and reuse its search input and empty-state component. Preserve the selected status while typing; clearing the query restores all matching cases. Depends on: none. Done: matching, no-results, and clear behavior work by keyboard. Verify with the existing filter check and a visual/keyboard review.
- [ ] **T02 - Persist the selected filter.** Blocked by Q01; depends on T01. Modify the existing settings path after persistence scope is selected. Done/verify: the chosen restore behavior works without changing unrelated settings.

Ready now: T01. It unblocks the list behavior needed by T02; Q01 still gates persistence.

## Outstanding questions
1. **Q01 - Persistence scope:** should the filter last for this session or survive restart? Blocks T02 only. Recommendation: session-only if no return-to-work requirement exists; restart persistence adds saved-setting behavior.
```

---

Adapted for TaF on 2026-09-16 from Julian Oczkowski's [brief-to-tasks](https://github.com/julianoczkowski/designer-skills/blob/c259656c76d9758d7ead46b0d2f125cbe84f8665/brief-to-tasks/SKILL.md), revision `c259656c76d9758d7ead46b0d2f125cbe84f8665`. Modified to support source-backed planning, partial readiness, stable dependencies, owner decisions, and proportionate evidence. Original [Apache-2.0 license](LICENSE) retained.
