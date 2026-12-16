---
name: re0-workflow
description: "Read one stated intent, pick and order the installed skills that serve it, show that order, then run the steps the session may run and stop where a person must act. Use when someone states a goal but does not know which skills serve it or in what order, asks which skills to use, or wants a job that needs several skills run end to end."
---
Turn one stated intent into an ordered skill graph, show it, and run the steps the session may run.

## Goal & Workflow
Select and order installed skills for a stated intent, display the typed graph first, execute authorized steps, and stop at the first human step.
1. **Read intent & catalog.** Read stated intent (ask if missing; never infer from state alone) and installed skill contracts (`disable-model-invocation: true` = user-only, else model-invoked).
2. **Select.** Pick only skills serving the intent. Keep frozen pipelines as 1 node (typed as writing if any member writes, `user-handoff` if any member is user-only). Zero matching -> report 0 steps; 1 matching -> 1 node (trivial order). Missing needed skills stay `skip` (if stop condition needs its output, end unmet, never silent-skip); never pad, invent pipelines, or substitute skills.
3. **Order & Cycle check.** Order by contract preconditions; reject cycles (`reject` naming `a -> b -> a`, no steps); define one observable stop condition.
4. **Type every step:** assign id, target (skill or human question), predecessors, precondition, contract-bounded expected output, skippable condition, cost owner, and first matching type (unknown write-status = writing; unreadable lane = user-only; predecessor-dependent = conditional until resolved):
   - `skip` (inapplicable / missing / no authority, plus dependents; cost: none)
   - `user-handoff` (user-only, destructive/irreversible, human decision, or missing session authority; cost: person's time)
   - `invoke-model-skill` (installed, model-invoked, authorized, reversible; cost: run budget)
   - `reject` (whole result on unservable/cyclic request; cost: none)
5. **Specify handoffs & Show graph.** Give each `user-handoff` the exact host invocation or decision options + what to return (ask if host syntax unknown). Display the full typed graph, order reasons, and stop condition before running (stop here if order-only; re-order/re-check cycles on edits).
6. **Execute & Resume.** Run each `invoke-model-skill` once, checking expected output before advancing (stop or mark dependents `skip` on failure; never swap skills). Stop at first `user-handoff` with full state report; on resume in the same conversation, verify returned result against expected output (re-plan from that step if changed/failed; restart step 1 if prior report unreachable). Report final per-step outcomes and whether stop condition was met.

## Rules & Verification
- Never select `re0-workflow` (loops). Router writes nothing itself. Base-gated/irreversible/external/preference-overriding actions are `user-handoff` even on model-invoked skills. Never drop or run user-only skills (`skip` never counts as success). Distinct from `nba` (1 read-only next step) and `sip` (fixed conditional graph kept as 1 node).
- Confirm before running and before final report: all target contracts/lanes read; all step fields + single type + 1 stop condition + cycle check valid; user-only/destructive/decision steps typed `user-handoff` with exact prompt/question; graph shown before execution; outputs verified between steps and stopped at first `user-handoff`; final report gives all outcomes and stop-condition status.
