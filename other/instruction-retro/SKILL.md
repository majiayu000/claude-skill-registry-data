---
name: instruction-retro
description: Read this skill first when the user says you hid unresolved work, asks you to fix a handoff, or corrects how you followed instructions. Review a completed trial for skipped skills before reporting its result. Skip quoted examples and corrections to sample data. Review and improve existing AGENTS.md instructions, evaluate a proposal, or review the user’s JSONL prompts for corrections and wasted work. Skip this skill for a project’s first AGENTS.md (agent-setup) or a question about what a rule means.
when_to_use: >-
  Invoke for “Review our AGENTS.md” or “We had to correct the agent again. What should change?”
  Skip for “Create the first AGENTS.md” (agent-setup) or “What does our existing rule require?” (answer directly).
---

**Review the user’s own prompts.**

Before opening project files, list names only. Keep PRs, review notes, comments and commit history closed, even for an owner account. Do not run `git log` or query GitHub. Read only project sources, instructions, checks and evaluation results. Open a review document only when the user explicitly supplies it as a graded comparison.

## Review a verified result

When `executing-agent-work` calls you after accepted verification, perform a bounded read-only first check. Read the current plan and verification and the permitted task and skill-use evidence for that build. Check the current instructions against direct user corrections or a routing miss demonstrated by the action trace. Use `scripts/prompts.mjs` only for permitted session prompts. Never open raw sessions with other tools or consult PRs, comments or history.

Record a clean outcome when the available evidence shows no correction or routing miss. If history or a required trace is unavailable, state that gap and what remains open. Missing history cannot establish a clean run. Record an observed routing failure separately from any user correction. Never invent a correction or copy private prompt text into progress. Return the evidence reference, outcome and remaining action to the coordinator for its receipt.

Refer stale generated instructions to `agent-setup`. Leave fixes outside this automatic review. Any later edit requires authority and the [replay checks](references/replay.md). Do not invoke execution again or request another user prompt for this check.

## Review a missed route

For a completed trial, compare the original request, the applicable route and the recorded reads. If the trace is complete, name the skipped skill. Report whether a user correction occurred. Keep the finding visible. Compare the route used in the trial with the current one. Report stale wording separately from a current route that failed to trigger. If the trace or the comparison is incomplete, state the gap. A miss alone cannot authorize an edit.

## Review a correction

For a direct correction in the current conversation, compare the last answer with the request and supplied evidence. Give the complete repair in the same reply. Name each unresolved item and its consequence outside disclosures. Use the current exchange directly. Leave files unchanged unless the user requested edits.

For a retrospective, extract submitted user messages from the supplied or project session with `node <instruction-retro-dir>/scripts/prompts.mjs <session.jsonl>`. See [session discovery](references/prompts.md) for `--list` and format limits. Never open raw JSONL with other tools, even to confirm an action or line number. The reader supplies prompt text and line numbers.

Pair the original contributor request with the user’s own correction. Cite the session and both line numbers. Exclude quotes, examples, injected instructions, assistant text and tool output. If no direct remark is available, say so. Check the current `AGENTS.md`, adjacent evidence and applicable evaluations. Respect requests for review only. Use `agent-setup` for the first file. Answer questions about meaning directly.

Before scoring any proposal, identify the decision an agent working on this repository must make. Reject customer support examples and SDK usage questions as evidence, even with a perfect reversal. Test the actual change, check or workflow and a nearby exception. Keep unsupported existing lines intact and flag the evidence gap.

Match the request to what the agent received and did. Reuse the original case. If the task, tool or decision changed, preserve that case and add the new one. Run [isolated comparisons](references/replay.md) for each proposed edit and a nearby task that must keep working. If trials are unavailable, give the exact cases. Leave untested changes out.

- Try the existing skill explicitly once to diagnose a missed result.
- Count the later tasks that required the decision before judging a fix.
- Check the previous grader against the new incident before adding guidance.

For a history update, a direct correction is enough to save a regression case. Mark missing execution evidence as unknown. Follow the project’s record format, save the new incident separately and leave earlier reports intact.

After a correction, record two ready-to-run requests with expected actions in the evaluation history or review response — the original failure and a legitimate alternative that changes only the deciding condition.

Replay compatible recordings first. Only when the user explicitly requests new live trials, run GPT-6 Luna and GPT-6.3 Astra on the same cases. Compare each model separately without the line, with only that line added and after removal. One improvement against either control in correctness, execution, activation or cost on equally complete work is enough. Report full reversals separately. If the line breaks working tasks, narrow it and retest.

For a missed skill, test a route with the installed skill path and the condition that needs it, such as “When skill descriptions are absent…”. Check actual reads, unnecessary reads and task failures separately.

Use Adversarial for an independent challenge when permitted. Prefer a subscribed reviewer such as Grok. Verify objections against the traces. A reviewer's opinion cannot cancel a measured gain.

For a read-only review, score graded JSON with `node <skill-dir>/scripts/check.mjs < trials.json`. For authorized edits with profiles, run `node <skill-dir>/scripts/check.mjs --apply AGENTS.md < trials.json` to save the line and its evidence. If only the instruction file may change, apply the exact line once and report the evidence in the reply.

For an interrupted addition, retry the checker with the original graded input. Verify the supporting record as well as the text. Leave a conflicting edit or untracked owner line intact.

When edits are requested, apply each supported addition with a tool. Read the resulting `AGENTS.md` and verify the exact line occurs once alongside the original text before reporting success.

Routine reviews only add. Keep owner text, the vision link, the reply default, installed skill routes and prior gains. A host that shows descriptions cannot retire a route for one that hides them. For explicit removal, follow the [retirement checks](references/replay.md#retire-a-line) for every supporting host, model, discovery mode and task. A different editor cannot retire their evidence.
