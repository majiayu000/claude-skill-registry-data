---
name: executing-agent-work
description: Start or resume an approved plan. Read this skill before inspecting plan files. Never open raw session logs. Use the Instruction Retro prompt extractor only. Delegate implementation to fresh subagents on the cheapest eligible models. Integrate the build, recover failed work, track spend and invoke verifying-agent-work. Use for a saved plan, its GOAL.md or a request to carry out a schedule. Skip planning, a single worker packet, unrelated edits and verification alone.
when_to_use: >-
  Invoke for “Implement the approved plan”, “Resume these assignments from the progress log” or “Finish the build from plan/reports/GOAL.md”.
  Skip this skill for “Plan the feature” (use planning-agent-work), “Write this function” (use writing-code) or “Check the finished release against the plan” (use verifying-agent-work).
compatibility: Uses the host's available workers and project tools. Optional price lookup uses agent-models 0.4.0.
---

Read the request, project instructions and `VISION.md` if present. If you received a worker packet, do only that assignment, return its evidence and never delegate it again.

**As coordinator, launch a fresh subagent for each implementation assignment.** Select the cheapest eligible model and a supported reasoning effort for each first attempt. Apply this to ordinary requests to run a plan and to `/goal`. Keep scheduling, acceptance, integration and cost tracking here. Implement personally only when the user explicitly requests or authorizes that mode. Never start another coordinator or set another goal.

## Recover the job

Keep saved sessions private. Never open a session log directly. Defer the Instruction Retro skill read until after you save the review start. Use its prompt extractor for permitted session evidence.

1. Start with the named plan's README, `GOAL.md` if supplied and current progress. Identify the checkout, revision, limits and completion conditions. Open only the packets and evidence needed for the next decision. Skip installed examples and evals. Follow the user's current scope. A draft, research task or request to prepare a goal gives no permission to build.
2. Read [the progress record procedure](references/progress.md). Compare the requested revision with the plan, goal, packets, progress and current files. Resolve a mismatch before acting on affected work. Preserve user edits. Check for running workers and partial changes before starting replacements. Do not silently adopt new requirements.
3. Reconstruct accepted, active, ready and blocked assignments. Recheck the evidence that releases each dependency against the current files. Preserve valid work. Reopen stale results and invalidate dependent evidence. Keep independent work moving. Stop for the owner on a conflict with project intent or an unresolved choice that changes the outcome.

## Check each assignment before work starts

On dispatch, local execution or resume, compare each intended result and its audience with project instructions and available skills. Check plausible candidates when the catalog gives only names. Read their scope and exclusions. Recover relevant skills the packet missed. Record the correction in progress and include it in the worker instructions. Preserve the approved plan. A skill cannot authorize extra work.

Have the person or agent doing each step load the applicable skill before that step, check its prerequisites and apply it within scope. Pass the skill name, how to access it, the decision and the expected check. Supply the instructions directly if necessary and permitted. Do the same for authorized local work. If a required skill or approval is missing, block only the affected work.

## Run the ready work

- Before selecting a native worker for an independent packet, load `use-subscriptions` if installed and external delegation is permitted. Check the subscription route under the same eligibility and cost rules. Use its fresh worker for an eligible first attempt with spare capacity. Keep shell checks here. Follow [worker selection](references/dispatch.md) before dispatch, on resume and before escalation. Refresh the actual worker options. A planner's inability to launch agents or its recommendation to use the current session does not decide execution access. Respect current user limits, project policy, host rules and budget.
- **Dispatch even when only one assignment is ready.** A dependency controls when a worker starts. After the prerequisite passes, launch a new worker for the next packet. Run independent work concurrently within capacity. Isolate or sequence shared writes. Reserve capacity and budget for required checks.
- Use a new context without inherited turns. For native Codex workers use `spawn_agent` with `fork_turns: "none"` and explicitly select the eligible `model` and `reasoning_effort` where supported. Pass only the packet, applicable skill instructions, project instructions and required accepted inputs. Exclude planning discussion, unrelated assignments, earlier transcripts and private verification inputs. For repeated work, expand only the assigned row. Check pilots before expanding the batch.
- Confirm each launch from the host response. Save the worker handle and selected route. If no eligible fresh worker can start, record the specific constraint, blocked IDs and next step. Continue independent work. Never substitute a coordinator edit, an inherited conversation or an unapproved provider.
- Inspect every submission and its changes. Check the worker’s skill use and the result separately. Record both in the attempt receipt. Recover missing evidence before accepting a required step. Reproduce the relevant check. Record the actual result, costs and next eligible work before releasing dependents. A worker's statement alone cannot release work. Save progress after each attempt and before a pause.

## Handle failures

First check the target, inputs, assertion and environment. Correct a setup fault or collision within scope. Treat access refusals and unavailable tools as route issues. Record any spend. Resolve an ambiguous or invalid requirement with its owner.

For a **confirmed failed submission**, move **only that assignment straight to the next eligible tier**. Send its original packet, partial changes, expected and actual result, reproducer and passing evidence. No retry on the same tier, effort change as a substitute or silent coordinator repair. If no eligible higher tier remains, block that assignment and its dependents. Preserve the patch and the reason. Continue unrelated work.

## Integrate and invoke verification

1. Assemble accepted outputs in the intended checkout. Check shared interfaces, run the combined checks and identify the actual delivery artifact, including local changes. Route confirmed failures as above. Respect an explicit stop before verification. Do not send an unfinished or research-only result for acceptance.
2. On resume, compare the independent report with the current plan revision and artifact. Reuse a complete pass for an exact match and continue to step 4. **For a ready build without that evidence, invoke `verifying-agent-work` now.** Use [the verification handoff](references/progress.md#verification-handoff) in a fresh authorized session without builder history. Wait for the report. If separate delegation is unavailable, load the installed verifier's `SKILL.md` and apply it locally. Label a builder's result a self-check. If the skill is missing or independence is required but unavailable, record the exact blocker. Leave the gate open.
3. Match the report to this revision and build. Check every requirement, including promised tests. Preserve the report. Reject stale or incomplete evidence. Resolve blocked checks at their source. Route confirmed defects to the owning assignment under the same escalation rule. Integrate repairs, rerun affected checks and invoke verification on the new build.
4. **Run one read-only instruction review for each accepted build.** Check [the progress record](references/progress.md#instruction-review) for the same plan revision and artifact identity. Reuse a completed receipt. Reconcile an interrupted attempt before retrying. For a new attempt, write a `state: started` receipt with both identifiers and a unique attempt ID. Then load the full installed `instruction-retro/SKILL.md` and perform its bounded closure review. Keep the start receipt. Append the matching `state: complete` receipt with the observed skill read, inspected evidence, outcome and remaining action. If the skill, required history or evidence is unavailable, or the review fails, record a block and leave closure open. An incident review cannot replace this step. A changed build needs fresh verification and review. Never start another execution from this review.
5. Close only when all required outcomes have current evidence. Workers, failed builds, partial results and plan-only requests do not run the closure review. Do not ask for a separate review request or announce a clean review. Otherwise stop when no authorized step remains. Keep changed paths, verification evidence and cost in `plan/<name>/PROGRESS.md`. Link it from the result. Keep unresolved IDs, blockers, gaps and the next action visible. If nothing needs attention, one line with the verified result and link is enough.
