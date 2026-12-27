---
name: writing-agent-evals
description: Write or improve evaluations for agent workflows and skills, diagnose failures from traces, or compare agent behavior across revisions.
when_to_use: >-
  Invoke for “Improve the eval for our review skill” or “Why did this run pass with a wrong answer?”
  Skip this skill for “Turn this workflow into a skill.” Use skill-authoring to author it, then use this skill to test it.
---

Identify the decision the evaluation must support. For a single incident, compare the user's request with the work delivered. Locate the first wrong action and check what the agent could see. Separate observations from possible causes. An edit inside a skill cannot explain a missed activation if the agent never saw the edit.

Check locally and replay compatible recordings by default. Only an explicit user request for new live evaluations authorizes provider calls. Apply this limit to workers, nested evaluations and retries. Never record to fill a gap. Report missing or stale evidence. For requested acceptance trials, use the same cases on GPT-6 Luna and GPT-6.3 Astra. Report results separately for each model.

## When the runner falls short

If the runner appears unable to express a trial, isolate a session, handle cancellation or report evidence, read and apply `build-or-reuse` before adding code to the harness. Check the actual API and who maintains it. Use the supported operation or, when authorized, contribute the missing operation to the runner with a regression test. Return to the original case and verify it through the public interface. Keep prompts, fixtures, expected behavior and project policy in the suite. A routine case or grader edit needs no ownership review.

## Change one prompt

In a trusted project with acp-evals v3 installed, run `npx acp-evals --changed --plan --format json` to see which trials your edits affect. Check the selection against the full plan. Identify reusable, stale, missing and blocked trials. Report sessions, prompts and historical cost by currency. Keep unknown costs separate. Replay a grader change offline.

For one trial, copy its full ID from the plan and run `npx acp-evals "$trial" --plan`. Check the agent, condition and repeat. Remove `--plan` to replay. A preview cannot establish new behavior. Keep development trials separate from acceptance. See [the iteration procedure](references/evaluation.md#iterate-on-a-case).

When a user corrects a prior answer, replace `prompt` with `turns` in that case. Use one object with a `prompt` per message. Keep the order and use one session. Check the original answer and the correction separately. A changed follow-up invalidates that conversation. Do not start a second agent to simulate continuity.

## Reproduce an incident

Use the original end user's words alone for the target prompt. The request to build the eval is for you. Keep the incident narrative, expected result and grader outside the target context. Recreate the initial view, including misleading evidence, and supply usable records for the whole task. Keep the original labels, groups and messages in the incident replay. Use synthetic values only for missing details. Vary identifiers and groups in a separate test of the grader. A description of the fields alone gives the agent nothing to inspect.

Use the exact input types available to CI. Do not require details the event log omits. Run a known passing input through the actual CI entry point before testing failures. Check your grader with a complete result in a different order, a partial result and a correct result after a prohibited action. Check the full action history even when an action was undone.

## Test a new skill

**Could the agent pass by copying the guide?** [Check the participant's view](references/evaluation.md#what-does-a-pass-establish) before a trial. Keep the original prompt for a replay. For a test of independent judgment, reserve a different task and hide the answer, including hints in the request. Use research-isolation for a separate check of the brief and environment.

For each new skill, save `evals/cases.json` inside its directory. Write the cases before testing. Use natural requests without naming the skill. Include independent tests of the intended result and a close bypass. For example, a date formatter could use this file.

```json
[
  {"prompt":"Use ISO format for 2 March 2028.", "activate":true, "expect":"Only the date in year-month-day order.", "includes":["2028-03-02"]},
  {"prompt":"What weekday was 2 March 2028?", "activate":false, "expect":"Answer the weekday directly."}
]
```

Use `expect` for the outcome and action rules to review. Optional `files` maps relative fixture names to text. Optional `includes` lists stable substrings to check in the answer, or in the relative file named by `output`. Keep answers out of fixtures.

Run `node <this-skill>/scripts/run-cases.mjs PATH/TO/SKILL_DIRECTORY` after the last edit. This validates the case file offline. It uses each case’s `id` or `request-N` in file order. It runs no trials or graders.

In a configured v3 project, declare the cases in a [suite](references/evaluation.md#iterate-on-a-case). Run `npx acp-evals cases.acp-evals.mjs --plan` and replay compatible recordings without `--plan`. Check the filter matches the intended cases. If the suite or recordings are unavailable, report the gap. A v2 report is historical evidence only.

Only for an explicitly requested development recording, select one Luna trial and replace `--plan` with `--live --max-sessions 1`. Check the shared allowance, sign-in and adapter access first. Verify the confirmed model afterward.

Review recorded answers, actions and files against `expect`. Separate offline checks from observed activation, bypass and task results. A failed launch leaves the case untested.

## Other evaluation work

- For a batch of recordings or a judge audit, use the [trace review procedure](references/review.md). Review apparent successes as well as failures.
- To build a case or compare drafts, follow the [evaluation procedure](references/evaluation.md). Give the fresh agent the original user task. Keep the incident, answer and scoring rules with the grader. Preserve the starting files, permissions and misleading evidence.
- To check a generated skill, give it to a fresh agent. Inspect its actions and the outcome. A proposed command cannot prove execution.

Report activation, bypass and task success separately. Check compliance, transfer to new work and improvement over a baseline only when the evidence permits each claim. Keep incomplete attempts visible. Use matched passing trials for resource comparisons. For routine skill edits and local checks, use `skill-authoring`.
