---
name: planning-agent-work
description: Create or revise an implementation plan for agents. Turn a request or design discussion into a schedule, self-contained worker handoffs, model choices and a coordinator prompt in plan/<name>/. Use for work breakdown, dependencies and preparing a fresh session to implement the plan. Skip execution of an approved plan, standalone model lookups and post-build verification.
when_to_use: >-
  Invoke for “Plan this feature so another agent can take over”, “Break this project into parallel assignments” or “Revise the handoff after our API change”.
  Skip this skill for “Implement the approved plan” (use executing-agent-work), “Which model can I use?” (consult the host) or “Check the integrated build” (use verifying-agent-work).
compatibility: Works with project files alone. Optional helpers use Node.js. Bulk price lookup uses agent-models 0.4.0.
---

Read the request, applicable project instructions, `VISION.md` if present, and any existing plan. **Deliver a plan that a fresh coordinator can use without the planning chat.** Keep planning separate from starting a goal, dispatching workers, changing the product and verifying the build. Do only the phases the user requests. If asked only to discuss the design, stay in the conversation.

## Decide what to build

1. Identify the user, the current problem, the smallest useful result and what must stay unchanged. Compare the scope with the project vision. Resolve a new responsibility or a conflict with the owner before including it.
2. Follow a real caller through the public interface. Try a variation that forces a choice. Inspect the nearest code, tests, host facilities and dependency versions. Record which party owns each input, side effect, failure and compatibility guarantee. Reuse an existing solution where it fits.
3. Discuss consequential choices that the evidence leaves open. If `walkthrough` is available, read and follow it for the specific choice before asking. Otherwise show the recommendation and the consequence of each alternative. Record settled decisions once, with reasons and affected work. Label assumptions. If research must come first, schedule it with the question and the evidence it must return. Block only work that needs the answer.
4. Give each independent requirement a stable ID. State the starting condition, action, observable result and relevant exclusion. When research affects a decision, retain the decisive fact, version, source and uncertainty. Put longer findings in `RESEARCH.md`. Give each worker the facts it needs.

## Match skills to the work

For each assignment, list what the worker will produce and who will use it. Include smaller results inside a larger change. Check the project rules and available skills for each decision. If the catalog shows only names, open plausible candidates and check their scope and exclusions. A filename alone cannot tell you who the reader is.

Carry forward the owner's reasons and preferences that affect later work. When one choice changes, check which earlier decisions it actually replaces. Save the remaining guidance with its source and status in the plan and the relevant worker packet. Distinguish a suggestion from a requirement. Leave private context out.

Apply the skills needed for planning now. For later work, record each applicable skill beside the assignment in the schedule and packet. State when to load it, what input or approval it needs, which decision it governs and what observation will show the result. Ask for evidence of the worker's actual use. Distinguish required steps from recommendations. Flag unavailable prerequisites for the affected work. Leave unrelated skills out. Keep the approved scope even when a skill offers more.

## Decide who writes the tests

Apply this matrix to **each rule**, even within one assignment. First reuse any check that already catches the likely mistake. Identify its command, expected result and prerequisites.

| Work to add a case | Local effect | Shared decision or costly error |
| --- | --- | --- |
| A small, stable check | State the outcome and point to a pattern. The worker adds the local test. | Give one match and one near miss with exact outcomes. Write a small executable check only if it resolves a consequential ambiguity or saves repeated work. |
| Research, adaptation or substantial code for each case | Assign the research, fixtures and tests. Specify selection criteria, observations and evidence. | Define the common interface, example records and acceptance rule. Assign the runner once and divide the remaining cases among workers. |

If doubling the work doubles the planner's test writing, schedule that production work. Compare the extra planning cost with the implementation, checking and repairs it can prevent. Count actual reuse. Where the choice is uncertain, schedule one ordinary and one difficult pilot before expanding. Keep any planner-authored public check inside the plan until implementation. Reserve independent inputs for the verifier.

## Schedule and package the work

Use `plan/<name>/` in the target checkout. Reuse the requested path and preserve existing work. For a new name, choose a short descriptive slug. Read [the handoff procedure](references/handoffs.md) for the file contents, release conditions and revision rules.

- Write `README.md` with the scope, revision, decisions, requirements, dependencies, worker selection and completion evidence. Map every requirement to an owner. Give each assignment one result a coordinator can check. Keep tightly coupled changes together. One handoff can suffice.
- Give each ready assignment a copyable `handoffs/<id>.md`. Include the relevant contract, starting state, files, evidence, local checks and stop conditions. Separate independent writes. Sequence shared writes and identify the observation that releases each dependency. For large plans, index all remaining work and specify how to produce later handoffs.
- **Assign each implementation packet to a fresh subagent.** This includes a single ready assignment and work that must run in sequence. The coordinator dispatches, checks and integrates. Keep the planner's session and its history out of the worker's context. Apply explicit user limits on delegation.
- Use [model discovery and selection](references/models.md) for every plan. Choose the cheapest eligible model and next eligible tier per assignment. Select effort separately. Keep observations about the planning session separate from rules for execution. Never assign the build to the current model just because planning cannot launch workers. **For a files-only request, use only inventory in the permitted files.** Defer unknown IDs, prices and capacity to a specific check at execution. Do not start workers during planning.
- Write `GOAL.md` using [the coordinator instructions](references/goal.md). Bind the revision, approved scope, progress path, limits and completion evidence. `executing-agent-work` owns scheduling, recovery and escalation. It calls `verifying-agent-work` when the integrated build is ready. Keep runtime procedures in those skills.

## Read the result as a fresh coordinator

Trace each requirement to its assignment, evidence and integrated outcome. Walk the schedule from the first ready work to completion. Fix cycles, missing prerequisites, conflicting writers, stale decisions and unresolved placeholders. Check that a worker can act from its packet and checkout alone. Distinguish planned commands from checks actually run.

**Generate the full `/goal Use $executing-agent-work with …` line automatically.** Include the explicit delegation and model selection instructions from [the goal template](references/goal.md). Respect local-only and review scopes. Put it under “Run this plan” in the plan README and repeat it unchanged in its own code block in the final reply. For a host without that command, also give the plain objective with the same scope. Keep the plan link, open decisions, blocked work, model availability gaps and execution command visible. Leave supporting evidence in the plan. A planning request ends here.
