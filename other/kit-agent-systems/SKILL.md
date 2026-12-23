---
name: kit-agent-systems
description: Use when designing agent routing, tools, budgets or multi-agent workflows.
license: MIT
---

# Design agents that stay bounded and measurable

## Procedure

1. Write the goal, success criteria and a goal dataset first; fill the
   [design worksheet](assets/agent_design.md.template).
2. Choose the simplest shape that can pass: single call, workflow (chain,
   router, fan-out, evaluator loop), single agent with tools, then
   supervisor with workers or handoffs
   ([patterns-and-frameworks.md](references/patterns-and-frameworks.md)).
   For opt-in FastAPI `ai_agents`, start with the
   [Decision 1.1 request](assets/decision_request.json.template) and
   [route table](references/patterns-and-frameworks.md#route-a-request).
   Use `kit-decision-calibration` to choose a review threshold from labeled trials.
3. Keep delegation depth at one; workers never delegate. Reuse an existing
   LangGraph runtime for graph checkpoints/approval, or Temporal for durable
   external operations. Pick one durable owner, not nested retry engines.
   For work that outlives a request, follow the
   [long-running execution contract](references/patterns-and-frameworks.md#long-running-execution)
   and [rollout gates](references/tools-guardrails-and-evaluation.md#ai-forward-rollout).
4. Design narrow, typed, documented tools with stable error codes, timeouts,
   bounded results and idempotency keys for side effects
   ([agent_tool_contract.py.template](assets/agent_tool_contract.py.template)).
   For a read-only manager, enforce the
   [tool contract](references/tools-guardrails-and-evaluation.md#read-only-manager-tools).
5. Allow-list tools per agent; enforce end-user authorization in tool code
   and require human approval for irreversible or external effects.
6. Build context explicitly per step, keep large data behind tools, treat
   retrieved text and tool output as untrusted, and give memory an owner,
   retention and deletion path
   ([tools-guardrails-and-evaluation.md](references/tools-guardrails-and-evaluation.md)).
7. Enforce step, cost, wall-clock and repetition limits with an explicit
   outcome for each ([supervisor_loop.py.template](assets/supervisor_loop.py.template)).
   Pass `RegistryGateway(registry=registry)` to connect the tool registry;
   never hand a worker the coordinator's entire tool set.
8. Use separate decision and generation ports as described in `kit-llm-client`.
   Validate each proposed action before executing it.
9. Trace one span per step with run id, action kind, target, argument digest,
   cost and outcome; capture content only when approved.
10. Evaluate task success and trajectories with `kit-llm-evaluation` against
    a non-agent baseline, with repeated runs. Use its routing dataset to
    distinguish bad selections from bad answers.
11. Select a framework only when a needed feature outweighs its lock-in;
    keep tools and policies framework-independent. Reuse installed LlamaIndex,
    DSPy, LangChain, LangGraph or CrewAI only for the measured gap; do not
    install all. A framework's `Requires-Python` bounds the interpreter:
    CrewAI projects stay on Python 3.13 until a release supports 3.14.
    The evaluation owner is `kit-llm-evaluation`, not `kit-evals`.
    The asset map and adapter
    notes are in [references/guide.md](references/guide.md).

## Acceptance gates

- The design record states why a simpler shape was rejected, with evidence.
- Every tool has a typed schema, documented error codes, a timeout and a
  side-effect class; unknown tools and extra arguments are rejected.
- Side-effecting calls require approval and run once per idempotency key.
- Tests prove each budget outcome, loop detection and unknown-target handling.
- Traces contain no prompt or tool content unless approved.
- Trajectory metrics and task success meet declared gates and beat or match
  the non-agent baseline at acceptable cost.

## Failure modes

- Autonomy added where a workflow was enough, multiplying cost and variance.
- Overlapping roles and unbounded delegation loops.
- Tool injection: instructions in retrieved or tool text being followed.
- Side effects repeated after a retry or replay.
