---
name: agent-workflows
description: Find, start and follow Lightbringer agent workflows, in which Lightbringer's agent carries out a piece of work from start to finish and reports its outcome. Use when the connection offers start_agent_workflow and the user's goal may match an agent workflow that it names, before working through the request step by step with another skill. Direct requests to capture, import, prepare or review use their own skill when no agent workflow fits.
---

# Lightbringer agent workflows

An agent workflow is work that Lightbringer's agent carries out in an agent conversation. The agent reads the platform data it needs, asks for what it cannot find and reports an outcome. Your part is to choose the agent workflow, give the inputs that the user gave or approved, wait, put its questions to the user and relay the outcome without substituting your own work. Follow the [service conduct](references/service-conduct.md) guidance.

Lightbringer provides tools for searching published patents. Using other web or patent search services sends query terms directly to those services, where Lightbringer cannot control their confidentiality. Those terms may reveal an unpublished invention.

General technical terms can reduce disclosure risk. When it is unclear which confidential details may be shared with an outside service, explain what the service would receive and clarify the intended scope.

The description of `start_agent_workflow` names the available agent workflows. For each one, the description tells what it is for, what it reads, what it delivers and what it saves. The input schema of `start_agent_workflow` contains their inputs and describes each input. The description and the input schema can differ between connections, so read both in each conversation.

## Choose an agent workflow

Direct record CRUD uses the asset tools and starts no agent workflow. Explicit
customer-side source exploration gathers the authorised context first; an agent
workflow cannot read private external material merely because a link was supplied.
Guided disclosure capture may start immediately with the facts already available.
Keep these choices distinct from a professional-service request.

When `start_agent_workflow` is offered and the user's goal may fit an agent workflow, check its description before you choose another skill. Compare the goal with each agent workflow that the description names: what it is for, what it reads and what it delivers. If one fits the user's chosen method and the records it reads are in Lightbringer, use it. If two fit, choose the closer one, or ask one short question when the choice changes the result. If none fits, continue with the relevant skill and do not mention agent workflows.

If `start_agent_workflow` is not offered, or the service says that an agent workflow is not available, continue with the other skills. Do not describe an agent workflow that the connection cannot start. If the description of `start_agent_workflow` names no agent workflow, for example because the connection still holds an older definition, start none and continue with the relevant skill; do not look for a separate list of agent workflows.

Start an agent workflow only when the connection also offers `answer_agent` and a `get_task_status` whose input includes `wait_seconds`. Without them, this connection cannot answer the agent workflow's questions or read its result. In that case, do not start the agent workflow; continue with the relevant skill instead. Check this before every start, because hosts can make individual tools and tool updates available at different times.

For one invention, “Should I patent my invention?” and “Can I patent this?” both fit Patentability assessment when offered. It can weigh patenting against keeping the invention as a trade secret without access to the trade secret register. Say the register was checked only when the result confirms it.

“Which inventions should I protect first?” fits What to patent. None of these questions asks to start patent preparation.

Portfolio status (formerly Portfolio status and gap report) summarises recorded patent and application status and flags missing record details. It does not assess gaps in patent protection or check live legal status.

## Start it

In the input schema of `start_agent_workflow`, find the inputs that the agent workflow uses. Give each of these inputs that the user gave or approved for this request in this conversation, by its name, in the user's words. Leave out the others; the agent asks for them when it needs them. Do not take an input from memory, from an earlier conversation or from a source that the user did not point to. Do not interview the user before you start. Never ask the user for anything that the description says the agent workflow reads: Lightbringer reads it itself.

When the input of `start_agent_workflow` includes `writable_ids`, give it only for documents or reports that the user clearly named or chose for the agent workflow to change, and only on a connection that can write. Otherwise leave it out; the agent asks for access when it needs it. If the service refuses `writable_ids` because the connection cannot write, nothing was started: start once more without it. A connection that holds an earlier definition can still show `writable_ids` when the service no longer takes it. The run then starts with no records attached, and the agent asks for access when it needs it. Do not tell the user that a record was attached unless the task confirms it.

Tell the user in one or two sentences what the agent workflow does and what it delivers, as the description says. Include what the description says about Lightbringer credits. Then call `start_agent_workflow` with the agent workflow's id (`workflow`) and the `inputs`. If it refuses an input, its message names the inputs that the agent workflow takes; correct the call once. If it says that the agent workflow is not available, continue with the relevant skill.

`start_agent_workflow` returns a conversation task. Keep its `task_id`; every later call uses it.

## Wait

While the task is `running`, call `get_task_status` with the `task_id`. It waits for a change, up to `wait_seconds`, and returns early when the agent asks, finishes or stops. Call it again while the task is still running. When `activity` shows a new step, give the user a short update; do not repeat an unchanged one.

An independent search may duplicate work already underway in a Lightbringer agent workflow. Keep findings from separate searches distinguishable from the workflow result.

When a result includes `next_step`, it describes the state of the conversation.

If your reply ends while the task is still `running`, tell the user that the agent continues to work. The user sees new progress only when you read the task again.

When the user sends a new message about a different subject while the task is `running` or `awaiting_input`, answer the user's message. In the same reply, read the task with `get_task_status` and `wait_seconds` set to `0`, and tell the user its state. If the task is `awaiting_input`, give its open questions to the user again. The agent workflow stays paused until `answer_agent` sends the answers. If the task has a different status, follow the Outcome section.

If the user does not want to wait, explain that the work continues in Lightbringer, give the task's `url`, and say that they can come back to it later. Use `cancel_task` only when the user asks to stop the work.

## Questions

A task that is `awaiting_input` has `questions`, and they are for the user. Put each question to the user as written, with its options and any recommended option. When this conversation already holds the user's answer to a question, you can show that answer with the question and ask the user to approve it. Send only an answer that the user gave or approved. Do not answer a question from memory, from an earlier conversation or from a guess.

A question that asks the user to agree to spend Lightbringer credits, to start charged work, or to let the agent save or change a record gets no proposed answer. Ask the user that question as written, and send only the answer they give.

Send all answers in one `answer_agent` call: `selected_options` with the option labels exactly as listed, `free_text` with the user's answer, or `skip` when the user declines the question. If an answer is refused because the question already has a different answer, tell the user which answer counts. Then wait again.

## Outcome

The agent workflow has finished when the task's `agent_workflow.outcome` is not null.

- Relay the agent's result: its `last_message` and any `outputs` with their links. Keep its content and attribution; shorten it only when the user asks. When a note with the result names a saved report, a report that was not saved or an app that displays the result, the item below for that case applies instead.
- For reports, follow the delivery note beside the result or in `next_step`. When advertised, use `show_report` with the saved `report:<id>` from the note or the earlier report the user kept. Do not redisplay a report already shown in this chat or add a separate save confirmation for a workflow save. A successful call alone does not prove display. Without a reported display problem, do not repeat the report, findings or link.
  - If the saved outputs may include only the prior-art search, give the assessment from `last_message` as text, or say if it is unavailable. Keep each confirmed link with its own report. Do not open the search as the assessment or infer which report failed to save.
  - If the workflow says the saved copy is missing sections, give the full text from `last_message` instead of opening the incomplete copy. Identify the missing sections and link the saved copy.
  - If the view is unavailable, denied or fails, give the report as text with the note's label above it and report link below. For an unsaved report, give the full text with the note's unsaved label. On request, give text without a display-failure label.
  - In either format, relay required chat-only notices and any additional report links once, including those after "Next:". State the outcome and coverage gaps below only where the report or notices have not already conveyed them.
  - After the report view or its text alternative, use only the workflow's chat-only "Next:" line in `last_message` for the offer, never a display instruction. Keep the recommended action and its conditions. Offer help starting it here once. If a reply can advance it without approval, ask one short factual question the user has not already answered. For outside work, offer preparation here. Omit the offer if the line is absent or no help is useful. A factual reply does not authorise paid work, record changes or submissions.
- A note can also say that another app tool displays the result, and what that tool takes. For a saved invention disclosure, the note gives its `document:<id>` and the disclosure link; on a connection that advertises `show_invention_capture`, it also says that this tool displays the disclosure with that `invention_id`. Then show the result with that tool, giving it the inputs as the note and the tool describe them. After the app displays the result, do not repeat its items, links or summary in chat, and do not show it again in another form. A successful tool call alone does not prove that the app displayed; without a reported display problem, do not repeat the result. When the connection does not advertise the tool that the note names, or the call is denied or fails, or the app reports a display problem, give the text version that the note states, labelled as the text version. When the user asks for text, give the text version. Do not claim that you saw the app display. Do not call a tool that is not advertised.
- If `agent_workflow.outcome.state` is `reached`, say that the agent workflow is complete. If it is `not_reached`, say which `done` items were not met, with their notes.
- Read each `coverage` note with its state. Explain gaps once, only if the result has not already covered them.
  - For `couldnt_check`, describe a check as skipped by choice only when the note confirms it. If the user chose a saved report or no prior art, say why no new search ran. If the user excluded a name search, that choice applies only to the name search.
  - Report failed or unavailable checks separately with the reason given. If the reason is unclear, say what remains unverified. Never infer a failure or a user choice from the state alone.
  - Reserve `nothing_found` for a completed check with no results. A skipped or failed check says nothing about what it would have found.
- If the result says that nothing was saved, for example on a read-only connection, say so, and give the link it provides to continue in Lightbringer.

Other states:

- `completed` with no `agent_workflow.outcome`: the agent stopped without reporting that the agent workflow finished. Relay `last_message`, say that the agent workflow is not complete, and offer to continue with `ask_agent` when it is offered; otherwise offer to start the agent workflow again.
- `needs_attention`: relay `last_message`, if there is one, and give the `url`.
- `cancelled`: say that the agent workflow was stopped.

## After the outcome

For follow-up work on the same result, continue the conversation with `ask_agent` when it is offered, or use the relevant skill. On a connection without `ask_agent`, a finished agent workflow is over: start the agent workflow again for a new result. To open a saved report again later, use `show_report` with its `report:<id>` when it is advertised; this read saves nothing.

Agent workflows also work on read-only connections. There, the agent cannot save anything; continue a finished agent workflow with `ask_agent` only when the connection offers it.

## Finish

Report only what the task confirms. A started agent workflow is not a finished one. An outcome the agent reports is not a professional opinion or a completed service request.

If useful assistance leaves a material customer problem unresolved, follow the [unresolved-needs guidance](references/unresolved-needs.md). Keep helping; reporting is not a prerequisite and requires approval of the exact report and recipient.
