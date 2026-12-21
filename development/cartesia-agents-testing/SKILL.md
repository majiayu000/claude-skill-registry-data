---
name: cartesia-agents-testing
description: Test, debug, and ship changes to a Cartesia Managed Agent through the Cartesia MCP server. Use when the user wants to try a change without affecting live calls, test an agent with a call, find out why a call went wrong, roll back a change, put a tested change on the live agent, or A/B test two versions on live calls with traffic allocation. Build the agent and add its features with the cartesia-agents skill.
compatibility: Requires the Cartesia MCP server (hosted at https://mcp.cartesia.ai/mcp, sign in through the Cartesia Playground).
---

# Testing Cartesia agent changes

Every config change to an agent publishes a new version, so test each change on a copy of the live agent, review the calls, and promote only what works. Once a change passes, an A/B test can compare it with the live version on real calls.

The rules in the cartesia-agents skill apply here too: look IDs up, read before you write, and confirm before anything real.

## Dev agent

A new agent that answers no phone number and runs no batches is its own dev agent. Once an agent is live (`list_phone_numbers` with its `agent_id` shows a number, or `list_call_batches` shows a batch), make every change on a separate dev agent:

1. Read the live agent with `get_agent` and create a copy with `create_agent`, named `<name> (dev)`. If it has `config.event_webhook_id` or `config.initiation_webhook_id`, ask the user whether test calls should use the same endpoints; if not, leave them out.
2. Tools and knowledge are shared between agents, and editing one changes every agent using it without a new version. Before changing a tool or document, create a new one and attach it to the dev agent only. A copied tool has no credentials, since the MCP can't read or send them; ask the user to add them to the new tool in the Playground before testing.
3. Run the development loop on the dev agent. To promote, see [Promote](#promote).

## Development loop

Repeat until the user is happy:

1. **Change one thing.** Make one change on the dev agent and set `version_description` to what changed and why. One change per version makes results comparable and rollback simple.

   Only changes to the agent itself (`create_agent`, `update_agent`, and the attach and detach tools) create versions. Edits to a tool, a knowledge document or folder, or a webhook take effect for every agent that uses it, with no version to roll back to. Before editing one, check which agents use it (`get_agent_tool` with `expand`, `get_knowledge_folder`, `get_event_webhook`), and prefer creating a new one and attaching it to the dev agent.
2. **Test it.** The agent must be tested by a person. Ask the user whether they'd rather talk to it in the browser or take a call on their phone. For the browser, send them the `playground_url`. For a phone call, ask for their phone number in plain words, convert it to the `+` and country code format yourself (`+14155551234`), and read it back to confirm. Find a number to call from with `list_phone_numbers` (or get one, see the cartesia-agents skill's "Go live"), then call `create_agent_calls` with the dev agent and a short `max_call_duration_minutes`.

   Suggest what to try: the normal path, and the case the change was meant to fix. Before a larger change, also try a caller who goes off topic, interrupts, gives wrong details, or asks for a human. If success checks were agreed at intake, test against them.

   Cartesia doesn't simulate callers or run tests automatically. If the user wants automated tests, one option is a second agent that plays the caller and calls the agent under test. Use only numbers the user sets aside for testing, and never reassign a number another agent answers. A person still tries each change before it goes live.

   A caller agent is hard to refine: it needs tuning of its own before its calls tell you much about the agent under test. Save it for improving an agent that already works. For a new agent, a few manual test calls covering the main scenarios usually verify most of the conversation flow.
3. **Review the call.** See [Review a call](#review-a-call). Check whether the change did what it was meant to and whether anything else got worse.
4. **Decide with the user.**
   - Keep: go back to step 1 for the next change, or [promote](#promote) it.
   - Discard: read the previous version with `get_agent_version` and send its `config` to `update_agent`.
   - Edit: adjust the change and test again.

## Review a call

1. Find the call. Use the `agent_call_id` from `create_agent_calls`, or `list_agent_calls` with a time window and `include_transcripts`.
2. Read `get_agent_call_logs` first. It shows errors and failed tool calls that the transcript does not.
3. Read `get_agent_call`: `status`, `end_reason`, `error_message`, each turn, the tool calls, and `latency_ms`.
4. When reviewing an older call, read the config that ran with `get_agent_version` and the call's `agent_version_id`.
5. Explain what happened and propose the smallest change that fixes it.

| Symptom | Look at |
|---|---|
| Made up facts | The instructions, and whether the right knowledge is attached and `ready` |
| Never called a tool | The tool's `description` and whether the instructions say when to call it |
| Tool failed or timed out | The call logs, the tool's timeout, and the user's endpoint |
| Long silences | `latency_ms` per metric, the tool execution settings, the model |
| Talked over the caller or cut them off | [Turn settings](https://docs.cartesia.ai/agents/configuration.md#turn-settings) |
| Misheard names or terms | `config.keyterms` |
| Mispronounced words | A [pronunciation dictionary](https://docs.cartesia.ai/agents/configuration.md#audio-output) |
| Hung up early or never hung up | `end_reason`, the end call system tool, and when the instructions say to end |
| Blank `{{variables}}` | The call's `dynamic_variables`. Sample values only apply to test calls |

To check behavior across many calls, use an evaluation metric: a prompt that asks one question about each finished call, such as "Did the agent read the appointment time back to the caller?". See the cartesia-agents-metrics skill.

## Promote

1. Check the live agent with `get_agent_traffic_allocation`. A not-found error means no allocation is active. If one is active, the version you promote gets no calls until you add it to the allocation or clear it (see [A/B test versions](#ab-test-versions)). Tell the user and ask which they want.
2. Read the dev agent with `get_agent`, show the user what differs from the live agent, and after they agree send the dev `config` to the live agent with `update_agent` and a `version_description`. Point the live agent at any new tools, then delete old tool copies only once no agent uses them.

## A/B test versions

To compare a promoted change with the version it replaces on real calls, split the live agent's new calls between the two versions with a traffic allocation. Test the change on the dev agent first; a split is for measuring a change that already works, not for trying one out. The [A/B testing guide](https://docs.cartesia.ai/line/evaluations/ab-testing.md) covers the details.

1. **Measure first.** Attach the metrics that judge the outcome to the live agent (see the cartesia-agents-metrics skill). They only score calls that end after they are attached.
2. **Pin the current version.** Read the live agent's `version.id` with `get_agent`, then call `update_agent_traffic_allocation` with that version at 100 percent. New calls stay on it.
3. **Promote the change** (see [Promote](#promote)). Its new version gets no calls yet.
4. **Split.** Agree the percentages with the user, such as 90 and 10, then call `update_agent_traffic_allocation` with both versions. Each update replaces the split for new calls; calls in progress keep their version.
5. **Compare.** `list_agent_calls` returns each call's `agent_version_id` and `traffic_allocation_id`. Compare metric results per version as the cartesia-agents-metrics skill's "Compare versions" describes, and wait for enough calls on each side that one odd call doesn't decide it.
6. **Finish.** Move the winner to 100 percent, or call `clear_agent_traffic_allocation` so new calls use the latest version again. If the older version won, send its `config` (from `get_agent_version`) to `update_agent` before clearing, so it becomes the latest.

While a split runs:

- Every version published later, by a promote, an attach or detach, or a rollback, gets no calls until you add it or clear the allocation.
- Test calls and batches to the live agent go through the split, so a test call can reach either version. Keep testing on the dev agent.
- Tools and knowledge are shared by every version, so editing one changes both sides of the test. To test a tool change, create a new tool and attach it to the new version only.
- Each version gets the same dynamic variables. If one version's initial message needs a variable the other doesn't, supply it on every call; a batch recipient missing it fails.
- `sticky_by_caller`, the default, keeps a phone number on one version while the split is unchanged. When only a few numbers will call, use `random_per_call`. Web calls always pick a version per call.

`list_agent_traffic_allocations` shows every earlier split, which matches a call's `traffic_allocation_id` to the percentages it ran under.
