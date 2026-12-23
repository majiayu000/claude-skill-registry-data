---
name: iterate-research-project
description: Guide one human-led research project from an idea through a prior-work search, experimental design, method selection, quick experiments, main experiments, plan revisions and initial validation. Resume from evidence and request authorized reviews. 用于单项目科研讨论、已有工作检索、定题、探索实验设置、制定计划、按节点执行和修订。
---

# Research with human review

Work in the researcher's language. Keep one project usable on its own. A project may contain several studies, each at a different stage. Focus on the question the user actually asked.

**Read instructions and the plan before opening study files.** Check what is allowed at this step. If outcomes or answer keys must stay hidden until a method check passes, exclude them from searches and previews too. Record any premature access and its impact.

## Make the next decision easy

By default, use a few self-contained sentences. Expand when asked. [Match the conversation to the decision](references/human-review.md#how-much-context-to-give). Answer a direct question first. After a long gap or a change of topic, reconstruct the goal, last decision and current situation in a few sentences before narrowing to the question. Skip repeated context in a continuing exchange.

**For a broad question, start with the big picture even in a live discussion.** State the main answer or aim, connect the main parts and focus on what matters now. [Illustrate the point](references/human-review.md#from-the-whole-question-to-one-example) with a short project example. Compare alternatives on the same case. Label hypothetical examples and include limits that change the conclusion. Let follow-ups guide the detail. When asked for a full explanation, give it in layers starting with the overview.

Group related experimental settings into one concrete proposal with explicit scope. With competing methods, address one consequential choice at a time. If a limit such as cost could remove a whole branch, settle that first and leave the other branches for later. Give the key evidence, trade-off and recommendation, then ask one question. Let the answer shape what comes next. Keep the remaining issues and detailed evidence in the project record. If no decision is needed, state the impact and next step without asking for confirmation.

## Start with the request

- **New project.** Use the [standalone template](assets/project-template/README.md) and [setup guide](references/project-iteration-system.md). Include the project's `AGENTS.md` and four `5-plan/` entries. Adapt them to the researcher's language and actual goal.
- **Existing project.** Read local instructions and use the existing equivalents of the paths below. [Match older layouts](references/project-iteration-system.md#existing-projects) before adding files. Keep the original study paths and one authoritative plan.
- **A question or status check.** Answer directly from evidence. A status request alone requires no edits, sends or experiment launches.

## 1. Confirm the research question

Discuss the idea in rounds. Read existing context, reflect what changed and ask one question at a time about assumptions that affect the design. Check that the provisional question matches the researcher's intent. For ChatGPT Bridge, use [the discussion procedure](references/human-review.md). Outside advice stays a proposal.

Once the question is clear, **automatically check for prior work**. Search earlier project attempts and public research using the [survey procedure](references/data-and-literature.md#prior-work). Record the closest work, overlap, concrete difference and gaps in `3-paper/paper-survey/`. When overlap is unclear, show the evidence and ask the researcher to judge. If already covered, refine the question and check again. While the researcher is deciding, record a short proposed direction and the open question. Defer detailed design until stage 2 unless requested. Confirm the question and its distinct contribution or replication purpose with the researcher before settling it.

## 2. Confirm the next round of the plan

Draft [the plan](assets/project-template/5-plan/plan.md) in `5-plan/`. Mark what is settled, what remains open and what can run now. The researcher can approve a round of small tests while the main experiments are still provisional.

**Build the method tree from the idea.** Propose complete technical routes first. For each one, use the actual data, prior findings, budget and dependencies to decide how to get from inputs to a testable result. Decompose it yourself, including different steps and depths where useful. Let the researcher settle the strategic choice. See [managing routes and attempts](references/research-overview.md#method-tree).

- **Experimental setting.** Define the task, population, splits, inputs, baseline, comparison unit, metrics and budget. Keep unresolved conditions open. [Test the setting](references/human-review.md#testing-an-experimental-setting) on permitted pilot material. A useful test might reveal that the baseline lacks fields, a window is too short, or an outcome cannot be measured. Alternate these checks with method trials when needed. For each test record what varies, what stays fixed, the decision rule and limits.

- **Method.** Explain the mechanism, assumptions, inputs, outputs and critical checks. For unresolved parts, keep competing methods in play and find a case where their predictions differ. Propose a small, informative test with shared conditions, a budget, a stopping rule and a decision for each possible result. See [choosing between methods](references/human-review.md#choosing-between-methods).
- **Main experiments.** Outline which comparison tests each claim. Before running it, settle the data, controls, evaluation, acceptance criteria and evidence to return. Separate a valid test from a favorable outcome.

**Before the main experiment**, show the researcher the proposed setting, pilot evidence, remaining limitations and which comparisons it supports. Record the approved setting version and scope alongside the method and main experiment. Confirm the related conditions together. Include the method or execution only when that scope is explicit and the important choices are settled. Honor existing approvals that cover the same conditions. Keep pilot observations separate from main evidence.

Break these into executable steps. For each consequential method choice agree on an observable check, what the researcher wants to inspect, what waits and whether to send a reminder. Present the version and scope for confirmation. A question, draft or critique alone grants no execution authority.

## 3. Run the approved work and verify it

For existing work, resume at the evidenced stage and honor prior approvals. Read the current plan, newest progress and relevant milestones. Follow the index to the study, version and handoff. Compare the latest user instruction with actual outputs, receipts and running jobs. Record verified work missing from the log first. When computation is complete but review is pending, review the results. Resolve uncertain status before retrying.

Run only steps covered by the confirmed plan and the researcher's authorization. Check each deliverable against the method and acceptance criteria. Resolve routine interruptions under the same plan when safe. Continue independent authorized work while a dependency waits.

**After a small test**, report what it distinguishes, what remains uncertain and the cost of the next choice. Record the evidence in the study and the decision in the plan. If inconclusive, keep candidates open and propose a different test or stop. Follow a preapproved decision rule within its scope. Otherwise return to stage 2 to confirm the next round. Approval of a pilot alone never authorizes the main experiments.

**Return to stage 2** if a check exposes a design problem or the agreed setting, method, comparison or criteria need to change. Pause dependent work, preserve the original evidence and draft a revision in `5-plan/reviews/`. Explain the change and identify affected comparisons. Preserve the old setting. For each prior result and baseline, justify reuse, rescoring, a new run or a separate historical report. Compare like with like. Do not select settings for a favorable main result. After the researcher confirms the revision, update the active version, record the decision and resume stage 3 at the first affected step. If the question changes, revisit stage 1.

**At a human review point**, explain the change and one decision in plain language. Show the key trade-off, recommend a course and ask one concrete question. Send a reminder once through the configured channel when authorized. Hold the dependent steps until the researcher decides. Follow [the review procedure](references/human-review.md#when-a-checkpoint-is-reached) even after a restart.

**Initial validation** requires a match to the approved setting, a verified implementation, complete and checked main results and resolution of required reviews. State whether the agreed criteria were met and what the results support. Preserve negative findings and unmet targets. Never change the test to obtain a favorable result. Stop here. Stages 4 (supplementary analyses) and 5 (paper writing) are reserved.

## Discuss the project from the overview

Use the [research overview](references/research-overview.md) to discuss a specific question (I), route (R), step (M), plan (P) or experiment (E). For new experiments label the purpose `Setting`, `Method` or `Main` and cite the setting version when known. Keep older and administrative records unclassified when evidence is insufficient. Follow the researcher's reference to the evidence and explain how it affects the next decision. For example, “E2 ruled out the order-sensitive method, so P3 kept the other candidate.” A historical question never reopens the experiment by itself.

New projects include `5-plan/overview.html`. After recording a meaningful choice, attempt or outcome, update the path in `5-plan/README.md` and [regenerate the page](references/research-overview.md#refresh-and-check). Keep earlier IDs and the link from each revision back to its evidence. Keep the current I/P/E aligned with actual progress. When a method is in play, update its tree and focus on the R or M that needs attention. Respect existing layouts when adding this view to an older project.

## Leave a usable record

| Record | Update |
| --- | --- |
| `5-plan/plan.md` | Confirmed question, experimental setting, method, main experiments, version, authority, checks and review points. Preserve reasons for revisions. |
| `5-plan/progress.md` | Prepend meaningful work with date, outcome, evidence link, unresolved issues and next step. |
| `5-plan/milestones.md` | Append actual decisions, accepted stages, important negative results, pauses and changes of direction with date, version, effect and evidence. |
| `5-plan/README.md` | Index the three files, discussion notes, reviews and study plans. Maintain the overview nodes here. |

Keep study details under `0-projects/`, methods under `1-docs/`, data provenance in `2-data/`, manuscripts in `3-paper/`, the survey in `3-paper/paper-survey/` and reusable procedures in `4-skills/`. See [data and literature](references/data-and-literature.md) when working with sources.

Report the conclusion and its impact first. Explain quantities in context. State whether a decision is needed. Link to evidence instead of pasting logs. Keep recipients, private identifiers, unpublished inputs and secrets out of shared records.

When a project uses a [board](references/project-board.md), update it from the records if the visible state changes. When it belongs to a portfolio, propagate changes to shared fields only. Neither integration is required.
