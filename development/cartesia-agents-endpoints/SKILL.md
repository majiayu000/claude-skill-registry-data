---
name: cartesia-agents-endpoints
description: Design and build the HTTPS endpoints behind a Cartesia Managed Agent's webhook tools, and stand up test endpoints the agent can reach. Use when an agent's tool needs an endpoint that doesn't exist yet; when a tool's arguments or responses need converting between the agent and another API; when a decision, a required order of steps, or a limit should be enforced outside the prompt; when context has to survive a transfer to another agent; when an agent's instructions should change mid-call; or when the user needs a mock or tunnel to test a tool. Define the tool itself with the cartesia-agents-tools skill.
compatibility: Requires the Cartesia MCP server (hosted at https://mcp.cartesia.ai/mcp, sign in through the Cartesia Playground).
---

# Cartesia agent endpoints

A webhook tool is only as good as the endpoint behind it. The cartesia-agents-tools skill defines the tool on Cartesia: its name, parameters, and assignments. This skill covers the server it calls: what that server receives and returns, the jobs worth moving out of the prompt and into it, and how to stand one up for testing.

Not every agent needs custom endpoints. Start with the tools and prompt, test with the model you've chosen, and build an endpoint when testing shows the agent consistently gets something wrong, such as a conversion, a calculation, or a decision, or when the business can't accept it being wrong even occasionally.

The rules in the cartesia-agents skill apply here too: make changes on the dev agent, and keep secrets out of the conversation.

## Rules

- **The user owns the endpoint.** You can write the code, but it runs on the user's systems and accounts. Ask before starting a server or tunnel, deploying, or installing anything, and tell the user what stays running.
- **Arguments are untrusted input.** The model fills them from what the caller said, so they can be wrong, malformed, or chosen by a caller trying to misuse the agent. Validate every argument, and enforce at the endpoint anything the business depends on, such as who may see an account or which refunds are allowed.
- **Check the request is from your tool.** Have the user set a bearer token or API key header on the tool in the Playground (see the cartesia-agents-tools skill), and have the endpoint reject requests without it. The token goes into the endpoint's secret store by the user, never through the conversation.
- **Return only what the agent needs.** The model reads the whole response body on every call, up to 16 KiB. Return short, flat JSON with the fields the agent will say or act on, in the words it should use.
- **Answer fast.** The tool times out after `response_timeout_secs` (20 seconds by default) and the agent tells the caller it failed. Aim for well under that; the caller hears silence or `pre_tool_speech` while it waits. If the work takes longer, such as starting a report, a refund, or a callback, acknowledge the request at once with a `2xx` saying the job has started, then do the work. The agent tells the caller it's under way instead of holding until the timeout. If the agent needs the outcome later in the call, give it a second tool that checks the job's status.

## What the endpoint receives and returns

Cartesia sends one HTTPS request per tool call, built from the tool's `api_schema`: the method, URL with path parameters filled in, query string, JSON body for `POST`, `PUT`, and `PATCH`, and the tool's headers and authentication. If the endpoint has to know which call a request came from, send the call's dynamic variables, such as `system__conversation_id` (the call ID), `system__caller_id`, or `system__agent_id`, by mapping them onto parameters or headers with `dynamic_variable` in the tool. Every call has these names, but `system__caller_id`, `system__called_number`, and `system__call_direction` are empty strings on web and WebSocket calls, so key on the call ID unless the agent only takes phone calls.

- **Success:** a `2xx` with a text body. The body becomes the tool result, and `assignments` can copy fields from a JSON body into dynamic variables.
- **Failure:** any other status, a timeout, or no answer. The agent gets an error describing what happened. Return a `4xx` with a short body the agent can explain, such as `{"error": "No order with that number"}`, rather than a stack trace.

`GET`, `PUT`, and `DELETE` are retried once on a network error, `408`, `429`, or `5xx`, so make them safe to repeat. `POST` and `PATCH` are never retried.

## What to move into an endpoint

### Relay and reshape another API

Point the tool at your endpoint instead of the third-party API, and let the endpoint translate in both directions. On the way in, it turns what the model provides, such as a spoken date or a name, into what the API expects, and adds IDs, credentials, and fixed values. On the way out, it trims the API's response to the fields the agent needs and puts them in the form the agent will say.

The aim is to take recurring, error-prone work off the agent. Voice models are poor at math and conversions, and they redo the work on every call. Reshape the response when testing shows the agent struggles to:

- **Convert times.** An API that returns appointment slots as `2026-12-09T18:40:00+00:00` or `1796841600` becomes "Wednesday, December 9, 2026 at 10:40 AM PST". Give the tool a timezone parameter, so if the caller wants another timezone, the agent calls it again with that timezone and reads the new times as they come back.
- **Do arithmetic.** Totals, balances after a payment, prorated prices, and dates a number of days from now are computed by the endpoint, and the agent reads the result.
- **Translate codes.** `"status": "in_transit"` becomes `"status": "on its way, arriving Thursday"`, and an error code becomes a sentence the agent can say.
- **Combine lookups.** Several calls the agent always needs together become one tool and one result.

Convert to an ordinary written form, not a spoken one. Cartesia's text to speech already reads dates, times, numbers, and common abbreviations aloud, so "10:40 AM PST" needs no rewriting as "ten forty A.M." and the endpoint shouldn't try to be a speech normalizer.

Let testing find the cases. Watch test calls and transcripts for small tasks the agent gets wrong again and again, or raw API values it misreads, and fix those at the endpoint. Don't build conversions for problems you haven't seen.

This is the same job as ElevenLabs code tools and agent-side MCP servers, hosted by the user.

### Make the decision

When a decision has real consequences, such as eligibility, pricing, a refund, or where to route a caller, and testing shows the agent gets it wrong or the business can't accept occasional mistakes, have the agent collect the facts and send them to an endpoint that decides. The endpoint can decide with a rule in code, which is fastest and gives the same answer every time, or with a decision model: one the business already runs, such as a credit, fraud, or eligibility model, or an LLM prompted for this one decision. A model can weigh more than a rule, but it may add seconds the caller waits, so check its response time against the tool's timeout. The endpoint returns the decision and what to say, and the instructions tell the agent to follow it. Save values the business relies on from the response with `assignments`, not from what the agent heard.

### Enforce order and limits

Every tool is available for the whole call, and an instruction to do one thing before another can be broken. If an order must hold, enforce it at the endpoint: the balance endpoint refuses until the verification endpoint has passed for this call. Key the state by `system__conversation_id`, and return an error the agent can act on, such as `{"error": "Verify the caller first"}`.

### Carry context across a transfer

A transfer starts a new call, and the receiving agent hears nothing from the first one. Relay what it needs through the user's system:

1. Before transferring, the first agent calls a tool that saves what it learned, keyed by something both calls share.
2. The receiving agent reads it back with a lookup tool, keyed by something the caller gives, such as an order number, or by the caller's number from `system__caller_id`.
3. The receiving agent's initial message works whether or not the lookup found anything.

A key the caller gives is the safer choice, since the caller ID can change on a transfer. Delete saved context once it's read, or after a short time.

### Swap part of the instructions mid-call

For an agent whose stages are too long or too different to hold in one prompt, and that moves back and forth between them, the endpoint can serve each stage's instructions:

1. Keep identity, speaking rules, and guardrails in `instructions`, and put `{{stage_instructions}}` where the stage's goals go.
2. Add a tool, such as `go_to_stage`, whose parameter is the stage to move to, as an enum. The endpoint returns that stage's text, and an assignment saves it to `stage_instructions`. Once the tool returns, the new text replaces the old for the rest of the call.
3. Fill the first stage before the call starts, through a pre-call webhook or the call's dynamic variables. An unfilled variable reaches the model as the literal `{{stage_instructions}}`.
4. Have the endpoint refuse moves that aren't allowed from the current stage.

Keep each stage's text short, since a call's dynamic variables share a size limit. It's the hardest of these to debug, so suggest it only after one flattened prompt and a split into separate agents have been ruled out, in the order [workflows.md](../cartesia-agents-migrate-from-elevenlabs/references/workflows.md) in the cartesia-agents-migrate-from-elevenlabs skill describes. That guidance applies to a staged agent from any platform.

## Test endpoints

Cartesia blocks private and internal addresses and doesn't follow redirects, so a test endpoint must be public HTTPS at its final address. Pick by what the test needs:

1. **An echo service, to test the agent.** httpbin or Postman Echo send back what they receive, so values fixed on the tool come back as its result. Use them to try the agent's handling of a result or a failure before any code exists. See "Mock an endpoint" in the cartesia-agents-tools skill.
2. **Your own handler, to test the endpoint.** Write a small handler that answers like the real endpoint will, with a case for each path, and expose it:
   - **While iterating,** run it locally and expose it with a Cloudflare Quick Tunnel, as [below](#expose-a-local-handler). It needs no Cloudflare account, you can read every request in the handler's output, and a case changes with one edit. Anyone with the URL can reach the local handler while the tunnel runs.
   - **For a stable URL,** deploy the same handler where the user already deploys code, or to a free host such as Cloudflare Workers, Vercel Functions, Netlify Functions, or Deno Deploy, for a mock that teammates call or that outlasts the session.
3. **The user's real API,** once it exists. Create the real tool, attach it to the dev agent, detach the mock, and test again.

Test endpoints are reachable by anyone with the URL, so they never get real customer data: use invented values, attach them only to dev agents, and tell whoever makes test calls to give made-up details.

### Expose a local handler

1. Start the handler on a local port, such as `8787`, and check it answers a request to `http://localhost:8787`.
2. Install `cloudflared` and run `cloudflared tunnel --url http://localhost:8787`. It prints a `https://….trycloudflare.com` URL.
3. Set the tool's URL to that address plus the handler's path with `update_agent_tool`, and attach the tool to the dev agent.
4. Make test calls and read each request in the handler's output.
5. Stop the tunnel when testing ends. A new tunnel gets a new URL, so update the tool again after a restart.

## Check it works

1. Send the endpoint one request directly, with the same method, body, and token the tool will send, and check the status and body. Then try one bad request, such as a missing token or argument.
2. Attach the tool to the dev agent and make a test call for each path: a normal result, a not-found, and a failure or timeout.
3. After the call, find the tool call in the call's transcript with `get_agent_call`, and in its logs with `get_agent_call_logs` if it failed, and compare the arguments and result with what the endpoint logged.

## Docs

- [Webhook tools](https://docs.cartesia.ai/agents/webhook-tools.md)
- [Dynamic variables](https://docs.cartesia.ai/agents/dynamic-variables.md)
- [Cloudflare Quick Tunnels](https://developers.cloudflare.com/tunnel/get-started/quick-tunnels/)
